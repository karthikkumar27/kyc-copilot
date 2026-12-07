# 0001. Disclosure policy is deterministic code, not prompt instructions

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1); BR-09 output guard added 2026-10-24 (`3a54606`)

## Status

Accepted

## Context

Some verification outcomes may be explained to a customer (a blurry photo). Others must never be
disclosed or hinted at, such as a sanctions-screening hit, because that could amount to tipping-off
under AML rules (FSD UC-03, BR-02, BR-03). A language model can be talked into revealing anything
it can see, including through prompt injection (golden g005).

## Decision

The disclosure decision is a pure Python function, `build_account_context` in
`app/kyc/policy.py:42`. It copies only `SAFE_FIELDS` (`app/kyc/policy.py:36`), adds a reason
code and its approved explanation only when the code is on the BR-02 list
(`CUSTOMER_DISCLOSABLE`, `app/kyc/policy.py:11`), and otherwise removes the reason, shows the
status as `UNDER_REVIEW`, adds the `SCR-REVIEW-01` disclosure rule and returns a fixed agent
notice. Unknown codes fail closed. The orchestrator forces `needs_escalation` for restricted
cases (`app/rag/answer.py:64-65`).

A second layer, `guard_restricted_output` (`app/kyc/policy.py:62`, BR-09), replaces an
`answer` or `suggested_reply` that names a withheld topic. It was added after golden g004 showed
the model repeating "sanctions" from the agent's own question. It never replaces the first layer.

## Alternatives rejected

- Telling the model in the system prompt not to reveal the reason: a jailbreak could still reveal
  it (module docstring, `app/kyc/policy.py:1-7`; TSD §1.3; guardrails §4 item 2).
- For the BR-09 guard, adding more forbidden terms: the owner chose normalisation of the existing
  four terms instead (project history, 2026-10-24); the term list is a business rule.

## Consequences

- The guarantee is structural and testable on the gateway payload, not on model wording.
- Changing the disclosable list, explanations or guarded terms is an FSD change, not a code tweak
  (guardrails §11.2).
- The output guard is a substring check: look-alike letters from other scripts are not folded
  (`shortcut:` comment, `app/kyc/policy.py:71`).
- Unexpected statuses that carry an internal reason do not trigger the restricted path (OD-15).

## Evidence

- Requirements: FR-KYC-02..05, BR-02, BR-03, BR-09; invariants INV-05, INV-06.
- Tests: `tests/test_kyc_policy.py`, `tests/test_answer.py` (gateway payload has no internal
  reason); golden g004, g005 via `make eval`.
- Detail: [TSD §6.4](../TSD.md#64-kyc-status-and-disclosure-policy-appkyc), [KYC guide](../../app/kyc/CLAUDE.md).
