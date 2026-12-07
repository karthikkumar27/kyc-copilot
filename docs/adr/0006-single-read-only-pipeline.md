# 0006. A single fixed, read-only pipeline: no agents, no tools

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1)

## Status

Accepted

## Context

The copilot supports human agents on KYC questions. A tool or agent that can change state, or a
model that decides what to look up and reveal, would put the tipping-off protection (0001) and
verification decisions in the model's hands.

## Decision

`/ask` runs one fixed sequence in code: redact, KYC lookup, disclosure policy, embed, retrieve,
prompt, generate, parse, force escalation, audit (`app/rag/answer.py`). The only lookup is the
read-only KYC status provider, called by code, not chosen by the model. Nothing the model returns
is executed (NFR-SEC-03). The copilot never changes a verification decision (BR-07).

## Alternatives rejected

- Agents, multi-step LLM orchestration and tools with side effects: not without an approved
  requirement and measured evidence (guardrails §4 items 6 and 15).

## Consequences

- Behaviour is predictable and each stage is testable on its own.
- Actions such as the Attempt Override request (F5) are Planned and would be human-approved; they
  need an approved requirement before any code (INV-12).

## Evidence

- Requirements: BR-07, NFR-SEC-03; invariant INV-12.
- Tests: design only; `tests/test_answer.py` exercises the orchestration with mocks.
- Detail: [TSD §5.1](../TSD.md#51-post-ask), [risk register](../../governance/risk_register.md).
