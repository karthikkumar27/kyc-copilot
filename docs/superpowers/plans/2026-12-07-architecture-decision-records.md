# Architecture Decision Records Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Record the twelve architecture decisions already present in the code as short, evidenced ADRs with an index, linked from the root `CLAUDE.md`.

**Architecture:** Documentation only. One Markdown file per decision in `docs/adr/`, an index `docs/adr/README.md`, one row in root `CLAUDE.md`. A throwaway check script (scratchpad, not committed) verifies structure, dates, cited paths, line numbers and links.

**Tech Stack:** Markdown; Python 3 standard library for the check script.

**Spec:** `docs/superpowers/specs/2026-12-07-architecture-decision-records-design.md`

## Global Constraints

- Location `docs/adr/NNNN-kebab-title.md`, numbered from `0001`; index `docs/adr/README.md`.
- Record sections, in order: `## Status`, `## Context`, `## Decision`, `## Alternatives rejected`, `## Consequences`, `## Evidence`. Under one page each.
- Status is `Accepted`, or `Accepted, partly implemented` followed by what is missing.
- Date line directly under the title: `Date: 2026-10-10 (release 0.1.0, per FSD/TSD v0.1)` for decisions in that release; later changes add `; <change> YYYY-MM-DD (<commit>)` using git dates (`3a54606` BR-09 guard and `03d39a2` gateway models 2026-10-24, `1b8af90` eval runner 2026-10-24, `bc08d00` OD-19 2026-12-07, `c9e926d` integration tests 2026-12-07). No other dates.
- Alternatives rejected: only alternatives shown in the code, FSD/TSD, guardrails or this project's history; otherwise write "None recorded."
- Never describe Planned work as built; never resolve an open decision (guardrails §20); link TSD sections instead of copying them.
- Code/spec discrepancies found while writing are reported in `handoff.md`, not fixed.
- No app, test or config changes.

## Review Focus

1. A cited `file:line` that points at the wrong line (code moved since FSD/TSD were written) → the check script verifies the line exists; the writer opens each one.
2. A record that states a Planned item (OIDC, output redaction, red team, eval thresholds) as implemented → each such record has status `Accepted, partly implemented` and names what is missing.
3. An "alternative rejected" with no source → must cite where it was considered or say "None recorded."
4. A post-release change dated 2026-10-10 → check script matches the date line against the allowed set.
5. Duplicated TSD content drifting from the TSD → records link to TSD sections for detail.

---

### Task 1: Branch, spec, check script

**Files:**
- Commit: `docs/superpowers/specs/2026-12-07-architecture-decision-records-design.md`, this plan
- Create (scratchpad, not committed): `check_adr.py`
- Modify: `handoff.md` (append `Working`)

- [ ] **Step 1:** `git checkout -b docs/architecture-decision-records` from `main` `f82c8f7`.
- [ ] **Step 2:** Write `check_adr.py <repo>`; it exits 1 and prints each problem when: a `docs/adr/0*.md` lacks any of the six sections in order; the date line is not one of the allowed forms; a backticked repo path (`app/`, `tests/`, `migrations/`, `config/`, `docs/`, `ui/`, `scripts/`, `eval/`, `deploy/`, `governance/`) does not exist; a `path:N` or `path:N-M` exceeds the file's line count; a relative Markdown link does not resolve; the index does not link every record.
- [ ] **Step 3:** Run it on an empty `docs/adr/`. Expected: reports the missing index.
- [ ] **Step 4:** Append the `Working` entry; commit spec, plan and `handoff.md`: `docs: ADR design and plan`.

### Task 2: Records 0001–0006

**Files:** Create `docs/adr/0001-disclosure-policy-in-code.md`, `0002-hybrid-retrieval-filters-before-ranking.md`, `0003-postgres-pgvector-only-store.md`, `0004-models-only-through-litellm-gateway.md`, `0005-one-image-adapters-per-cloud.md`, `0006-single-read-only-pipeline.md`

Evidence anchors per record (verify each line before citing):
- 0001: `app/kyc/policy.py` (`SAFE_FIELDS`, `build_account_context`, `guard_restricted_output`), `app/rag/answer.py`; FR-KYC-02..05, BR-02/03/09, INV-05/06; `tests/test_kyc_policy.py`, `tests/test_answer.py`; golden g004/g005. Dates: 2026-10-10; BR-09 guard 2026-10-24 (`3a54606`).
- 0002: `app/rag/retrieve.py` `HYBRID_SQL`; FR-ASK-04/05, NFR-SEC-01, INV-02; `tests/integration/test_retrieval_filters.py` (2026-12-07, `c9e926d`); T10, OD-06.
- 0003: `migrations/versions/0001_initial.py`, TSD §7; consequences: `EMBEDDING_DIM` fixed per migration (guardrails §8.3).
- 0004: `app/llm.py`, `config/litellm/local.yaml`, `config/litellm/gcp.yaml`, TSD §9; INV-17, NFR-REL-01; local models changed 2026-10-24 (`03d39a2`); T9, OD-11.
- 0005: `app/adapters/registry.py`, `app/adapters/factory.py`, `app/adapters/_placeholder.py`, `Dockerfile`, TSD §1.3/§4, `docs/multicloud.md`; NFR-PORT-01, FR-OPS-05; `tests/test_registry.py`. Status `Accepted, partly implemented`: AWS and Azure are placeholders.
- 0006: BR-07, INV-12, NFR-SEC-03, guardrails §4 items 6 and 15; F5 Attempt Override is Planned and human-approved only.

- [ ] **Step 1:** Write the six records under the Global Constraints.
- [ ] **Step 2:** Run `python check_adr.py .`. Expected: only "index missing".
- [ ] **Step 3:** Commit: `docs(adr): records 0001-0006`.

### Task 3: Records 0007–0012

**Files:** Create `docs/adr/0007-untrusted-input-and-validated-output.md`, `0008-pii-redacted-on-the-way-in.md`, `0009-append-only-audit-trigger.md`, `0010-dev-identity-now-oidc-behind-currentuser.md`, `0011-async-idempotent-ingestion.md`, `0012-deterministic-quality-evidence.md`

Evidence anchors:
- 0007: `app/rag/prompting.py` (`SYSTEM_PROMPT`, escaping, `parse_answer`); NFR-SEC-02/03, INV-09/10; `tests/test_prompting.py`; OD-04, T5.
- 0008: `app/rag/answer.py`, `app/rag/ingest.py`, `app/adapters/pii/`; FR-ASK-03, FR-ING-03, INV-07; `tests/test_pii_regex.py`. Status `Accepted, partly implemented`: output redaction open (OD-01, T4); T11, T12.
- 0009: `migrations/versions/0001_initial.py` trigger, `app/db/audit.py`; FR-AUD-01..04, INV-13; `tests/integration/test_audit_append_only.py` (2026-12-07, `c9e926d`); T17, OD-12.
- 0010: `app/security.py`, `app/config.py` `_guard_production`; FR-AUTH-01..03, INV-14; status `Accepted, partly implemented`: OIDC not built, production cannot serve (OD-13, OD-14).
- 0011: `app/rag/ingest.py`, `app/adapters/queue/`, TSD §5.2/§5.4; FR-ING-01/05/06, FR-DOC-06, INV-20; `tests/integration/test_ingest_idempotency.py`; T1, T2, T3.
- 0012: `scripts/eval.py`, `eval/golden/kyc_v0.jsonl`, `tests/integration/`; NFR-QUAL-01 (Planned), OD-19 (decided 2026-12-07, `bc08d00`), runner 2026-10-24 (`1b8af90`). Status `Accepted, partly implemented`: thresholds and LLM-judge metrics not computed.

- [ ] **Step 1:** Write the six records.
- [ ] **Step 2:** Run `python check_adr.py .`. Expected: only "index missing".
- [ ] **Step 3:** Commit: `docs(adr): records 0007-0012`.

### Task 4: Index, wiring, handoff, PR

**Files:** Create `docs/adr/README.md`; modify root `CLAUDE.md` ("Where to work" table, one row); `handoff.md`.

- [ ] **Step 1:** Write `docs/adr/README.md`: one paragraph on purpose and the dating rule, the record template headings, a table (number, title link, status, date). New decisions get the next number; a superseded record keeps its file and its status becomes `Superseded by NNNN`.
- [ ] **Step 2:** Add to root `CLAUDE.md` "Where to work": `| Decisions | [Architecture decision records](docs/adr/README.md): why the system is built this way. Read before changing a recorded decision. |`
- [ ] **Step 3:** Run `python check_adr.py .` and `git diff --check`. Expected: no problems.
- [ ] **Step 4:** Append `Ready` to `handoff.md` naming Codex, with checks run and any discrepancies found; commit `docs(adr): index and CLAUDE.md link`; push; open PR with the guardrails-style summary. Merge only on the user's approval.
