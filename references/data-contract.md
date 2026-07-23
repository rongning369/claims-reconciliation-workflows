# Data contract

## Canonical claim

Use stable identifiers and explicit dates:

- `claim_id`, `invoice_no`, `clinic_name`
- `patient_name`, `patient_identifier`
- `treatment_date`, `claim_type`, `payer_name`
- `claim_amount`, `expected_payment_amount`
- `paid_amount`, `payment_date`, `payment_reference`
- `status`, `variance_amount`, `remarks`, `follow_up_required`
- `source_file_id`, `created_at`, `updated_at`

Keep money as decimals or integer minor units. Keep dates as ISO `YYYY-MM-DD` after parsing, while retaining the raw source value for audit when practical.

## Canonical payment event

Store payment activity as immutable events:

- `payment_record_id`, `payment_report_id`
- `payer_name`, `claim_type`, `transaction_type`
- `patient_name`, `patient_identifier`
- `visit_date`, `submission_date`, `payment_date`
- `invoice_no`, `payer_claim_id`, `payment_reference`
- `claimed_amount`, `paid_amount`
- `fingerprint`, `raw_row`, `created_at`

Represent cancellation, reversal, and refund amounts with their financial sign. Do not overwrite the original claim or payment event.

## Status semantics

- `Pending`: imported claim awaiting sufficient reconciliation evidence; not automatically overdue.
- `Paid`: net accepted payment equals expected payment within the configured currency tolerance.
- `Partial Paid`: net accepted payment is positive and below expected payment.
- `Unpaid`: the business rule says payment is due and no accepted payment exists.
- `Rejected`: the payer explicitly rejected the claim or the latest authoritative outcome is rejection.
- `Unmatched`: a payment event cannot be assigned confidently to one claim.

Define the pending-to-unpaid aging rule explicitly. Never label all new pending claims unpaid immediately after import.

## Import contract

Use a staged flow: upload, parse, map, preview, validate, confirm, commit. Required mappings depend on report type. Reject duplicate target mappings and show row-level errors without exposing sensitive values in logs.

Store file name, content hash, report type, uploader, row count, error count, status, and timestamps. Saved mapping templates should be scoped by report type and payer.

## Export contract

Export the same filters and sorting visible to the user. Include stable identifiers, treatment date, payment date, expected amount, paid amount, variance, status, match method, and notes. Mask personal identifiers unless the recipient is authorized to receive the full value.
