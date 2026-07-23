# Privacy and security

Claims data may contain health and financial information. Apply least privilege and data minimization.

## Never publish

- real patient names, NRICs, member IDs, addresses, phone numbers, or dates tied to identifiable patients;
- original claim or payment spreadsheets;
- database dumps, screenshots containing patient data, logs, backups, or exported reports;
- `.env` files, connection strings, API keys, passwords, tokens, or private certificates.

Use clearly synthetic fixtures with impossible identifiers and fictional organizations. Do not merely mask a real record and call it synthetic.

## Application controls

- Require authentication and role-based authorization.
- Separate upload, reconciliation review, export, and administration permissions.
- Encrypt traffic and managed database storage.
- Keep an audit trail for imports, matches, manual overrides, exports, and deletions.
- Limit logs to technical identifiers; avoid patient names and full government identifiers.
- Validate file type, size, structure, and formula injection risks.
- Escape spreadsheet cells beginning with `=`, `+`, `-`, or `@` when exporting untrusted text.
- Define retention, backup, incident response, and deletion policies with the organization.

## Public repository review

Run the safety scanner, inspect Git history, review staged files, and confirm generated artifacts are synthetic before the first push. A `.gitignore` does not remove secrets that were already committed.
