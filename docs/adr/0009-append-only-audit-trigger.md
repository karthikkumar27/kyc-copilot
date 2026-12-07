# 0009. The audit log is append-only, enforced by the database

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1); Postgres integration evidence 2026-12-07 (`c9e926d`)

## Status

Accepted

## Context

Every question, upload and delete must leave a record that the application cannot later change
(FR-AUD-01..04). Relying on application code alone would let a bug or a future feature edit
history.

## Decision

`write_audit` (`app/db/audit.py:7`) only inserts. The migration adds a trigger function
(`migrations/versions/0001_initial.py:80`) and a `BEFORE UPDATE OR DELETE` trigger on
`audit_log` (`migrations/versions/0001_initial.py:84`) that raises `audit_log is append-only`.

## Alternatives rejected

None recorded.

## Consequences

- No application path can edit or delete audit rows; there is no audit update API (guardrails §4
  item 12).
- The trigger does not stop `TRUNCATE` or a table owner disabling it; full protection needs a
  low-privilege application role (T17).
- No retention or archival exists; the period is undecided (FR-AUD-05 Planned, OD-12).
- Re-ingest is not audited (T5, OD-08).

## Evidence

- Requirements: FR-AUD-01..04; invariant INV-13.
- Tests: `tests/integration/test_audit_append_only.py` (`UPDATE` and `DELETE` raise; row
  unchanged). The `detail` keys per action are not tested.
- Detail: [TSD §6.11](../TSD.md#611-audit-appdbauditpy), [TSD §7.3](../TSD.md#73-audit_logdetail-contents-by-action).
