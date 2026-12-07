# 0011. Ingestion is asynchronous, idempotent and transactional

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1); Postgres integration evidence 2026-12-07 (`c9e926d`)

## Status

Accepted

## Context

OCR and embedding are slow and can fail part-way. Queues redeliver jobs. A retried or repeated
job must never leave duplicate or half-written chunks, and the same file must not be indexed twice.

## Decision

- Upload stores the file, records the document as `queued` and enqueues ingestion; the worker
  (arq locally, Cloud Tasks with an HTTP worker on GCP) does the work (FR-ING-01).
- Uploads are deduplicated by SHA-256 per tenant (`app/api/documents.py:72-77`), backed by a
  unique constraint.
- The worker skips a `ready` document (`app/rag/ingest.py:45`) and replaces a document's chunks
  with a `DELETE` and `INSERT` in one transaction (`app/rag/ingest.py:82`); any error rolls back,
  sets `failed` with an error of up to 2,000 characters, and re-raises (`app/rag/ingest.py:98-102`).

## Alternatives rejected

None recorded.

## Consequences

- Locally, a re-ingest within an hour can be silently dropped by arq's job-ID dedup (T1), and
  ordinary exceptions are not retried (T2).
- Upload is not atomic across storage, database, queue and audit (T3).
- Chunk IDs change on every re-ingest, so old audit chunk IDs stop resolving (OD-05).

## Evidence

- Requirements: FR-ING-01, FR-ING-05..08, FR-DOC-06; invariant INV-20.
- Tests: `tests/integration/test_ingest_idempotency.py` (re-run replaces chunks, `ready` skipped,
  failure after the `DELETE` rolls back, no-text document fails, hash unique per tenant). The
  upload endpoint's dedup path is not tested.
- Detail: [TSD §5.2](../TSD.md#52-upload-and-ingestion), [TSD §5.4](../TSD.md#54-document-status-state-machine).
