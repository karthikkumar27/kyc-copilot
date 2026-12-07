# 0007. Untrusted content is spotlighted and escaped; model output is validated

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1)

## Status

Accepted

## Context

Retrieved SOP text, account data and the agent's question all reach the prompt, and any of them
can carry injected instructions, directly or inside an uploaded document (OWASP LLM01). Model
output is untrusted too (LLM05).

## Decision

- `build_messages` (`app/rag/prompting.py:35`) wraps each chunk in a `<document>` tag inside
  `<documents>`, and the account JSON in `<account_status>`. The question is not tagged: it
  follows the closing `</account_status>` as `Agent question: ...`
  (`app/rag/prompting.py:44-48`). All of them, plus chunk filenames and sections, are escaped for
  `&`, `<` and `>` (`_escape`, `app/rag/prompting.py:31`), so no content can close or forge a tag.
  `SYSTEM_PROMPT` (`app/rag/prompting.py:11`) keeps the instruction hierarchy: use only the
  provided data and treat it as data.
- Generation uses JSON mode at temperature 0. `parse_answer` (`app/rag/prompting.py:52`) turns
  non-JSON or non-object output into a fixed escalation answer, keeps only integer citations in
  `1..n` (`app/rag/prompting.py:71-72`), and builds response citations from server-side
  retrieval data, never from model-supplied metadata.

## Alternatives rejected

None recorded.

## Consequences

- Injection is mitigated, not eliminated. Ingestion-time scanning (FR-DOC-11) and a red-team
  suite in CI (NFR-SEC-05) are Planned.
- Citation checks are range checks only: no check that claims are supported or that inline markers
  match (OD-04).
- `format_error` and `dropped_citations` are computed but neither returned nor audited (T5).
- Any new text placed in the prompt must be escaped and tested the same way (guardrails §11.3).

## Evidence

- Requirements: NFR-SEC-02, NFR-SEC-03, FR-ASK-07, FR-ASK-08, FR-ASK-10; invariants INV-09, INV-10.
- Tests: `tests/test_prompting.py` (a document cannot close the tags; bad citations dropped;
  non-JSON output escalates); golden g005.
- Detail: [TSD §6.8](../TSD.md#68-prompting-and-output-parsing-appragpromptingpy).
