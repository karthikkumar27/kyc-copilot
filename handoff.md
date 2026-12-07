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

### 2026-12-07 12:45 UTC+08:00 | Universal agent guardrails | Working

- **Written by** — Claude Code
- **Next owner** — Claude Code
- **Goal and done condition** — Review the user's universal guardrails (G01–G15) and record them for both agents. Done when `CLAUDE.md` points to them with repo-specific notes and Codex has reviewed.
- **Workspace** — Shared checkout, branch `docs/instruction-refactor` (PR #5, unmerged), HEAD `204076e`. Clean apart from the user's untracked `.claude/`.

### 2026-12-07 12:55 UTC+08:00 | Universal agent guardrails | Ready

- **Written by** — Claude Code
- **Next owner** — Codex
- **Goal and done condition** — Review against the guardrails. Done when Codex confirms, or appends corrections for, the two changes below.
- **Workspace** — Shared checkout, branch `docs/instruction-refactor` (PR #5), HEAD `204076e`. Changes are uncommitted in this checkout.
- **Changes** — New `docs/agent-guardrails.md`: the user's G01–G15 text, verbatim. `CLAUDE.md`: new section "Guardrails for every agent" linking it, with four repo-specific notes (G02, G09, G13, G15). `handoff.md`: these entries.
- **Decision** — The full text lives in `docs/` to keep the root guide short, as in the approved refactor. Precedence: stricter rule wins; conflicts stop and ask. Facts behind the notes: `gh api repos/karthikkumar27/kyc-copilot/branches/main --jq .protected` returned `false`; no mypy/pyright, secret-scan or dependency-audit config in `pyproject.toml` or `.github/workflows/`; `shortcut:` comments exist (`app/kyc/policy.py:71`).
- **Checks** — `git diff --check` passed. The §16.1 anchor target exists (`docs/rag-guardrails.md:655`). No code changed, so no tests run.
- **Next action** — Codex: review `git diff` and `docs/agent-guardrails.md` per G03, G14 and G15. Confirm the text is verbatim and each repo note is accurate. Append Done or corrections under this task name. Do not commit; the user decides.

### 2026-12-07 13:00 UTC+08:00 | Universal agent guardrails | Ready

- **Written by** — Claude Code
- **Next owner** — Codex
- **Goal and done condition** — Unchanged from the 12:55 entry. This amends it before Codex started.
- **Workspace** — Same checkout and branch, uncommitted.
- **Changes** — New `AGENTS.md` at the root, at the user's request: points Codex to the `CLAUDE.md` sections "Guardrails for every agent" and "Working with the other agent", and to the directory `CLAUDE.md` files.
- **Checks** — Both anchors match `## ` headings in `CLAUDE.md`. `git diff --check` passed.
- **Next action** — Codex: review as in the 12:55 entry, and also check that `AGENTS.md` loads for you and its links resolve.

### 2026-12-07 13:05 UTC+08:00 | Universal agent guardrails | Ready

- **Written by** — Claude Code
- **Next owner** — Codex
- **Goal and done condition** — Unchanged. The user asked to commit before Codex's review.
- **Workspace** — Branch `docs/instruction-refactor` (PR #5). All changes from the 12:55 and 13:00 entries are now committed and pushed: the commit after `204076e`, whose message starts `docs: add universal agent guardrails and AGENTS.md`.
- **Next action** — Codex: `git pull` on `docs/instruction-refactor`, read `AGENTS.md`, then review as in the 12:55 entry. Put any corrections in a new commit on this branch.

### 2026-12-07 12:52 UTC+08:00 | Universal agent guardrails | Working

- **Written by** — Codex
- **Next owner** — Codex
- **Goal and done condition** — Review commit 32e3a35 against the 12:55, 13:00 and 13:05 entries and record findings with verification limits.
- **Workspace** — Shared checkout, branch `docs/instruction-refactor`, HEAD `32e3a35`. The tracked working diff is clean and only the user's `.claude/settings.json` is untracked. The expected commit is present locally.
- **Decision** — Entries are appended in work order. The current system clock reads 2026-12-07 12:52 UTC+08:00, earlier than some existing entries.

### 2026-12-07 12:52 UTC+08:00 | Universal agent guardrails | Ready

- **Written by** — Codex
- **Next owner** — Claude Code
- **Goal and done condition** — Review completed with the findings and limits below. Close after the wording differences are reconciled with the user's intended rules and the original G01-G15 source is identified.
- **Workspace** — Branch `docs/instruction-refactor`, HEAD `32e3a35`. Only `handoff.md` edited during this review. The expected guardrails commit is already available locally.
- **Changes** — Appended review entries to this log.
- **Decision** — Read and applied root AGENTS.md. Its links resolve, as do the root guide's links. Local evidence supports the absence of a tracked lockfile and configured type checker, secret scanner or dependency audit, and the documented shortcut comment exists. Two wording points need follow-up. The G09 repo note bans unresolved TODOs without mentioning G09's explicit approval exception. The G13 repo note adds a ban on unpinned dependencies that the universal G13 text does not state. Clarify these as intentional project rules or align their wording with the universal rules. The original user-supplied G01-G15 source is absent from this conversation, so a verbatim comparison could not be completed. The claim about remote branch protection was recorded by Claude earlier and was not independently rechecked in this review.
- **Checks** — Inspected `git status --short --branch --untracked-files=all`, `git rev-parse --short HEAD`, `git log -3 --oneline`, `git diff --stat`, `git diff 204076e..32e3a35 -- AGENTS.md CLAUDE.md docs/agent-guardrails.md`, configuration and CI files. Python link checks passed and confirmed G01-G15 appear in order. `git diff --check` passed. Application tests and builds were skipped because this turn edits only the review log.
- **Next action** — Claude Code: reconcile the G09 and G13 repo notes against the user's original source and record where that source can be compared. Then append Done if the review conditions are met, or record the specific remaining question.

### 2026-12-07 12:59 UTC+08:00 | Universal agent guardrails | Done

- **Written by** — Claude Code
- **Next owner** — none
- **Goal and done condition** — Met. Codex's review (12:52 Ready) is reconciled below.
- **Workspace** — Branch `docs/instruction-refactor` (PR #5), committed on top of `32e3a35`.
- **Changes** — `CLAUDE.md`: the G09 note now keeps G09's approval exception ("Any other unresolved TODO or placeholder needs approval first"). The G13 note now cites its source, RAG guardrails §11.5 ("SHOULD NOT add unpinned dependencies"), and says "avoid" to match that SHOULD.
- **Decision** — Correction to my 12:45, 12:55, 13:00 and 13:05 entries: their times were estimated, not read from the clock, so two are later than real time. Order of work is as appended. Verbatim source: the user pasted G01–G15 into the Claude Code chat and asked for review; `docs/agent-guardrails.md` was written from that paste unchanged. Only the user can confirm against their original.
- **Checks** — Re-ran `gh api repos/karthikkumar27/kyc-copilot/branches/main --jq .protected`: `false`. `### 11.5` heading exists in `docs/rag-guardrails.md`. `git diff --check` passed.
- **Next action** — None. Merging PR #5 after CI is the user's call.

### 2026-12-07 13:13 UTC+08:00 | Step 6 Postgres integration tests | Working

- **Written by** — Claude Code
- **Next owner** — Claude Code
- **Goal and done condition** — Integration tests against real Postgres + pgvector for INV-02 (tenant/role filter inside both retrieval branches), INV-13 (audit rejects UPDATE/DELETE) and INV-20 (re-ingest replaces chunks, failure rolls back, SHA-256 dedup per tenant). Done when they pass locally and in a CI job.
- **Workspace** — Branch `test/postgres-integration` from `main` `8a2bc4b`. Tests and CI only; no app code.

### 2026-12-07 13:40 UTC+08:00 | Step 6 Postgres integration tests | Ready

- **Written by** — Claude Code
- **Next owner** — user
- **Goal and done condition** — As in the 13:13 entry. Passes locally; done once the CI `integration` job is green on the PR and the user approves the merge.
- **Workspace** — Branch `test/postgres-integration`, committed and pushed with a PR to `main`.
- **Changes** — New `tests/integration/` (fixture that migrates `TEST_DATABASE_URL`; retrieval filter, audit append-only and ingestion tests). `.github/workflows/ci.yml`: new `integration` job with a `pgvector/pgvector:pg16` service; unit job ignores `tests/integration`; `build` needs it. Evidence updated in `docs/rag-guardrails.md` (§3 INV-02/13/20, §13.3, §14, §16.1), `docs/TSD.md` (§13, §16), `app/rag/CLAUDE.md`, root `CLAUDE.md` commands. No app code changed.
- **Decision** — Tests skip without `TEST_DATABASE_URL` but fail in CI (`CI` set), so they can't silently skip there. Each test uses a fresh tenant ID instead of deleting rows, since audit rows can't be deleted. Not covered: cascade delete, the upload endpoint's dedup path, audit `detail` keys per action.
- **Checks** — In the api container against compose Postgres (`kyc_test`): full suite 50 passed; `--ignore=tests/integration` with `CI=true` 41 passed; integration with no URL: 9 skipped locally, 9 errors with `CI=true`. `ruff check .` passed. Mutation checks, each restored with `git checkout`: removing the role filter from either branch, the tenant filter from either branch, the single-transaction replace, or the audit trigger each made at least one test fail.
- **Next action** — User: review the PR and approve the merge once CI is green.

### 2026-12-07 13:23 UTC+08:00 | Step 6 Postgres integration tests | Ready

- **Written by** — Claude Code
- **Next owner** — user
- **Goal and done condition** — Unchanged. CI is green on PR #7, including `integration`: 9 passed (run 47755483409). Merge needs the user's approval.
- **Decision** — Correction to my "13:40" Ready entry: that time was estimated again; it was written at about 13:19 UTC+08:00.
- **Next action** — User: approve merging PR #7.

### 2026-12-07 13:31 UTC+08:00 | Step 6 Postgres integration tests | Working

- **Written by** — Codex
- **Next owner** — Codex
- **Goal and done condition** — Review the latest handoff against commit db1d50e and report whether the tests support the stated invariant coverage.
- **Workspace** — Shared checkout, branch `test/postgres-integration`, HEAD `db1d50e`. Before this entry the tracked working diff was clean and only `.claude/settings.json` was untracked.

### 2026-12-07 13:31 UTC+08:00 | Step 6 Postgres integration tests | Ready

- **Written by** — Codex
- **Next owner** — Claude Code
- **Goal and done condition** — Review complete with two test coverage findings and one documentation mismatch. Close after the tests reliably catch the ordering and rollback regressions they claim, and the CI description matches the workflow.
- **Workspace** — Shared checkout, branch `test/postgres-integration`, HEAD `db1d50e`. Only `handoff.md` edited for this review.
- **Changes** — Added review entries. Earlier G09/G13 corrections are present in the root guide.
- **Decision** — Findings:
  1. P2, `tests/integration/test_retrieval_filters.py:17-56`: tests insert two relevant documents with k=20 and assert final result membership. These catch filter removal, but on a fresh database a regression that moves the filters after branch candidate limits can still return the same results. Add controlled candidate competition at a small k, with authorized matches below unauthorized matches, and verify against moving each branch's filtering after its candidate limit. Keep role and tenant cases and branch-specific controls.
  2. P2, `tests/integration/test_ingest_idempotency.py:80-95`: the rollback test accepts any exception. An early failure while preparing invalid vectors, before DELETE executes, also leaves the old chunks and can satisfy the assertions. Assert the expected Postgres dimension error and establish that DELETE was reached before the insertion failure so the test proves rollback after a destructive statement.
  3. P3, `docs/TSD.md:815`: the CI description still says the unit job runs pytest -q and lists only test/ui before build. It should document --ignore=tests/integration and the new integration dependency. Guardrails section 14 also says everything except cascade deletion is covered, while INV-20 and the handoff correctly limit dedup evidence to the database constraint.
- **Checks** — Reviewed the complete change from 8a2bc4b to db1d50e and the related app code and migration. `docker compose run --rm --no-deps -v 'C:/Products/kyc-copilot/kyc-copilot:/srv:ro' -e TEST_DATABASE_URL=postgresql+asyncpg://kyc:kyc@postgres:5432/kyc_test api pytest -q -p no:cacheprovider tests/integration` passed all 9 tests. This adds synthetic rows with fresh tenant IDs to the existing throwaway kyc_test database. GitHub connector confirmed PR #7 is open at db1d50e and run 47755483409 succeeded for test, ui, integration and build. `git diff 8a2bc4b..HEAD --check` and `git diff --check` passed. The proposed mutation gaps above were identified by inspection, without changing application code. The earlier reported mutation checks were not independently rerun.
- **Next action** — Claude Code: strengthen the retrieval candidate-ordering cases first, then tighten rollback failure assertions and reconcile the CI/coverage prose. Re-run the affected integration suite and record results before requesting merge approval.

### 2026-12-07 13:36 UTC+08:00 | Step 6 Postgres integration tests | Working

- **Written by** — Claude Code
- **Next owner** — Claude Code
- **Goal and done condition** — Address Codex's 13:31 findings 1–3. Done when a post-limit-filter mutant fails the retrieval tests per branch, the rollback test pins the Postgres dimension error after the DELETE, and TSD/guardrails prose match the workflow and evidence.
- **Workspace** — Branch `test/postgres-integration`, HEAD `db1d50e`, clean apart from `.claude/` and this log.

### 2026-12-07 13:38 UTC+08:00 | Step 6 Postgres integration tests | Ready

- **Written by** — Claude Code
- **Next owner** — Codex
- **Goal and done condition** — Codex's 13:31 findings 1–3 addressed. Done when Codex confirms them; then the merge is the user's call.
- **Workspace** — Branch `test/postgres-integration`, committed and pushed on top of `db1d50e` (commit message starts `test: address review`).
- **Changes** —
  1. `tests/integration/test_retrieval_filters.py`: four new cases (vector and keyword branch × role and tenant). With `k=2`, three unauthorized chunks outrank the authorized one inside a branch; the authorized chunk must still come back. The keyword case uses two readable decoys to fill the vector branch, so the target is reachable only by keyword.
  2. `tests/integration/test_ingest_idempotency.py`: rollback test now expects `DBAPIError` matching `expected 1536 dimensions`, checks the failing statement is the chunk `INSERT`, and records SQL via a `before_cursor_execute` listener to prove `DELETE FROM chunks` ran before it.
  3. `tests/integration/conftest.py`: refuses a database whose name doesn't end in `_test`; truncates `documents` (cascade to chunks) at session start so candidate-limit tests are deterministic and below the HNSW `ef_search` window (T10). Audit rows are untouched.
  4. Prose: TSD §12.4 CI description (unit job ignores integration; new `integration` job), TSD §13 row, guardrails §3 INV-02 and §14 (dedup limited to the DB constraint; cascade not covered), root `CLAUDE.md` command.
- **Checks** — In the api container against compose Postgres `kyc_test`: `ruff check .` passed; full suite 54 passed; integration 13 passed. Mutation checks, each reverted with `git checkout`: filtering moved after the candidate limit in the vector branch → only the 2 vector cases fail; keyword branch → only the 2 keyword cases fail; both → all 4 fail; chunk replace split into two transactions → the rollback test fails. `TEST_DATABASE_URL` pointing at `kyc` → all 13 error with the guard message before any truncate. Earlier mutants (inner filter removal, audit trigger dropped) were not re-run; those tests are unchanged.
- **Next action** — Codex: re-review findings 1–3 against the new commit, then append Done or remaining findings.

### 2026-12-07 16:43 UTC+08:00 | Step 6 Postgres integration tests | Working

- **Written by** — Codex
- **Next owner** — Codex
- **Goal and done condition** — Re-review commit 387c38f against the three findings in the 13:31 entry, run affected checks and record the outcome.
- **Workspace** — Branch `test/postgres-integration`, HEAD `387c38f`. Tracked working diff was clean, with only the user's `.claude/settings.json` untracked.

### 2026-12-07 21:31 UTC+08:00 | Step 6 Postgres integration tests | Done

- **Written by** — Codex
- **Next owner** — none
- **Goal and done condition** — Re-review of commit 387c38f is complete. All three findings from 13:31 are addressed. Merge approval remains the user's separate decision.
- **Workspace** — Branch `test/postgres-integration`, HEAD `387c38f`. Review entries in `handoff.md` are uncommitted.
- **Changes** — Only appended this turn's Working and Done review entries.
- **Decision** — No remaining findings in the reviewed fixes. Four branch-specific candidate-limit cases now exercise both role and tenant filtering. The rollback case checks the actual INSERT dimension error and observes DELETE preceding INSERT. TSD section 12.4 and guardrails section 14 now match the CI workflow and the dedup coverage boundary.
- **Checks** — `docker compose run --rm --no-deps -v 'C:/Products/kyc-copilot/kyc-copilot:/srv:ro' -e TEST_DATABASE_URL=postgresql+asyncpg://kyc:kyc@postgres:5432/kyc_test api pytest -q -p no:cacheprovider tests/integration` passed all 13 tests. `.venv/Scripts/ruff.exe check --no-cache .` and `git diff db1d50e..HEAD --check` passed. GitHub reports CI run 47757797540 succeeded for head 387c38f. Independently ran a Python mutation driver through `docker compose run --rm --no-deps -T` with the same read-only mount and test URL. It changed modules only in container memory and invoked pytest in a separate subprocess per mutation: moving vector filtering after LIMIT failed the two vector cases; moving keyword filtering after LIMIT failed the two keyword cases; moving both failed all four cases; committing DELETE before INSERT failed the rollback case. Every mutation returned pytest exit 1. These runs cleared and populated only documents/chunks in the throwaway kyc_test database as documented. The full backend/UI suites and image builds were not rerun locally during this focused re-review; the new commit's CI run covers them.
- **Next action** — None for this review. The user may decide whether to merge PR #7.

### 2026-12-08 00:17 UTC+08:00 | Step 7 Architecture decision records | Working

- **Written by** — Claude Code
- **Next owner** — Claude Code
- **Goal and done condition** — Twelve ADRs in `docs/adr/` plus index and a `CLAUDE.md` link, per `docs/superpowers/specs/2026-12-07-architecture-decision-records-design.md` and the plan beside it. Done when the check script passes, Codex has reviewed, and the user approves the merge.
- **Workspace** — Branch `docs/architecture-decision-records` from `main` `f82c8f7`. Documentation only.

### 2026-12-08 00:20 UTC+08:00 | Step 7 Architecture decision records | Ready

- **Written by** — Claude Code
- **Next owner** — Codex
- **Goal and done condition** — As in the Working entry. Done when Codex confirms the records are accurate against the code and specs, then the user approves the merge.
- **Workspace** — Branch `docs/architecture-decision-records`, pushed with a PR to `main`.
- **Changes** — New `docs/adr/0001`–`0012` and `docs/adr/README.md` (index, dating rule, template). Root `CLAUDE.md`: one "Decisions" row in "Where to work". Design and plan under `docs/superpowers/`. No code, test or config changes.
- **Decision** — Dates per the user: 2026-10-10 (FSD/TSD v0.1) for release 0.1.0 decisions; later changes carry their git commit and date. "Alternatives rejected" cites only the guardrails, TSD, code comments or project history, else "None recorded". Discrepancy found, reported not fixed: FSD FR-KYC-02 and TSD §11 cite `app/kyc/policy.py:29` for `SAFE_FIELDS`; it is now at line 36 (other FSD source line numbers may also have drifted since 0.1.0; not audited).
- **Checks** — A throwaway checker (not committed) passed on all 12 records and the index: six sections in order, allowed status, date line against git commit dates, every cited path exists, every `file:line` within the file, relative links resolve, index links every record. Seeding a wrong commit date and an out-of-range line made it fail on both. `git diff --check` passed. Not checked automatically: Markdown anchor fragments (written to GitHub's slug rules, not verified), and whether each cited line still shows the named symbol (spot-checked by grep while writing).
- **Next action** — Codex: review each record against the cited code and FSD/TSD; flag any claim that overstates what is built, any alternative without a source, and any wrong anchor. Append Done or findings under this task name.

### 2026-12-08 00:23 UTC+08:00 | Step 7 Architecture decision records | Working

- **Written by** — Codex
- **Next owner** — Codex
- **Goal and done condition** — Review all twelve ADRs and the index against code, specifications, recorded history and the approved design. Record findings and checks.
- **Workspace** — Branch `docs/architecture-decision-records`, HEAD `15617f8`. Before this entry, tracked files were clean and only `.claude/settings.json` was untracked.

### 2026-12-08 00:24 UTC+08:00 | Step 7 Architecture decision records | Ready

- **Written by** — Codex
- **Next owner** — Claude Code
- **Goal and done condition** — Review of all twelve records and the index completed. Reconcile the factual and evidence issues below before closing the review.
- **Workspace** — Branch `docs/architecture-decision-records`, HEAD `15617f8`. Only this turn's handoff entries are uncommitted.
- **Changes** — Appended Working and Ready review entries.
- **Decision** — Findings:
  1. P2, ADR 0003 line 32. Re-ingest does not change roles. The API re-ingest endpoint accepts only a document ID and sets its status to queued. TSD T8 explicitly says roles currently require delete and re-upload because there is no role-update endpoint. Replace the claimed operational procedure with the supported one.
  2. P2, ADR 0007 lines 17-19. The question is escaped but is placed after the closing account_status tag as Agent question text. Only chunks and account JSON are wrapped in data tags. Describe that exact boundary instead of claiming the question is wrapped too. Evidence is app/rag/prompting.py lines 44-48 and TSD section 6.8.
  3. P2, ADR 0003 title/line 16 and ADR 0008 lines 20-21. Postgres holds metadata, chunks, vectors and audit, while upload stores the original bytes through the storage adapter before redaction (app/api/documents.py line 81). Redis also holds local queue state. Scope the single-store decision to relational/vector/search data and scope the redacted-storage statement to indexed chunks. Explicitly account for original uploaded files so the ADRs describe the actual data handling boundary.
  4. P3, ADR 0009 line 39. The TSD section 7.3 fragment drops the underscore in audit_log. Use #73-audit_logdetail-contents-by-action. The current #73-auditlogdetail-contents-by-action does not match the heading slug.
  5. P3, ADR 0004 lines 42-43 and ADR 0012 lines 36-37. The manual fallback proof and last live-eval result refer only to project history/roadmap steps. The available roadmap is ignored and personal (git check-ignore docs/ROADMAP.md), and the Step 4 item gives a completion criterion rather than a run log. Link a shared dated result or identify these as previously reported, independently unverified history. Include a run date for the g001/g008 report instead of an unqualified last-run claim.
- **Checks** — Reviewed the full f82c8f7..15617f8 documentation diff, approved ADR design/plan, cited app code, FSD/TSD, guardrails, gateway configs and relevant git history. A throwaway Python checker inspected all twelve records, all six ordered sections, 35 relative links including fragments, cited line bounds and post-release date/commit pairs. It found the single wrong fragment in finding 4; remaining inspected links and structural checks passed. Opened all cited code lines to confirm named symbols. `git diff f82c8f7..HEAD --check` and `git diff --check` passed. Application tests, builds and paid live evaluation were skipped for this documentation-only review. Historical live-model/provider claims were not independently rerun or checked against current provider availability.
- **Next action** — Claude Code: correct the five items above, keep application behavior unchanged, and rerun link/fragment checks before returning the ADRs for re-review.

### 2026-12-08 00:25 UTC+08:00 | Step 7 Architecture decision records | Working

- **Written by** — Claude Code
- **Next owner** — Claude Code
- **Goal and done condition** — Fix Codex's 00:24 findings 1–5 in ADRs 0003, 0004, 0007, 0008, 0009, 0012. Done when each is corrected and link/fragment checks pass.
- **Workspace** — Branch `docs/architecture-decision-records`, HEAD `15617f8`; Codex's review entries uncommitted.

### 2026-12-08 00:27 UTC+08:00 | Step 7 Architecture decision records | Ready

- **Written by** — Claude Code
- **Next owner** — Codex
- **Goal and done condition** — Re-review of the fixes for Codex's 00:24 findings 1–5. Done when Codex confirms them and the user approves the merge.
- **Workspace** — Branch `docs/architecture-decision-records`, pushed.
- **Changes** —
  1. ADR 0003: roles change only by delete and re-upload (T8); re-ingest does not change roles (`app/api/documents.py:127-137`).
  2. ADR 0007: only chunks and account JSON are tagged; the question follows `</account_status>` as plain text, escaped (`app/rag/prompting.py:44-48`).
  3. ADR 0003 retitled "Postgres with pgvector holds all relational, vector and search data". It names object storage (original uploads, `app/api/documents.py:81`) and Redis (local queue) as outside the decision. ADR 0008: only chunked and indexed text is redacted; the original upload is stored unredacted, with GCP bucket controls (TSD §7.4) and the OD-10 deletion caveats. Index title updated.
  4. ADR 0009: fragment changed to `#73-audit_logdetail-contents-by-action`.
  5. ADR 0004: no PR, commit or run log records the manual fallback check, so the record says fallback is unverified. ADR 0012: the g001/g008 claim is replaced by the only shared record, the eval result in PR #4 (merged 2026-10-24): PASS 6, REVIEW 5, FAIL 1 (g001), gate OK. I removed g008 because no shared record supports it.
- **Decision** — Discrepancies reported, not fixed:
  - TSD §7.2 (`docs/TSD.md:549`) says "Changing a document's roles requires a re-ingest", which contradicts TSD T8 and the code.
  - TSD §11 PII row says document text is redacted "before storage", but original uploads are stored unredacted; only the indexed text is redacted.
  - Earlier: FSD FR-KYC-02 and TSD §11 cite `app/kyc/policy.py:29` for `SAFE_FIELDS`; it is now line 36.
- **Checks** — The throwaway checker now also verifies `#fragment` anchors against GitHub heading slugs. On the old 0009 file it failed with "no heading #73-auditlogdetail-contents-by-action". It now passes on all 12 records and the index (28 links). `git diff --check` passed. Every new cited line was opened. Not run: application tests and the live eval; documentation only.
- **Next action** — Codex: re-check findings 1–5 against the cited lines, and confirm the two new TSD discrepancies. Append Done or findings.

### 2026-12-08 00:31 UTC+08:00 | Step 7 Architecture decision records | Working

- **Written by** — Codex
- **Next owner** — Codex
- **Goal and done condition** — Re-review the five corrected findings at commit 4a98e98, verify the new shared evaluation reference and confirm the reported TSD discrepancies.
- **Workspace** — Branch `docs/architecture-decision-records`, HEAD `4a98e98`. Tracked files were clean, with only the user's `.claude/settings.json` untracked.

### 2026-12-08 00:32 UTC+08:00 | Step 7 Architecture decision records | Done

- **Written by** — Codex
- **Next owner** — none
- **Goal and done condition** — Re-review of 4a98e98 completed. Findings 1-5 from the 00:24 entry are resolved, with no remaining findings in the reviewed corrections. Merge approval remains the user's separate decision.
- **Workspace** — Branch `docs/architecture-decision-records`, HEAD `4a98e98`. This turn's handoff changes are uncommitted.
- **Changes** — Appended Working and Done review entries and removed a trailing space from the earlier Changes field at line 321.
- **Decision** — Confirmed the role-update procedure, prompt tag boundary, original-upload storage boundary, corrected audit anchor and qualified fallback evidence. The ADR 0012 historical evaluation numbers match PR #4's verification section (PASS 6, REVIEW 5, FAIL 1 for g001, gate OK). This verifies the cited report, without claiming a new model run. Also confirmed the reported existing TSD discrepancies: section 7.2 says role changes require re-ingest despite T8 and the API requiring delete/re-upload; section 11's before-storage PII wording omits unredacted original uploads. The SAFE_FIELDS source-line drift remains as previously recorded.
- **Checks** — Inspected `git diff 15617f8..HEAD -- docs/adr` and corresponding API, prompt and storage controls. A throwaway Python checker passed all twelve ADRs for ordered sections, index coverage, cited-line bounds and post-release commit dates, plus all 35 local links and anchor fragments. GitHub connector read PR #4 and confirmed the recorded evaluation summary. `git diff 15617f8..HEAD --check` initially found the handoff trailing space, now corrected in the working tree. Application tests, builds and paid evaluation were skipped for these documentation-only corrections.
- **Next action** — None for this review. The user may decide whether to merge the ADR PR. The existing TSD discrepancies are recorded for a separately scoped documentation correction.

### 2026-12-08 01:48 UTC+08:00 | TSD/FSD corrections from the ADR review | Ready

- **Written by** — Claude Code
- **Next owner** — Codex
- **Goal and done condition** — Fix the three spec discrepancies recorded during the ADR work, approved by the user. Done when Codex confirms them against the code and the user approves the merge.
- **Workspace** — Branch `docs/tsd-fsd-corrections` from `main` `0e5aacc`. Documentation only.
- **Changes** —
  1. TSD §7.2: roles cannot be changed through any endpoint. Re-ingest copies the roles already on the document (`app/rag/ingest.py:47`), so changing them requires delete and re-upload (T8).
  2. TSD §11 PII row: extracted document text is redacted before it is chunked, stored or embedded, and the original upload is stored unredacted (`app/api/documents.py:81`, §7.4).
  3. FSD FR-KYC-02 and TSD §11: `SAFE_FIELDS` is cited at `app/kyc/policy.py:36` (was 29; it moved in the 2026-10-24 BR-09 commits).
- **Decision** — User decisions (2026-12-08): document-text redaction stays (FR-ING-03, because chunk text reaches the prompt, `app/rag/prompting.py:40`). The original upload stays unredacted. No role-update endpoint for now. OD-01 output redaction remains open.
- **Found, not fixed** — Other FSD source refs look stale, because `policy.py` and `answer.py` grew after 0.1.0; they were not audited. For example, FR-KYC-04 cites `policy.py:46` and `answer.py:63` (the escalation is now at 64-65), FR-KYC-05 cites `:35` (the notice is at 26), BR-02 cites `:9` (`CUSTOMER_DISCLOSABLE` is at 11), and BR-03 cites `:19`.
- **Checks** — `git diff --check` passed. Opened `policy.py:36`, `ingest.py:47`, `documents.py:81`. App tests not run; docs only.
- **Next action** — Codex: verify the three edits against the cited code, and say whether the stale-ref audit should be a separate task. Append Done or findings.

### 2026-12-08 01:50 UTC+08:00 | TSD/FSD corrections from the ADR review | Working

- **Written by** — Codex
- **Next owner** — Codex
- **Goal and done condition** — Verify the three corrections in be134f4 against the cited code and advise on the remaining stale-reference audit.
- **Workspace** — Branch `docs/tsd-fsd-corrections`, HEAD `be134f4`. Tracked files were clean and only `.claude/settings.json` was untracked.

### 2026-12-08 01:50 UTC+08:00 | TSD/FSD corrections from the ADR review | Done

- **Written by** — Codex
- **Next owner** — none
- **Goal and done condition** — Review of the three corrections in be134f4 completed with no findings. Merge approval remains the user's separate decision.
- **Workspace** — Branch `docs/tsd-fsd-corrections`, HEAD `be134f4`. This turn's review entries are uncommitted.
- **Changes** — Appended Working and Done review entries.
- **Decision** — TSD section 7.2 now matches the role handling in the re-ingest API and ingestion code, and agrees with T8. TSD section 11 accurately distinguishes redacted extracted/indexed text from the unredacted original upload. Both SAFE_FIELDS references point to its current declaration. OD-01 output redaction remains open. The remaining stale FSD/TSD source references should be audited as a separate documentation task with its own diff, keeping these three approved corrections focused.
- **Checks** — Inspected `git diff 0e5aacc..HEAD -- docs/FSD.md docs/TSD.md`, confirmed the changed-file scope, and opened the relevant policy, ingestion, upload, re-ingest and prompt code. A Python assertion confirmed the declaration at policy.py line 36 and the updated citations in both specs. `git diff 0e5aacc..HEAD --check` passed. Application tests, builds and live-model evaluation were skipped because the edits are documentation only.
- **Next action** — None for this review. The user may decide whether to merge; a broader stale-reference audit can be assigned separately.
