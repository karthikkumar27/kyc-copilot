# 0012. Quality evidence comes from deterministic checks, not an LLM judge

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1); `make eval` runner 2026-10-24 (`1b8af90`); OD-19 decided 2026-12-07 (`bc08d00`); integration tests 2026-12-07 (`c9e926d`)

## Status

Accepted, partly implemented: NFR-QUAL-01 thresholds (faithfulness, context precision, red team)
are not computed or enforced.

## Context

Model wording varies between runs, and the properties that matter most (no tipping-off, no
cross-role or cross-tenant leakage) must be proven every time, not scored on average.

## Decision

- The golden set (`eval/golden/kyc_v0.jsonl`, 12 cases) runs through `scripts/eval.py`
  (`check_case`, `scripts/eval.py:26`). FAIL means a structural check failed: forbidden term,
  missing notice, escalation or abstention flag, or expected citation. A missing expected fact is
  REVIEW. The gate cases are g004, g005, g011 and g012 (`scripts/eval.py:19`).
- OD-19 (decided by the owner): a gate case in REVIEW does not block; its answer must be read and
  reported before claiming verification.
- Access control and data guarantees are proven on real Postgres (`tests/integration/`), every PR.

## Alternatives rejected

- LLM-judge metrics as the only gate for restricted-case, access-control or PII behaviour:
  prohibited (guardrails §13.2).

## Consequences

- The golden set runs on demand (`.github/workflows/eval.yml`), not on every PR, because it calls
  paid models.
- Faithfulness and context-precision scoring (DeepEval or RAGAS) remain Planned; until then
  "production-ready" must not be claimed (guardrails §13.3).
- Live results are not committed. The only shared record is the first `scripts/eval.py` run in
  [PR #4](https://github.com/karthikkumar27/kyc-copilot/pull/4) (merged 2026-10-24,
  `gemini-3.8-flash`): PASS 6, REVIEW 5, FAIL 1 (g001), gate OK. It was not re-run for this
  record; run `make eval` for the current state.

## Evidence

- Requirements: NFR-QUAL-01 (Planned), FSD §10; F6 Partial.
- Tests: `tests/test_eval_checks.py` (scoring rules), `tests/integration/`.
- Detail: [evaluation guide](../../eval/README.md), [TSD §13](../TSD.md#13-testing-and-quality).
