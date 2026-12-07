# 0008. PII is redacted on the way in

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1)

## Status

Accepted, partly implemented: model output (`answer`, `suggested_reply`) is not redacted (OD-01).

## Context

Agents may paste personal data into questions, and SOP scans may contain it. Only redacted text
should be embedded, stored, sent to external model providers or written to the audit log
(NFR-PRV-01).

## Decision

- The question is redacted first (`app/rag/answer.py:30`); the redacted text is what gets embedded,
  searched, sent to the model and audited (`app/rag/answer.py:39`, `app/rag/answer.py:59`,
  `app/rag/answer.py:90`).
- Each extracted page is redacted before chunking and embedding (`app/rag/ingest.py:60-61`), so
  only redacted text is chunked, embedded, indexed and sent to the embedding model. The original
  uploaded file is stored unredacted in object storage (`app/api/documents.py:81`), because OCR
  and re-ingest need it.
- Redaction runs through the PII adapter (`app/adapters/pii/`): Presidio or Cloud DLP, followed by
  a deterministic regex pass for Malaysian identifiers, cards, phones and emails.

## Alternatives rejected

None recorded.

## Consequences

- Output redaction is undecided (OD-01, FSD Q1, T4); the raw model answer is written to the
  append-only audit log. Do not claim "redaction in and out".
- The regexes over-match long digit runs such as reference numbers (T11); Malay-name recall is
  unmeasured (T12).
- Original uploads keep any PII they contain. On GCP the bucket has uniform access and public
  access prevention (TSD §7.4); locally the files sit in the local storage adapter's directory.
  Deletion can report success without removing the file, and GCS versioning keeps old copies
  (OD-10).
- If the PII provider fails, the request must fail rather than proceed unredacted (guardrails §12).

## Evidence

- Requirements: FR-ASK-03, FR-ING-03, NFR-PRV-01; invariant INV-07.
- Tests: `tests/test_pii_regex.py` (patterns only; ordering is not tested, INV-07 evidence gap).
- Detail: [TSD §6.3](../TSD.md#63-adapter-layer-appadapters), [data handling](../../governance/data_handling.md).
