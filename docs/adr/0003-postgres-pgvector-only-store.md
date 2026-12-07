# 0003. Postgres with pgvector is the only data store

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1)

## Status

Accepted

## Context

The system stores documents, chunks with embeddings, full-text vectors and an audit log, and must
filter retrieval by tenant and role in the same query that ranks (0002).

## Decision

Everything lives in PostgreSQL 16 with the pgvector extension (`migrations/versions/0001_initial.py:19`).
Chunks carry their embedding (`vector({dim})`, `migrations/versions/0001_initial.py:53`), a
generated `tsvector`, and denormalised `tenant_id` and `allowed_roles`, so one statement can
filter, search both ways and fuse. Locally the image is `pgvector/pgvector:pg16`; on GCP, Cloud SQL.

## Alternatives rejected

- A separate vector database: extra vector stores need a requirement and measured evidence
  (guardrails §4 item 15), and access filtering would have to be kept consistent across two systems.

## Consequences

- One transactional store: chunk replacement, cascade delete and the audit trigger use plain
  database guarantees (0009, 0011).
- The embedding dimension is fixed when the migration runs. Changing `EMBEDDING_DIM` or the
  embedding model needs a new migration and re-embedding every document (guardrails §8.3–§8.4).
- Changing a document's roles needs a re-ingest, because roles are copied onto chunks (T8).

## Evidence

- Requirements: FR-ASK-04, FR-ASK-05, FR-AUD-04.
- Tests: `tests/integration/` runs against `pgvector/pgvector:pg16`.
- Detail: [TSD §7](../TSD.md#7-data-design).
