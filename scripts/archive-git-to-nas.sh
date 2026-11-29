#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage:
  bash scripts/archive-git-to-nas.sh REPOSITORY_PATH NAS_MOUNT_ROOT [DESTINATION_RELATIVE_PATH]

Example:
  bash scripts/archive-git-to-nas.sh ~/Code/MyProject /Volumes/MyNAS Projects/GitHub-Archives

The NAS_MOUNT_ROOT must be the actual mounted SMB/NFS mount point.
The script archives the committed HEAD only and refuses a dirty worktree.
It never deletes source files or older archives.
USAGE
}

if [[ $# -lt 2 || $# -gt 3 ]]; then
  usage
  exit 2
fi

REPO_INPUT=$1
NAS_MOUNT_ROOT=$2
DEST_REL=\${3:-Projects/GitHub-Archives}

if [[ "$DEST_REL" == /* || "$DEST_REL" == *".."* ]]; then
  echo "ERROR: destination must be a safe relative path." >&2
  exit 2
fi

if [[ ! -d "$REPO_INPUT" ]]; then
  echo "ERROR: repository path does not exist: $REPO_INPUT" >&2
  exit 2
fi

if [[ ! -d "$NAS_MOUNT_ROOT" ]]; then
  echo "ERROR: NAS mount root is not available: $NAS_MOUNT_ROOT" >&2
  exit 2
fi

REPO_ROOT=$(git -C "$REPO_INPUT" rev-parse --show-toplevel 2>/dev/null) || {
  echo "ERROR: not a Git repository: $REPO_INPUT" >&2
  exit 2
}

# Refuse to write to an ordinary local directory when the NAS mount is absent.
case "$(uname -s)" in
  Darwin)
    if ! mount | grep -F " on \${NAS_MOUNT_ROOT} (" >/dev/null 2>&1; then
      echo "ERROR: path is not an active mount point. Refusing to write locally." >&2
      exit 3
    fi
    ;;
  Linux)
    MOUNT_TARGET=$(findmnt -n -o TARGET --target "$NAS_MOUNT_ROOT" 2>/dev/null || true)
    if [[ "$MOUNT_TARGET" != "$NAS_MOUNT_ROOT" ]]; then
      echo "ERROR: NAS_MOUNT_ROOT must be the exact mount point. Found: \${MOUNT_TARGET:-none}" >&2
      exit 3
    fi
    ;;
  *)
    echo "ERROR: automatic mount verification is unsupported on this OS." >&2
    echo "Refusing to write until the script is adapted and reviewed." >&2
    exit 3
    ;;
esac

if [[ -n "$(git -C "$REPO_ROOT" status --porcelain)" ]]; then
  echo "ERROR: worktree has uncommitted or untracked changes." >&2
  echo "Commit or intentionally archive those changes first." >&2
  exit 4
fi

COMMIT=$(git -C "$REPO_ROOT" rev-parse HEAD)
SHORT_SHA=\${COMMIT:0:12}
BRANCH=$(git -C "$REPO_ROOT" branch --show-current)
if [[ -z "$BRANCH" ]]; then
  BRANCH=detached
fi
SAFE_BRANCH=$(printf '%s' "$BRANCH" | tr '/ ' '--')
REPO_NAME=$(basename "$REPO_ROOT")
STAMP=$(date '+%Y%m%d-%H%M%S')

DEST_DIR="\${NAS_MOUNT_ROOT%/}/\${DEST_REL}"
mkdir -p "$DEST_DIR"

ARCHIVE_NAME="\${REPO_NAME}-\${SAFE_BRANCH}-\${SHORT_SHA}-\${STAMP}.tar.gz"
ARCHIVE_PATH="\${DEST_DIR}/\${ARCHIVE_NAME}"
TEMP_ARCHIVE="\${DEST_DIR}/.\${ARCHIVE_NAME}.tmp.$$"
MANIFEST_PATH="\${ARCHIVE_PATH}.manifest.txt"
TEMP_MANIFEST="\${MANIFEST_PATH}.tmp.$$"

cleanup() {
  rm -f "$TEMP_ARCHIVE" "$TEMP_MANIFEST"
}
trap cleanup EXIT

git -C "$REPO_ROOT" archive --format=tar "$COMMIT" | gzip -c > "$TEMP_ARCHIVE"

if command -v shasum >/dev/null 2>&1; then
  HASH=$(shasum -a 256 "$TEMP_ARCHIVE" | awk '{print $1}')
elif command -v sha256sum >/dev/null 2>&1; then
  HASH=$(sha256sum "$TEMP_ARCHIVE" | awk '{print $1}')
else
  echo "ERROR: neither shasum nor sha256sum is available." >&2
  exit 5
fi

{
  echo "repository_name: $REPO_NAME"
  echo "branch: $BRANCH"
  echo "commit: $COMMIT"
  echo "archive: $ARCHIVE_NAME"
  echo "sha256: $HASH"
  echo "created_at: $(date -Iseconds 2>/dev/null || date)"
  echo "note: git archive contains committed files only; submodule contents are not included."
} > "$TEMP_MANIFEST"

mv "$TEMP_ARCHIVE" "$ARCHIVE_PATH"
mv "$TEMP_MANIFEST" "$MANIFEST_PATH"

echo "Archive created:"
echo "$ARCHIVE_PATH"
echo "Manifest:"
echo "$MANIFEST_PATH"
echo "SHA256: $HASH"
echo "No source files or previous archives were deleted."
