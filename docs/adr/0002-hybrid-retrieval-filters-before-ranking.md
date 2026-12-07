# 0002. Hybrid retrieval with access filters inside both branches

Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1); Postgres integration evidence 2026-12-07 (`c9e926d`)

## Status

Accepted

## Context

Agents ask both paraphrased questions and exact ones that hinge on codes such as `DOC_BLURRY` or
SOP IDs (FR-ASK-05). Documents are tagged with the roles that may read them, and data must never
cross tenants (BR-05, BR-06). A restricted chunk that reaches the candidate list can reach the
model.

## Decision

One SQL statement, `HYBRID_SQL` in `app/rag/retrieve.py:21`: a pgvector cosine branch and a
Postgres full-text branch (`simple` configuration, for mixed English and Bahasa Melayu), each
taking its top `k` candidates, fused with Reciprocal Rank Fusion (`RRF_K = 60`,
`app/rag/retrieve.py:19`). The tenant and role-overlap filter sits inside both branches,
before each branch orders and limits its candidates (`app/rag/retrieve.py:31`,
`app/rag/retrieve.py:40`).

## Alternatives rejected

- Vector-only or keyword-only retrieval: would miss exact codes or paraphrases (FR-ASK-05;
  guardrails §9.2).
- Filtering after ranking or after the model has seen chunks: prohibited (guardrails §4 item 3,
  NFR-SEC-01).
- A stemming text-search configuration: rejected for mixed English and Malay content (TSD §6.7;
  guardrails §9.2).

## Consequences

- Restricted and other-tenant chunks are never candidates, whatever their score.
- Filtered HNSW scans can return fewer than `k` rows for narrow roles (T10).
- There is no relevance threshold, so abstention on irrelevant results relies on the model
  (OD-06). Scores are not calibrated confidence.
- Any new retrieval path (re-ranker, cache, expansion) must re-apply the same filters.

## Evidence

- Requirements: FR-ASK-04, FR-ASK-05, NFR-SEC-01; invariant INV-02.
- Tests: `tests/integration/test_retrieval_filters.py` (real Postgres; filters before each
  branch's candidate limit, role and tenant); golden g011, g012.
- Detail: [TSD §6.7](../TSD.md#67-retrieval-appragretrievepy).
