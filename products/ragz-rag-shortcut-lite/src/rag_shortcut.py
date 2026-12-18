#!/usr/bin/env python3
"""Local-only, read-only Obsidian recall-map path selector.

This tool selects existing Markdown files. It does not generate answers,
create embeddings, modify vault content, or call external services.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


class RetrievalError(Exception):
    """Expected input or vault validation failure."""


def inside(root: Path, candidate: Path) -> Path:
    """Resolve candidate and require it to remain within root."""
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root)
    except (OSError, RuntimeError, ValueError) as exc:
        raise RetrievalError(f"invalid or out-of-vault path: {candidate}") from exc
    return resolved


def select_pages(vault: Path, task: str) -> list[str]:
    if not task.strip():
        raise RetrievalError("task category must not be empty")
    try:
        root = vault.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise RetrievalError(f"vault root does not exist: {vault}") from exc
    if not root.is_dir():
        raise RetrievalError(f"vault root is not a directory: {vault}")

    map_path = inside(root, root / "00_INDEX" / "recall-map.md")
    if not map_path.is_file():
        raise RetrievalError("recall-map.md is not a regular file")

    matched: list[str] | None = None
    for line in map_path.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0].lower() in {"category", "---"}:
            continue
        if cells[0].strip().lower() == task.strip().lower():
            matched = [p.strip().strip("`").strip() for p in cells[2].split(",")]
            break
    if matched is None:
        raise RetrievalError(f"no match for task '{task}'")
    if not any(matched):
        raise RetrievalError(f"no pages configured for task '{task}'")

    output: list[str] = []
    for raw in matched:
        if not raw:
            continue
        relative = Path(raw)
        if relative.is_absolute():
            raise RetrievalError(f"absolute paths are not allowed: {raw}")
        # Reject traversal syntax even if normalization would land inside.
        if ".." in relative.parts:
            raise RetrievalError(f"path traversal is not allowed: {raw}")
        target = inside(root, root / relative)
        if not target.is_file() or target.suffix.lower() != ".md":
            raise RetrievalError(f"target must be an existing Markdown file: {raw}")
        rel = target.relative_to(root).as_posix()
        if rel not in output:
            output.append(rel)
    if not output:
        raise RetrievalError(f"no valid pages configured for task '{task}'")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault_root", type=Path)
    parser.add_argument("task_category")
    args = parser.parse_args()
    try:
        for page in select_pages(args.vault_root, args.task_category):
            print(page)
    except (RetrievalError, UnicodeError) as exc:
        print(f"rag-shortcut: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
