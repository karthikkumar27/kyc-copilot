# Architecture decision records

Why the KYC copilot is built the way it is. Each record states one decision, the alternatives that
were rejected, what it costs, and the evidence (files, requirement and invariant IDs, tests). Read
the relevant record before changing a recorded decision; detail stays in the [TSD](../TSD.md) and
the [engineering guardrails](../rag-guardrails.md).

**Dates.** Decisions present in release 0.1.0 carry 2026-10-10, the date of the FSD and TSD that
describe that release. Later changes carry the date and commit that introduced them.

**Template.** `# NNNN. Title`, a `Date:` line, then `## Status`, `## Context`, `## Decision`,
`## Alternatives rejected`, `## Consequences`, `## Evidence`. Status is `Accepted`, or
`Accepted, partly implemented` with what is missing. A new decision takes the next number. A
replaced record keeps its file, and its status becomes `Superseded by NNNN`.

| # | Decision | Status |
|---|---|---|
| 0001 | [Disclosure policy is deterministic code, not prompt instructions](0001-disclosure-policy-in-code.md) | Accepted |
| 0002 | [Hybrid retrieval with access filters inside both branches](0002-hybrid-retrieval-filters-before-ranking.md) | Accepted |
| 0003 | [Postgres with pgvector holds all relational, vector and search data](0003-postgres-pgvector-only-store.md) | Accepted |
| 0004 | [Models are reached only through the LiteLLM gateway](0004-models-only-through-litellm-gateway.md) | Accepted |
| 0005 | [One image, several commands; cloud specifics behind adapters](0005-one-image-adapters-per-cloud.md) | Accepted, partly implemented |
| 0006 | [A single fixed, read-only pipeline: no agents, no tools](0006-single-read-only-pipeline.md) | Accepted |
| 0007 | [Untrusted content is spotlighted and escaped; model output is validated](0007-untrusted-input-and-validated-output.md) | Accepted |
| 0008 | [PII is redacted on the way in](0008-pii-redacted-on-the-way-in.md) | Accepted, partly implemented |
| 0009 | [The audit log is append-only, enforced by the database](0009-append-only-audit-trigger.md) | Accepted |
| 0010 | [Dev identity now; OIDC later behind the same CurrentUser contract](0010-dev-identity-now-oidc-behind-currentuser.md) | Accepted, partly implemented |
| 0011 | [Ingestion is asynchronous, idempotent and transactional](0011-async-idempotent-ingestion.md) | Accepted |
| 0012 | [Quality evidence comes from deterministic checks, not an LLM judge](0012-deterministic-quality-evidence.md) | Accepted, partly implemented |
