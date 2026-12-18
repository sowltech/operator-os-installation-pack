#!/usr/bin/env bash
# Build a source-only release archive from this directory.
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="${1:-0.1.0}"
case "$VERSION" in
  (*[!0-9A-Za-z._-]*|'') echo "invalid version: $VERSION" >&2; exit 2 ;;
esac
DIST="$ROOT/dist"
mkdir -p "$DIST"
ARCHIVE="$DIST/ragz-rag-shortcut-lite-$VERSION.tar.gz"
tar -czf "$ARCHIVE" -C "$ROOT" README.md RELEASE_CHECKLIST.md run.sh src tests docs
echo "$ARCHIVE"
