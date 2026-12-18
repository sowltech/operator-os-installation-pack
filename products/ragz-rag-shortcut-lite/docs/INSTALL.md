# Installation and first run

## Requirements
- macOS or Linux
- Python 3.11 or later
- Bash
- Existing Obsidian vault with `00_INDEX/recall-map.md`

## Install
1. Extract the supplied release archive.
2. Keep the extracted `ragz-rag-shortcut-lite` directory in a stable location.
3. Ensure the vault's recall map contains category rows and vault-relative Markdown paths.
4. Run the launcher with Bash:

```bash
bash run.sh "/absolute/path/to/your-vault" "sales-email"
```

The first argument is the vault root; the second is an exact task category (case-insensitive). The command prints safe vault-relative Markdown paths. It does not open the selected notes.

## Validate
Run the automated suite:

```bash
python3 -m unittest discover -s tests -v
```

## Troubleshooting
- Missing recall map: create `00_INDEX/recall-map.md`.
- Unknown category: add the category to the recall map.
- Missing target: correct the path; targets must already exist and end in `.md`.
- Unsafe path: remove absolute paths, `..` components and symlinks that leave the vault.
- Python unavailable: install Python 3.11+ from the official Python distribution for your operating system.

## Uninstall
Delete the extracted product directory. Lite does not install a background service or modify the vault.

## Limitations
Lite is a path selector, not an AI chat interface. It does not create embeddings, generate answers, or automatically ingest documents.
