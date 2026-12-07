# Architecture decision records: design

Roadmap Step 7 (Project 1). Short design: a documentation-only change.

## Intent

Record the architecture decisions already made in this codebase, so future maintainers, AI agents
and a bank team taking it to production know what was decided, why, and what it costs, and do not
re-decide or quietly undo it. The records are for reference; they change no behaviour.

## Goals, non-goals, anti-goals

- **Goals:** one record per decision that is already visible in the code, each traceable to files,
  requirement IDs and tests; an index; a pointer from the root `CLAUDE.md`.
- **Non-goals:** NFR/SLO catalogue, production-readiness register (revisit after Step 12 load
  tests), per-cloud reference diagrams, a committed roadmap (`docs/ROADMAP.md` stays personal and
  ignored).
- **Anti-goals:** a record that invents a decision, a target, a threshold or a date; a record that
  describes a Planned feature as built; a record that resolves an open decision (guardrails §20);
  copying TSD content instead of linking to it.

## Approaches

| Option | Trade-off | Outcome |
|---|---|---|
| A. Decision records only | Small, accurate, links to the TSD for detail | **Chosen by the user** |
| B. A plus a production-readiness register | Useful at handover, but mostly "open" rows and overlaps FSD §9 and guardrails §13.3/§20 | Deferred until Step 12 provides measurements |
| C. Full set with per-cloud reference diagrams | AWS and Azure are placeholders, so the diagrams would document unbuilt systems | Rejected |

## Design

- **Location:** `docs/adr/NNNN-kebab-title.md`, numbered from `0001`; index in `docs/adr/README.md`.
- **Record template:** Title; **Status** (`Accepted`, or `Accepted, partly implemented` with what is
  missing); **Context**; **Decision**; **Alternatives rejected** (only ones the code, docs or this
  project's history show were considered; otherwise say none are recorded); **Consequences**
  (benefits and costs, linking TSD §15 gaps and open decisions); **Evidence** (files with line
  numbers, requirement or invariant IDs, tests). Under one page each.
- **Dating (user's call):** a decision already in release 0.1.0 carries **2026-10-10**, the date
  of the FSD and TSD that describe that release. A later decision or change carries the date of
  the commit that introduced it, for example the BR-09 output guard and the `make eval` runner
  (2026-10-24, `3a54606`, `1b8af90`), and OD-19 and the Postgres integration tests (2026-12-07,
  `bc08d00`, `c9e926d`). A record that spans both gives both dates. No other dates are invented.
- **Candidate records** (the builder verifies each against the code and drops any without
  evidence):
  1. Disclosure policy is deterministic code, not prompt instructions; the BR-09 output guard is a
     second layer.
  2. Hybrid retrieval: pgvector cosine plus Postgres full-text (`simple`), fused with RRF, with the
     tenant and role filters inside both branches before ranking.
  3. Postgres with pgvector is the only data store (no separate vector database).
  4. Models only through the LiteLLM gateway and aliases (`chat-default`, `chat-fallback`,
     `embed-default`), with a fallback route.
  5. One image, several commands; cloud specifics behind Protocol adapters selected by environment
     variable.
  6. A single fixed pipeline: no agents, no tools, read-only copilot (BR-07, INV-12).
  7. Untrusted content is spotlighted and escaped; model output is JSON-mode, parsed and validated.
  8. PII is redacted on the way in (question and documents); output redaction is open (OD-01).
  9. The audit log is append-only, enforced by a database trigger.
  10. Identity: dev headers locally, refused in production; OIDC goes behind the `CurrentUser`
      contract (status: accepted, partly implemented).
  11. Ingestion is asynchronous through a queue, idempotent, with a transactional chunk replace.
  12. Quality evidence: deterministic golden-set checks and Postgres integration tests; LLM-judge
      metrics are not a gate (OD-19 decided).
- **Wiring:** add the index to the "Where to work" table in root `CLAUDE.md`. `AGENTS.md` already
  sends Codex to `CLAUDE.md`, so it needs no change.
- **Process:** branch `docs/architecture-decision-records`, `handoff.md` entries, PR, Codex review,
  merge on the user's approval.

## Left to the builder

Exact titles and wording, which candidates survive verification, and the order of records. Any
discrepancy found between code and FSD/TSD while writing is reported, not fixed (guardrails §1).
