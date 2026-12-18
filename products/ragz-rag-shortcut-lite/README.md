# RAG Shortcut Lite

A local-only, read-only Obsidian recall-map path selector.

## Honest feature scope

Lite selects existing Markdown files from a customer's vault using a task category in `00_INDEX/recall-map.md`. It prints validated, vault-relative paths for an assistant or operator to open.

Lite does **not** generate AI answers, parse natural-language questions, create embeddings, index documents automatically, call a hosted service, or modify vault content. Those capabilities are not part of this release.

## Requirements

- macOS or Linux
- Python 3.11+
- Bash
- An Obsidian vault containing `00_INDEX/recall-map.md`

No third-party Python packages are required.

## Recall map format

```markdown
| Category | Description | Pages |
|---|---|---|
| sales-email | Sales correspondence | `Clients/Acme.md`, `System/Sales.md` |
```

Each referenced page must exist, be a Markdown file, and resolve within the vault. Absolute paths, traversal components and symlinks escaping the vault are rejected.

## Run

```bash
bash run.sh "/path/to/vault" "sales-email"
```

Successful output contains one vault-relative path per line. Invalid input or unsafe/missing paths return exit code 2 and write an error to stderr. The tool does not open or read selected note contents.

## Test

```bash
python3 -m unittest discover -s tests -v
```

GitHub Actions runs the test suite on Ubuntu and macOS with Python 3.11 and 3.12.

## Privacy and safety

The tool performs local path selection only. It does not transmit vault contents. The calling assistant or operator is responsible for opening returned paths and must apply the customer's access controls. Do not place confidential customer notes in public sample fixtures or test data.

## Release status

This directory is a release candidate under review, not a declared production release. The PR must pass CI and receive human review before use with customer data. Commercial licensing, redistribution rights, payment, fulfilment and support terms must be confirmed separately before sale.
