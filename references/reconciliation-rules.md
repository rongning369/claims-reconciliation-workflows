# Reconciliation rules

## Normalize before matching

- Trim identifiers and compare them case-insensitively.
- Normalize names to uppercase Unicode text, collapse whitespace, and ignore punctuation only for comparison.
- Parse dates with an explicit locale and convert them to ISO dates.
- Parse parentheses around money as negative values.
- Map payer-specific claim types and transaction types to canonical values.

## Match hierarchy

Apply rules in order and require uniqueness at each level:

1. Payer claim ID or invoice number + payer/type + compatible amount.
2. Patient identifier + treatment/visit date + payer/type; use amount to disambiguate.
3. Patient identifier + date window + payer/type when payer reports use a documented shifted date.
4. Normalized patient name + clinic + compatible amount + limited date window, marked lower confidence.

If more than one claim remains plausible, do not match automatically. Return candidate evidence for manual review.

## Settlement calculation

Aggregate immutable payment events assigned to a claim:

```text
net_paid = sum(payment and adjustment events)
variance = expected_payment - net_paid
```

- `net_paid == expected_payment`: Paid
- `0 < net_paid < expected_payment`: Partial Paid
- `net_paid == 0` and due according to policy: Unpaid
- explicit rejection: Rejected, unless a later authoritative paid event supersedes it under a documented rule
- unmatched payment event: Unmatched Payment, not a synthetic claim

Use a configured currency tolerance, normally one cent.

## Amendments and cancellations

Record every event. Example: a payment of 54.50 and a cancellation of 47.00 produce net paid of 7.50 unless business evidence says the cancellation reverses a different historical payment. Link related payer claim IDs or references and surface the event breakdown in audit views.

Never replace a negative event with zero and never count the same event twice.

## Idempotency

Protect both levels:

- File-level key: report type + cryptographic content hash.
- Row-level key: deterministic fingerprint built from payer, transaction type, payer claim ID/reference, patient identifier, visit date, payment date, and signed amount.

Reject an exact duplicate file. For overlapping files, skip existing row fingerprints and import only new events. Reconciliation should be recomputable from events, not performed as a one-way increment of `paid_amount`.

## Audit evidence

Persist match method, confidence, rule version, reconciliation run, source file, source row, candidate count, amount variance, and operator override. Manual overrides require a reason and should not erase the automated result.
