#!/usr/bin/env bash
# Compatibility launcher for RAG Shortcut Lite.
set -euo pipefail
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ $# -ne 2 ]]; then
  echo "usage: $0 <vault-root> <task-category>" >&2
  exit 2
fi
exec python3 "$SCRIPT_DIR/src/rag_shortcut.py" "$1" "$2"
