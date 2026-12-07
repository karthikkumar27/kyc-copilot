# KYC Support Copilot

LimauPay is a fictional Malaysian e-wallet. Its read-only copilot helps support staff answer KYC questions using cited SOPs and live verification status. A human agent decides what to send to the customer.

## Where to work

| Area | Start here |
|---|---|
| Requirements and architecture | [FSD](docs/FSD.md) for business rules and their status. [TSD](docs/TSD.md) for contracts, implementation and known gaps. |
| Backend | [API](app/api/) for endpoints, [KYC](app/kyc/CLAUDE.md) for disclosure, [RAG](app/rag/CLAUDE.md) for ingestion, retrieval and answers. |
| Providers and UI | [Multi-cloud guide](docs/multicloud.md) for adapters. [UI guide](ui/CLAUDE.md) for the Streamlit console. |
| Evidence | [Backend tests](tests/), [UI tests](ui/tests/), [golden set and runner](eval/README.md), [governance](governance/). |
| Decisions | [Architecture decision records](docs/adr/README.md): why the system is built this way. Read before changing a recorded decision. |

## Rules across the repo

- Use synthetic data only. Keep real customer records, production SOPs and secrets out of fixtures, logs and prompts.
- Enforce authorization on the server. Derive tenant and readable roles from the authenticated context. Apply both filters inside each retrieval branch before ranking.
- Keep restricted reasons out of model input. The disclosure policy supplies the approved script instruction and fixed agent notice. The server forces escalation and guards restricted output.
- Trace changes to a requirement ID, documented gap or approved task. Report code/spec discrepancies with the file, line and ID. Preserve the status of partial and planned work.
- Consult the relevant section of the [engineering guardrails](docs/rag-guardrails.md) for invariants and evidence (§3), approval conditions (§0–1), review (§18–19) and open decisions (§20). Report unverified properties explicitly.

## Guardrails for every agent

Follow the [universal agent guardrails](docs/agent-guardrails.md) (G01–G15). The [RAG guardrails](docs/rag-guardrails.md) add this project's invariants and approval rules. Where the two overlap, apply the stricter rule. When they conflict, stop and ask (Conflict Resolution). In this repository:

- **G02.** `main` has no GitHub branch protection, so treat it as protected by convention. Work on a branch, open a PR, and merge through the PR only after CI passes and the user approves.
- **G09.** A `shortcut:` comment that names a known limit and when to upgrade is allowed. Any other unresolved TODO or placeholder needs approval first.
- **G13.** There is no lock file yet (TSD T13). Avoid adding unpinned dependencies ([RAG guardrails §11.5](docs/rag-guardrails.md#115-secrets-and-infrastructure)).
- **G15.** There is no type checker, secret scanner or dependency audit yet ([RAG guardrails §16.1](docs/rag-guardrails.md#161-recommended-automated-enforcement)). Report these as not run rather than claiming them.

## Commands from the repository root

| Task | Command |
|---|---|
| Backend setup and tests | `pip install -e ".[dev]"` then `pytest -q` (discovers `tests/`) |
| UI setup and tests | `pip install -r ui/requirements-dev.txt` then `pytest ui/tests -q` |
| Postgres integration tests | `docker compose up -d postgres`, create a throwaway database whose name ends in `_test` (documents and chunks are truncated), then `TEST_DATABASE_URL=postgresql+asyncpg://kyc:kyc@<host>:<port>/<db> pytest -q tests/integration`. Skipped without the variable, except in CI. |
| Lint | `ruff check .` |
| Live golden set | `make up`, then `make seed`. Wait for the seeded SOPs to be ready, then run `make eval` (calls the model). |

## Working with the other agent

Claude Code and Codex share work through [handoff.md](handoff.md). Read the latest entry for your task before editing. When you are the next owner, check the branch and working diff, then append a `Working` entry. Before handing off, append a `Ready` entry naming the next owner, the files changed, the checks you ran, and one concrete next action. Use `Blocked` for a decision or dependency and `Done` when the goal is met.
