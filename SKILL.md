---
name: claims-reconciliation-workflows
description: Design, build, review, and test secure healthcare or finance claims reconciliation systems that import spreadsheet reports, normalize records, match claims to payments, prevent duplicate posting, classify reconciliation status, support follow-up queues, and export auditable results. Use for CSV/XLSX import mapping, payment reconciliation logic, schema design, data-quality checks, dashboard behavior, duplicate-upload protection, privacy review, and production-readiness work.
---

# Claims Reconciliation Workflows

Build reconciliation software around an explicit data contract, deterministic matching, idempotent imports, auditable results, and safe handling of sensitive data.

## Start with the operating context

1. Identify the source claim report, payer payment reports, file formats, and reporting period.
2. Ask for sample headers or synthetic files when column meaning is uncertain. Never infer ambiguous financial fields silently.
3. Confirm whether dates mean treatment, submission, payment, or settlement dates.
4. Confirm expected status semantics and when a pending claim becomes unpaid or requires follow-up.
5. Keep real patient data, government identifiers, payment files, credentials, and database dumps out of public artifacts.

Read [references/data-contract.md](references/data-contract.md) when defining fields, statuses, imports, or exports. Read [references/reconciliation-rules.md](references/reconciliation-rules.md) before implementing or reviewing matching. Read [references/privacy-security.md](references/privacy-security.md) before handling real files or preparing public material. Read [references/validation.md](references/validation.md) before declaring a workflow complete.

## Build the workflow

1. Parse and preview the source file without writing business records.
2. Detect the header row and normalize column names, dates, identifiers, names, and money.
3. Require explicit mapping for unresolved required fields; allow saved mapping templates by report type and payer.
4. Validate each row and report errors before confirmation.
5. Import inside a database transaction and attach every record to its source file.
6. Compute a file hash and a semantic row fingerprint before inserting payment records.
7. Run deterministic reconciliation from strongest to weakest evidence.
8. Persist the match method, confidence, variance, notes, run ID, and source record IDs.
9. Show filtered totals, matched records, unmatched payments, partial payments, rejections, and follow-up claims.
10. Export exactly the filtered result set with stable ordering.

## Guard financial correctness

- Use decimal or integer-minor-unit arithmetic. Never compare binary floating-point money directly.
- Treat a payment, cancellation, amendment, reversal, and refund as separate immutable events.
- Derive a claim settlement from the sum of accepted events; do not repeatedly increment a stored paid total during re-import.
- Make re-running the same import and reconciliation safe and idempotent.
- Prefer NRIC/member ID plus treatment date and payer/type over patient name. Normalize punctuation for secondary name comparison without weakening identifier checks.
- Do not force an ambiguous match. Store it as unmatched or manual review with candidate evidence.
- Recompute claim status from payment events and expected amount after every material change.
- Keep imported raw values and normalized values traceable.

## Deliver the smallest reliable implementation

For an MVP, implement:

- claim and payment imports with preview and mapping;
- database-backed master list;
- primary and secondary deterministic matching;
- duplicate file and duplicate payment protection;
- paid, partial, pending, unpaid, rejected, and unmatched outcomes;
- filtered dashboard and Excel/CSV exports;
- import history and reconciliation audit history;
- synthetic fixtures covering normal and edge cases.

Defer fuzzy matching, automated payer integrations, and complex manual adjustment workflows until deterministic behavior is tested.

## Validate before handoff

Run the project's type checks, tests, database checks, and production build. Exercise at least one realistic end-to-end flow: claim import, payment import, reconciliation, dashboard filter, and export. Include duplicate upload, punctuation differences, partial payment, cancellation/amendment, and unmatched payment cases.

Before publishing a repository or fixture set, run:

```bash
python scripts/check_public_safety.py .
```

Stop and ask the user before deleting data, rewriting reconciliation history, changing status semantics, or publishing anything that may contain sensitive information.
