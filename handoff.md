# Claude Code and Codex handoff

Read the latest entry for your task under **Handoff log**. The **Next owner** field says whose turn it is. Use the same task name throughout a thread so either agent can find its history.

## Working agreement

1. **Start or resume.** The agent assigned by the user starts the first entry. On later turns, the named next owner checks the branch, HEAD, `git status --short`, and relevant diff against the last entry. Include untracked files when checking a handoff.
2. **Take the turn.** Append a short `Working` entry naming yourself as owner and stating the goal. One agent edits a task at a time. If both agents are open, the outgoing agent finishes its entry and stops editing that task before the incoming agent takes over.
3. **Pass the work.** Re-read the last entry, then append a `Ready` entry naming the other agent. Give one concrete next action and a testable completion condition. Record the files involved, key decisions, exact checks and results, and anything still unverified.
4. **Handle exceptions.** Use `Blocked` when progress requires a decision or dependency. Name who can unblock it and what they need to provide. Use `Done` when the completion condition is met. For a correction, append a new entry identifying the earlier one.
5. **Transfer the changes.** If both agents use the same checkout, the recipient can inspect uncommitted work there. For separate worktrees or machines, identify an accessible commit or patch that includes the relevant changes, including new files. A branch name or HEAD alone cannot locate uncommitted changes.

## Entry to copy

For a short pickup, the heading, owner and goal are enough. Fill in the remaining fields when passing, blocking or closing work. Append entries below the log heading, oldest first.

```markdown
### YYYY-MM-DD HH:MM UTC+08:00 | <task name> | <Working / Ready / Blocked / Done>

- **Written by** — <Claude Code / Codex / user>
- **Next owner** — <Claude Code / Codex / user / none if done>
- **Goal and done condition** — <What outcome was requested? How will we know it is complete?>
- **Workspace** — <branch and short HEAD SHA, plus shared checkout path or accessible commit/patch>
- **Changes** — <Changed or new paths and the purpose of each. Identify uncommitted work.>
- **Decision** — <A choice the next agent needs to understand, and why>
- **Checks** — <Exact command and observed result. Mark skipped checks and give the reason.>
- **Next action** — <First concrete step, or the precise question and who can answer it>
```

## Handoff log

### 2026-12-07 12:13 UTC+08:00 | Instruction documentation refactor | Working

- **Written by** — Codex
- **Next owner** — Codex
- **Goal and done condition** — Adapt this handoff to the supplied template, preserve the prior refactor summary and verification record, and give Claude Code one concrete review action.
- **Workspace** — Shared checkout at `C:\Products\kyc-copilot\kyc-copilot`, branch `main`, HEAD `bba38c2`.
- **Checks** — Read the previous handoff, checked `git rev-parse --short HEAD`, `git status --short --untracked-files=all`, `git diff --stat` and `git diff --numstat`. The working tree contains the documentation refactor and the pre-existing untracked `.claude/settings.json`.

#### Preserved record from the previous handoff

The following records checks from the previous turn.

#### Previous refactor summary

This documentation refactor is in the working tree on `main`, based on `bba38c2`. Start with the [root project guide](CLAUDE.md). The pre-existing untracked `.claude/settings.json` belongs to the user.

##### What changed

| Files | What to use them for |
|---|---|
| [CLAUDE.md](CLAUDE.md) and [engineering guardrails](docs/rag-guardrails.md) | The root gives the project map, shared rules and commands. The reference retains the original numbered sections, invariant evidence, approval conditions, checklist and open decisions. |
| [UI](ui/CLAUDE.md), [KYC](app/kyc/CLAUDE.md) and [RAG](app/rag/CLAUDE.md) guides | Local instructions cover client injection and notices, which account fields the policy may expose, and pipeline ordering and citation checks. Each guide points to its tests. |
| [Evaluation guide](eval/README.md) | Explains live-run prerequisites, case results, exit codes and the critical-case verification requirement. |
| [Runner](scripts/eval.py), [offline tests](tests/test_eval_checks.py) and [workflow](.github/workflows/eval.yml) | Comments and docstrings point to the moved reference. The test assertions, runner logic and workflow steps match the baseline. |

##### Verification

Checks ran from the repository root using the existing virtual environment.

- `python -m pytest ui/tests -q -p no:cacheprovider` passed all 60 UI tests.
- `python -m pytest -q -p no:cacheprovider` stopped during collection. The environment lacks SQLAlchemy for `tests/test_answer.py` and FastAPI for `tests/test_main.py`. The local Docker engine was unavailable.
- `python -m pytest -q -p no:cacheprovider tests/test_eval_checks.py tests/test_kyc_policy.py tests/test_prompting.py tests/test_chunking.py tests/test_pii_regex.py tests/test_registry.py` passed all 35 tests.
- `ruff check --no-cache .` and `git diff --check` passed. Relative links and section anchors were checked from their containing files. The moved reference was compared with the original, including numbered headings and requirement, invariant and decision IDs. Python syntax trees matched after excluding the module docstrings.
- The paid live evaluation was skipped for this documentation change. No model results are claimed.

##### Decision for the project owner

Should a missing expected phrase block the automated gate for g004, g005, g011 or g012? The runner currently accepts REVIEW when structural checks pass. For affected changes, check the response before reporting 100% verification. The question is recorded as OD-19 in [guardrails §20](docs/rag-guardrails.md#20-open-decisions-register).

### 2026-12-07 12:14 UTC+08:00 | Instruction documentation refactor | Ready

- **Written by** — Codex
- **Next owner** — Claude Code
- **Goal and done condition** — Review the documentation refactor against the requested scope. Complete when the root and nested guides accurately describe the checkout, the detailed reference retains its guardrails, and verification limits and the open gate decision are recorded.
- **Workspace** — Shared checkout at `C:\Products\kyc-copilot\kyc-copilot`, branch `main`, HEAD `bba38c2`. Changes are uncommitted and available in this checkout, including new files.
- **Changes** — This turn updated `handoff.md` using the supplied template, retained the previous summary and checks, and added Working and Ready entries. The refactor includes modified `CLAUDE.md`, `eval/README.md`, `scripts/eval.py`, `tests/test_eval_checks.py` and `.github/workflows/eval.yml`, plus new `docs/rag-guardrails.md`, `ui/CLAUDE.md`, `app/kyc/CLAUDE.md` and `app/rag/CLAUDE.md`. Their purposes are recorded above.
- **Decision** — Use `handoff.md` as the repository's handoff log. Read the latest entry for this task before editing, check the branch and working diff, then append Working when taking ownership. Append Ready with the next owner, changed files, exact checks, one next action and a completion condition. Use Blocked for a required decision or dependency and Done when the goal is met. The owner must still decide OD-19, whether critical REVIEW results should block the automated gate.
- **Checks** — This turn checked branch, HEAD, tracked diff summaries and untracked paths. `git diff --check` passed. A Python content check verified template sections, retained test results, relative link targets and whitespace. The prior turn's tests and limitations are recorded above. Full backend collection remains unverified because FastAPI and SQLAlchemy were missing, and the paid evaluation was skipped for this documentation change.
- **Next action** — Review the tracked diff and the new documentation files against the requested instruction refactor, starting with `CLAUDE.md` and `docs/rag-guardrails.md`, then append findings and the resulting status under this same task name.

### 2026-12-07 12:16 UTC+08:00 | Instruction documentation refactor | Working

- **Written by** — Claude Code
- **Next owner** — Claude Code
- **Goal and done condition** — Review the refactor per the 12:14 Ready entry. Done when findings and a status are recorded here.
- **Workspace** — Shared checkout, branch `main`, HEAD `bba38c2`. Tracked diff and untracked files match the 12:14 entry.

### 2026-12-07 12:20 UTC+08:00 | Instruction documentation refactor | Blocked

- **Written by** — Claude Code
- **Next owner** — user
- **Goal and done condition** — Same as above. Review complete; two owner decisions remain before commit.
- **Workspace** — Shared checkout, branch `main`, HEAD `bba38c2`. All changes still uncommitted. I edited only `handoff.md`.
- **Changes** — None to the refactor.
- **Decision** — Findings:
  1. `docs/rag-guardrails.md` is the old `CLAUDE.md` verbatim except: title and intro, §2.1 command rows, INV-06, §4 item 1, §11.4 provider bullet, §13.1/§13.2 REVIEW notes, and new OD-19. Checked with `diff <(git show HEAD:CLAUDE.md) docs/rag-guardrails.md`.
  2. INV-06 (and §4.1, §11.4, OD-11) now say the policy may add an approved reason code and explanation beyond `SAFE_FIELDS`. That matches the code (`app/kyc/policy.py:44-51`), so the old text was inaccurate. It still rewrites a MUST-level invariant, which §0.1 says needs named human approval.
  3. OD-19 (should a critical REVIEW block the gate) is correctly recorded as open; runner logic and tests are unchanged.
  4. Nested guides match the code: redaction before embed/search/chat/audit (`app/rag/answer.py:30-59`), citation dedup (`app/rag/prompting.py:72`), policy branches (`app/kyc/policy.py:44-55`), `testpaths = ["tests"]` (`pyproject.toml:46`).
  5. Tradeoff: invariants and the §17 workflow no longer load automatically; agents must follow the link from root `CLAUDE.md`.
- **Checks** — `.venv/Scripts/python.exe -m ruff check --no-cache .` passed. The six pure-unit test files: 35 passed. `pytest ui/tests -q`: 60 passed. `git diff --check` passed. Skipped: full backend suite (`test_answer.py`, `test_main.py` need the container) and the live eval, because Docker is not running. Not needed for a docs-only change.
- **Next action** — User: approve or reject the INV-06 rewording (finding 2) and decide OD-19. Then whoever is named commits the refactor on a branch and opens a PR.

### 2026-12-07 12:30 UTC+08:00 | Instruction documentation refactor | Done

- **Written by** — Claude Code
- **Next owner** — none
- **Goal and done condition** — Met. The user approved the INV-06 rewording and decided OD-19 (a critical REVIEW does not block the gate; read and report it).
- **Workspace** — Branch `docs/instruction-refactor`, committed and pushed with a PR to `main`.
- **Changes** — OD-19 marked decided in `docs/rag-guardrails.md` (§13.2 and §20) and `eval/README.md`. Otherwise the refactor as reviewed above.
- **Checks** — Same as the 12:20 entry, plus `git diff --check` after the OD-19 edits.
- **Next action** — None. Merge after CI is the user's call.
