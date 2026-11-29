import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import archive_git_to_nas as a

class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.mount = self.root / "mock-nas"
        self.mount.mkdir()
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "FreeNAS test")
        (self.repo/"hello.txt").write_text("hello")
        self.git("add", ".")
        self.git("commit", "-qm", "test")
    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args])
    def run_archive(self, dest="Projects", reviewed=True):
        # Simulates only mount identification; Git, files, path handling and hashing are real.
        with patch.object(a, "remote_type", return_value="nfs"):
            return a.archive(self.repo, self.mount, dest, reviewed)
    def test_reject_unreviewed(self):
        with self.assertRaises(a.ArchiveError):
            self.run_archive(reviewed=False)
        self.assertFalse(list(self.mount.iterdir()))
    def test_reject_local_directory(self):
        with self.assertRaises(a.ArchiveError):
            a.archive(self.repo, self.mount, "Projects", True)
        self.assertFalse(list(self.mount.iterdir()))
    def test_bad_paths(self):
        for bad in ("/tmp", "../out", "safe/../out", "safe//out", ".", "C:/out", "safe\\out"):
            with self.subTest(bad=bad), self.assertRaises(a.ArchiveError):
                self.run_archive(bad)
    def test_symlink_destination(self):
        outside = self.root/"outside"
        outside.mkdir()
        (self.mount/"escape").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(OSError):
            self.run_archive("escape/sub")
        self.assertFalse(list(outside.iterdir()))
    def test_dirty_and_tracked_secret(self):
        (self.repo/".env").write_text("TEST_ONLY=not-a-real-secret")
        with self.assertRaises(a.ArchiveError):
            self.run_archive()
        self.git("add", ".env")
        self.git("commit", "-qm", "test sensitive filename")
        with self.assertRaises(a.ArchiveError):
            self.run_archive()
        self.assertFalse(list(self.mount.iterdir()))
    def test_committed_symlink(self):
        (self.repo/"link").symlink_to("hello.txt")
        self.git("add", "link")
        self.git("commit", "-qm", "test symlink")
        with self.assertRaises(a.ArchiveError):
            self.run_archive()
    def test_copy_readback_and_no_overwrite(self):
        p, m = self.run_archive()
        q, n = self.run_archive()
        self.assertNotEqual(p, q)
        self.assertTrue(p.exists())
        data = (p/"source.tar.gz").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), m["sha256"])
        self.assertEqual(json.loads((p/"complete.json").read_text()), m)
        with tarfile.open(p/"source.tar.gz","r:gz") as tar:
            self.assertEqual(tar.extractfile("hello.txt").read(), b"hello")
        self.assertEqual(m["commit"], n["commit"])
    def test_readback_failure_has_no_completion_marker(self):
        with patch.object(a, "digest", side_effect=["hash-expected","hash-corrupt"]):
            with self.assertRaises(a.ArchiveError):
                self.run_archive()
        self.assertFalse(list(self.mount.rglob("complete.json")))
    def test_mount_change_has_no_completion_marker(self):
        with patch.object(a, "remote_type", return_value="nfs"), patch.object(a, "same_mount", side_effect=[None,None,a.ArchiveError("disconnect")]):
            with self.assertRaises(a.ArchiveError):
                a.archive(self.repo,self.mount,"Projects",True)
        self.assertFalse(list(self.mount.rglob("complete.json")))
    def test_remote_mount_parsers(self):
        with patch.object(a.platform, "system", return_value="Darwin"), patch.object(a.subprocess,"check_output",return_value="//server/share on /Volumes/Mock (smbfs, nodev, nosuid)\n"):
            self.assertEqual(a.remote_type(Path("/Volumes/Mock")),"smbfs")
        with patch.object(a.platform, "system", return_value="Linux"), patch.object(a.subprocess,"check_output",return_value='{"filesystems":[{"target":"/mnt/mock","fstype":"nfs4"}]}'):
            self.assertEqual(a.remote_type(Path("/mnt/mock")),"nfs4")

if __name__ == "__main__":
    unittest.main()
