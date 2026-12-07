# KYC Support Copilot

LimauPay is a fictional Malaysian e-wallet. Its read-only copilot helps support staff answer KYC questions using cited SOPs and live verification status. A human agent decides what to send to the customer.

## Where to work

| Area | Start here |
|---|---|
| Requirements and architecture | [FSD](docs/FSD.md) for business rules and their status. [TSD](docs/TSD.md) for contracts, implementation and known gaps. |
| Backend | [API](app/api/) for endpoints, [KYC](app/kyc/CLAUDE.md) for disclosure, [RAG](app/rag/CLAUDE.md) for ingestion, retrieval and answers. |
| Providers and UI | [Multi-cloud guide](docs/multicloud.md) for adapters. [UI guide](ui/CLAUDE.md) for the Streamlit console. |
| Evidence | [Backend tests](tests/), [UI tests](ui/tests/), [golden set and runner](eval/README.md), [governance](governance/). |

## Rules across the repo

- Use synthetic data only. Keep real customer records, production SOPs and secrets out of fixtures, logs and prompts.
- Enforce authorization on the server. Derive tenant and readable roles from the authenticated context. Apply both filters inside each retrieval branch before ranking.
- Keep restricted reasons out of model input. The disclosure policy supplies the approved script instruction and fixed agent notice. The server forces escalation and guards restricted output.
- Trace changes to a requirement ID, documented gap or approved task. Report code/spec discrepancies with the file, line and ID. Preserve the status of partial and planned work.
- Consult the relevant section of the [engineering guardrails](docs/rag-guardrails.md) for invariants and evidence (§3), approval conditions (§0–1), review (§18–19) and open decisions (§20). Report unverified properties explicitly.

## Commands from the repository root

| Task | Command |
|---|---|
| Backend setup and tests | `pip install -e ".[dev]"` then `pytest -q` (discovers `tests/`) |
| UI setup and tests | `pip install -r ui/requirements-dev.txt` then `pytest ui/tests -q` |
| Lint | `ruff check .` |
| Live golden set | `make up`, then `make seed`. Wait for the seeded SOPs to be ready, then run `make eval` (calls the model). |

## Working with the other agent

Claude Code and Codex share work through [handoff.md](handoff.md). Read the latest entry for your task before editing. When you are the next owner, check the branch and working diff, then append a `Working` entry. Before handing off, append a `Ready` entry naming the next owner, the files changed, the checks you ran, and one concrete next action. Use `Blocked` for a decision or dependency and `Done` when the goal is met.
