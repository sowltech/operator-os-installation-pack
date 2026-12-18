# Privacy and security statement — release-candidate draft

## Data handled by Lite
Lite reads the recall-map file to select paths and checks that each referenced target exists, resolves inside the configured vault, and is a Markdown file. It prints relative paths. It does not read the selected note contents, transmit vault data, or call a remote service.

## Important boundary
A downstream assistant, script or operator may open the returned paths. That downstream component is outside Lite's control. The customer must ensure that the downstream tool has appropriate access permissions and does not send confidential content to an unauthorised service.

## Security controls in this candidate
- Resolve the vault root and target paths.
- Reject absolute paths and explicit parent-directory traversal.
- Reject symlink targets that resolve outside the vault.
- Require existing Markdown files.
- Keep the tool local and read-only.

## Remaining review
- Review race conditions involving symlink replacement between validation and downstream file opening.
- Test platform-specific path behaviour on supported macOS and Linux versions.
- Confirm the downstream consumer revalidates paths at time of open.
- Review customer data handling for any optional future AI integrations.
- Do not use production customer data until the release gates are approved.

This draft is not a legal privacy notice, data-processing agreement, or certification. Obtain appropriate legal review before commercial publication.
