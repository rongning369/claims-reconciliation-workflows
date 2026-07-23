# Validation checklist

## Import

- CSV and XLSX parse correctly, including title rows before headers.
- Required columns are detected or clearly requested.
- Invalid dates and money produce row-level errors.
- Preview matches the committed normalized records.
- Exact duplicate files and overlapping payment rows are idempotent.

## Reconciliation

- Strong identifiers outrank name similarity.
- Name punctuation differences do not block an identifier-based match.
- Same-person, same-date multiple claims require amount or unique reference disambiguation.
- Partial payments, multiple payments, negative cancellations, amendments, and rejections produce correct net settlement.
- Ambiguous records remain unmatched for review.
- Re-running a reconciliation produces the same result.

## Dashboard and export

- Cards, tables, health metrics, and exports use the same filtered dataset.
- Status definitions are visible and consistent.
- Date filters clearly identify treatment date versus payment date.
- Sorting is stable and exported rows follow the selected order.
- Follow-up-only behavior is explicit rather than silently applied.
- Long tables remain usable with scrolling and frozen headers.

## Production readiness

- Type checks, unit tests, integration tests, migrations, and production build pass.
- Authentication, authorization, audit logging, backup, restore, and monitoring are configured.
- Sensitive fields are masked in non-production environments.
- Real-file testing happens only in an approved private environment.
- A rollback and data-correction process exists for incorrect imports or matches.
