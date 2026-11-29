#!/usr/bin/env python3
"""Archive a reviewed, clean Git commit to a verified SMB/NFS mount.

Source snapshot, not a complete Git backup. No overwrite or source deletion.
Requires Python 3.10+ on macOS or Linux and a trusted, private NAS share.
"""
import argparse
import datetime as dt
import gzip
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import tarfile
import tempfile
import uuid

REMOTE_TYPES = {"smbfs", "cifs", "smb3", "nfs", "nfs4"}
DIR_FLAGS = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0)
FILE_FLAGS = os.O_NOFOLLOW if hasattr(os, "O_NOFOLLOW") else 0

class ArchiveError(RuntimeError):
    pass

def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])

def safe_parts(value):
    parts = value.split("/")
    if any(not x or x in (".", "..") or "\\" in x or ":" in x or any(ord(c)<32 for c in x) for x in parts):
        raise ArchiveError("destination must be a clean relative path, without empty, dot or parent components")
    return parts

def sensitive_name(path):
    parts = path.lower().split("/")
    name = parts[-1]
    return (any(p in {".ssh", ".aws", ".gnupg", ".kube", ".secrets"} for p in parts)
            or (name == ".env" or name.startswith(".env.")) and name not in {".env.example", ".env.sample", ".env.template"}
            or name in {"id_rsa", "id_ed25519", "credentials.json", "token.json", "secrets.json", ".npmrc", ".netrc"}
            or name.endswith((".pem", ".key", ".p12", ".pfx", ".kdbx")))

def remote_type(root):
    root = str(root)
    system = platform.system()
    if system == "Linux":
        raw = subprocess.check_output(["findmnt", "--json", "--target", root, "--output", "TARGET,FSTYPE"], text=True)
        rows = json.loads(raw).get("filesystems", [])
        for row in rows:
            if row.get("target") == root and row.get("fstype") in REMOTE_TYPES:
                return row["fstype"]
    elif system == "Darwin":
        raw = subprocess.check_output(["/sbin/mount"], text=True)
        for line in raw.splitlines():
            marker = " on " + root + " ("
            if marker in line:
                kind = line.rsplit(marker, 1)[1].split(",", 1)[0].rstrip(")")
                if kind in REMOTE_TYPES:
                    return kind
    else:
        raise ArchiveError("supported systems: macOS and Linux")
    raise ArchiveError("not an exact active SMB/NFS mount; refusing to write")

def same_mount(root, fd):
    remote_type(root)
    a, b = os.stat(root, follow_symlinks=False), os.fstat(fd)
    if (a.st_dev, a.st_ino) != (b.st_dev, b.st_ino):
        raise ArchiveError("mount changed or disconnected; aborting")

def open_relative(root_fd, parts):
    """Descend using pinned directory descriptors; never follow local symlinks."""
    fd = os.dup(root_fd)
    device = os.fstat(root_fd).st_dev
    try:
        for part in parts:
            try:
                os.mkdir(part, 0o700, dir_fd=fd)
            except FileExistsError:
                pass
            child = os.open(part, DIR_FLAGS, dir_fd=fd)
            if os.fstat(child).st_dev != device:
                os.close(child)
                raise ArchiveError("destination crosses a nested mount")
            os.close(fd)
            fd = child
        return fd
    except BaseException:
        os.close(fd)
        raise

def digest(stream):
    h = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(block)
    return h.hexdigest()

def inspect_archive(path):
    with tarfile.open(path, "r:gz") as tar:
        for m in tar:
            safe_parts(m.name.rstrip("/"))
            if not (m.isfile() or m.isdir()):
                raise ArchiveError("archive contains a symlink or other unsupported member")
            if sensitive_name(m.name):
                raise ArchiveError("archive contains a potentially sensitive filename; review committed files")

def exclusive_writer(name, fd):
    return os.fdopen(os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | FILE_FLAGS, 0o600, dir_fd=fd), "wb")

def copy_checked(local, fd):
    with local.open("rb") as src:
        expected = digest(src)
        src.seek(0)
        with exclusive_writer("source.tar.gz", fd) as dst:
            shutil.copyfileobj(src, dst, 1024 * 1024)
            dst.flush()
            os.fsync(dst.fileno())
    with os.fdopen(os.open("source.tar.gz", os.O_RDONLY | FILE_FLAGS, dir_fd=fd), "rb") as received:
        actual = digest(received)
    if actual != expected:
        raise ArchiveError("read-back SHA256 mismatch; incomplete archive, no completion manifest")
    return expected

def archive(repo, mount_root, dest, reviewed=False):
    if not reviewed:
        raise ArchiveError("explicit --reviewed required after inspecting all committed files for secrets and private data")
    if not hasattr(os, "O_NOFOLLOW") or not hasattr(os, "O_DIRECTORY"):
        raise ArchiveError("required safe POSIX file operations unavailable")
    parts = safe_parts(dest)
    root = Path(mount_root).expanduser().resolve(strict=True)
    remote_type(root)
    repo = Path(git(Path(repo).expanduser(), "rev-parse", "--show-toplevel").decode().strip())
    if git(repo, "status", "--porcelain", "--untracked-files=all"):
        raise ArchiveError("dirty worktree; review and commit changes before archiving")
    commit = git(repo, "rev-parse", "HEAD").decode().strip()
    tracked = git(repo, "ls-tree", "-r", "-z", "--name-only", commit).decode("utf-8", errors="strict").split("\0")
    if any(sensitive_name(p) for p in tracked if p):
        raise ArchiveError("tracked potentially sensitive filenames detected; do not bypass or silently strip them")
    # Use built-in tar, then Python gzip: avoids repository custom tar.gz command.
    with tempfile.TemporaryDirectory(prefix="freenas-") as temp:
        tar_path = Path(temp) / "source.tar"
        archive_path = Path(temp) / "source.tar.gz"
        with tar_path.open("wb") as output:
            subprocess.run(["git", "-C", str(repo), "archive", "--format=tar", commit], stdout=output, check=True)
        with tar_path.open("rb") as source, gzip.open(archive_path, "wb") as gz:
            shutil.copyfileobj(source, gz)
        inspect_archive(archive_path)
        # All remote writes happen via descriptors on the checked mount.
        root_fd = os.open(root, DIR_FLAGS)
        try:
            same_mount(root, root_fd)
            dest_fd = open_relative(root_fd, parts)
            try:
                same_mount(root, root_fd)
                name = re.sub(r"[^\w.-]", "_", repo.name)[:70] + "-" + commit[:12] + "-" + uuid.uuid4().hex
                os.mkdir(name, 0o700, dir_fd=dest_fd)
                run_fd = os.open(name, DIR_FLAGS, dir_fd=dest_fd)
                try:
                    if os.fstat(run_fd).st_dev != os.fstat(root_fd).st_dev:
                        raise ArchiveError("run directory crosses a mount")
                    sha256 = copy_checked(archive_path, run_fd)
                    same_mount(root, root_fd)
                    manifest = {
                        "status": "complete", "commit": commit, "file": "source.tar.gz",
                        "sha256": sha256, "size_bytes": archive_path.stat().st_size,
                        "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                        "scope": "committed source snapshot only; not Git history, LFS objects or submodule contents"
                    }
                    # Last write is the completion marker. Missing or invalid JSON means incomplete.
                    with exclusive_writer("complete.json", run_fd) as output:
                        output.write((json.dumps(manifest, ensure_ascii=False, indent=2)+"\n").encode())
                        output.flush()
                        os.fsync(output.fileno())
                    same_mount(root, root_fd)
                    return root.joinpath(*parts, name), manifest
                finally:
                    os.close(run_fd)
            finally:
                os.close(dest_fd)
        finally:
            os.close(root_fd)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("repository")
    p.add_argument("nas_mount_root")
    p.add_argument("destination", nargs="?", default="Projects/GitHub-Archives")
    p.add_argument("--reviewed", action="store_true", help="confirm manual review of tracked contents, secrets and destination permissions")
    args = p.parse_args()
    try:
        result, manifest = archive(args.repository, args.nas_mount_root, args.destination, args.reviewed)
    except (ArchiveError, OSError, ValueError, subprocess.SubprocessError, tarfile.TarError) as exc:
        p.exit(1, "ERROR: "+str(exc)+"\nA partial directory may remain; do not treat it as a backup without a valid complete.json and verified hash.\n")
    print(result)
    print("SHA256:", manifest["sha256"])
    print("Source snapshot copied and read back. Keep independent backups; validate recovery separately.")

if __name__ == "__main__":
    main()
