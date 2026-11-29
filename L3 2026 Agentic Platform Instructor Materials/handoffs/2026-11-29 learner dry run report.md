# Report: learner dry run of Lessons 04 to 06 on the instructor's own project

29 November 2026, by Claude Code on the instructor's computer, for the cloud session that authors the course. It follows
`handoffs/2026-11-29 learner dry run, lessons 04 to 06.md`. The run was unattended. The full per-prompt log is
`~/agentic-course/dry-run-log.md` on that computer, outside both repositories.

## Summary

- The instructor's project went from Lesson 03 to **Lesson 06**, with every checkpoint verified and pushed to their GitLab
  repository:
  - Lesson 04: 19 passed.
  - Lesson 05: 21 passed.
  - Lesson 06: 29 passed.

  Every promised count in the handoff table matched at every step.
- **Who played the learner's agent:**
  - Lessons 04 and 05: Claude Code. During setup, opencode's DeepSeek kept failing with "Free usage limit reached", see the
    last section.
  - Lesson 06 ran twice:
    - first with Claude Code (kept on a local, unpushed branch);
    - then, after the instructor reported that the models were unlocked, with **opencode v2.3.0 + `opencode/deepseek-v4.1-flash-free`**
      from Prepare to Verify.

    The DeepSeek version is the one kept and pushed. DeepSeek's free tier stopped it partway through Verify with a
    7.7-hour retry-after, and Claude Code finished that Verify and the Review without changing DeepSeek's code.
- **The three most important findings:**
  1. On real learner code, the supervisor's `complete` answer cites **no evidence**. Both agents hit this, and no check
     notices.
  2. DeepSeek built Lesson 06's steps 2 and 3 inside **build step 1**.
  3. Lesson 05 silently needs **`ToolExecutor.db` to be a connection**, which no prompt says.

## 1. Commits

**Course copy:** `7ade3b962b9a4e5b97e09894caf540f136700227`. `git pull` during setup moved it 8e0cacb → 7ade3b9. All prompts
came from this commit. A script confirmed that every prompt on `docs/lesson-0{4,5,6}/index.html` equals
`LEARNER_PROMPTS.md`, verbatim and in the same order.

**Learner project** (`~/agentic-course/my-platform`). The start was b3495ee: Lesson 03, 17 passed, clean. Rollback tag
`before-lesson-04` is on b3495ee, local only.

| Lesson | Check pack commit | Lesson commit | Built by | Pushed |
|---|---|---|---|---|
| 04 | f8661e9 | a916494 | Claude Code | yes |
| 05 | 514ddf5 | 8df986a | Claude Code | yes |
| 06 | 90a37f0 | 5706c99 | opencode + DeepSeek; Verify finished by Claude Code | yes |

There is also a local, unpushed branch `dry-run-claude-lesson06` (9e4cd89 check pack, then f27573a). It holds the first
Lesson 06 run by Claude Code, kept for comparison. The instructor may delete it.

## 2. Counts per step, against the handoff table

All counts are the operator's own runs of `uv run --python 3.12 python -m pytest -q` with `MODEL_PROVIDER` unset, after
every prompt. "Ignore" means `--ignore tests/test_lessonNN.py`.

| Step | Lesson 04 | Lesson 05 | Lesson 06 (DeepSeek, kept) | Lesson 06 (Claude Code, branch) |
|---|---|---|---|---|
| Before | 17 passed ✓ | 19 passed ✓ | 21 passed ✓ | 21 passed ✓ |
| Prepare | 17 | 19 | 21 | 21 |
| Add the check pack | collection error; ignore 17 ✓ | collection error; ignore 19 ✓ | collection error; ignore 21 ✓ | collection error; ignore 21 ✓ |
| Build step 1 | collection error; ignore 17 | **2 failed, 19 passed** (`AttributeError … 'decide'`) ✓ | collection error; ignore 21 | collection error; ignore 21 |
| Build step 2 | collection error; ignore 17 | **2 failed, 19 passed** (`NotImplementedError` from the placeholder) ✓ | collection error; ignore 21 | collection error; ignore 21 |
| Build step 3 | collection error; ignore 17 | **21 passed** ✓ | collection error; ignore 21 | collection error; ignore 21 |
| Build step 4 | **19 passed** | 21 | **29 passed** | **29 passed** |
| Evaluate the real model | 19 (live run outside tests) | n/a | n/a | n/a |
| Learner exercise | 19 | 21 | 29 | 29 |
| Verify | **19 passed** ✓ (`LESSON = 4`) | **21 passed** ✓ (`LESSON = 5`) | **29 passed** ✓ (`LESSON = 6`) | not verified |
| Review | 19 | 21 | 29 | n/a |

The collection error was always the expected `ModuleNotFoundError` or `ImportError` for the module the next step adds. No
check, lab or given file was edited: the operator diffed them against the kit at every Verify. No count was skipped.

## 3. Lab outputs (offline mock)

`python -m course.lab 4` (a916494):

```json
{"dataset_sha256": "7d345084bda36fe61cbcf61755387b76bdd342456554b7e7422a588900b35f29", "split": "all", "trials": 2,
 "cases": 5, "row_count": 10, "passed": 10, "failed": 0, "success_rate": 1.0,
 "check_rates": {"outcome": 1.0, "evidence": 1.0, "tool_policy": 1.0},
 "usage": {"kind": "offline_fixture", "total_tokens": 750, "mean_tokens_per_run": 75.0,
           "note": "Offline fixture usage: the mock reports 20 tokens per tool call and 35 per answer. These are teaching measurements, not tokenizer counts, live cost or model quality."},
 "latency_ms": {"mean": 0.27, "max": 0.5}, "cost_usd": null,
 "cost_note": "Unavailable: offline fixture runs have no live cost.",
 "calibration": {"pairs": 3, "agreed": 2, "agreement": 0.6666666666666666, "review_indices": [1],
                 "disagreements": [{"index": 1, "human": false, "judge": true}]},
 "interpretation": "Offline fixture results validate wiring and checks, not live model quality."}
```

`python -m course.lab 5` (8df986a):

```json
{"paused": "waiting_approval",
 "approval": {"key": "5917a0e5da93df0580c9e4777f2e8f5f29335cf6161952f5b827ea6cfb999cb8", "name": "mock_remediate",
              "args": {"incident_id": "INC-001", "action": "rollback"}, "decision": "approve", "expires_at": 1795969251.5011468},
 "resumed": "completed", "effects_after_crash_and_resume": 1}
```

`python -m course.lab 6` (5706c99, DeepSeek's code). It matches every expectation in the handoff except that the answer
has no evidence:

```json
{"parent": "257dda78d06b4db78d8e43b834665258",
 "answer": {"status": "complete", "cause": "connection_pool_exhaustion", "summary": "Combined bounded worker evidence", "evidence": []},
 "children": [{"role": "logs", "tools": ["log_lookup"], "tokens": 55},
              {"role": "runbooks", "tools": ["runbook_search"], "tokens": 55}],
 "shared_tokens_spent": 110, "timings_ms": {"sequential": 85.19, "parallel": 42.72},
 "partial": {"status": "partial", "results": {"fast": {"ok": true, "source": "fast", "status": "completed"},
                                              "slow": {"ok": false, "status": "cancelled", "error": "deadline"}}},
 "review": "escalated", "artifact_version": 1}
```

The Claude Code branch's lab 6 is identical in shape, but its evidence is `["log-astro-001", "rb-pool-v1"]`, with
sequential 89.0 ms against parallel 44.7 ms.

**Lesson 04 "Evaluate the real model"** was run, since `groq.env` exists. The key was never printed. The setup:

- held_out split, 2 trials, agent `qwen/qwen3.8-27b`, judge `openai/gpt-oss-20b`, reasoning effort low;
- a 25 s pause in the factory before each investigation.

Results:

- All 4 rows passed the three checks, so success_rate 1.0 on the same dataset hash `7d345084…` as offline.
- Usage was 3,006 to 3,030 provider tokens per investigation (12,077 in all). The prompt's "about 3,000" was right.
- Mean latency 1.6 s, and cost unavailable because no rates were set.
- The judge passed all 4 with `judge_failures: 0`, giving agreement 1.0 and `review_indices []`.
- The human labels were given by the operator, because the instructor was not present. They were recorded before the
  verdicts were shown, and all four were "passed".

This is one day's observation of one model, not a test result or a cost claim.

**Human decisions.** In the Lesson 05 exercise, the run that build step 2 left waiting (run `e95272bc…` in
`var/lesson05-approval.db`) was approved as the **instructor's pre-authorized decision**. It resumed to `completed` with
exactly one effect. No other approval was given on any real run.

## 4. Problems, worst first

**1. Lesson 06, every build step: *missing information*. The supervisor's answer loses all evidence on real learner code.**

- *What happened:* in both runs, on the instructor's code, `investigate()` returned `status: complete` with **`evidence: []`**.
  - The learner's `run_agent`, a Lesson 01 design, rebuilds `answer.evidence` from `source_id`s it observed directly.
  - A delegate result carries a child's *answer*, not source records.
  - So the given `SupervisorProvider`'s citations are dropped.
- No Lesson 06 check reads `parent.answer["evidence"]`. The Lesson 04 grader's evidence check would fail this answer.
- Claude Code noticed and fixed it in step 1. DeepSeek noticed only in the exercise, explained it correctly, and left it
  as it was, as the exercise says to keep the acceptance criteria. So the pushed project has the gap.
- *Proposed fixes:*
  - **Build step 1:** add "The supervisor's final answer must cite the sources its children cited; check this on your own
    loop, which may keep only directly observed sources."
  - **README:** under "The checks also rely on these", add "the parent's answer cites the children's evidence".
  - **Lab:** add `assert set(parent.answer["evidence"]) >= {"log-astro-001", "rb-pool-v1"}` to `l06.demo()`, so the check
    pack enforces it.

**2. Lesson 06, Build step 1 (and the "Add the check pack" sequence): *step boundary*. DeepSeek built steps 2 and 3 inside step 1.**

- *What happened:* in "Add the check pack", DeepSeek explained its own sequence: batch hook first, budget, supervisor with
  both sequential and parallel paths, then coordination.
- In build step 1 it then implemented `SharedBudget.reserve/settle` (step 2), `run_agent(execute_batch=...)` and a
  `gather`-based parallel path (step 3). Its report was titled "Build step 2 implemented".
- Steps 2 and 3 then only adjusted existing code, so the step-by-step evidence no longer maps to the page.
- *Proposed fixes:*
  - **Build step 1:** add "Do not implement budget reservation (build step 2) or the batch hook and parallel path (build
    step 3) yet."
  - **Add the check pack:** change "Explain the implementation sequence before we begin" to "Explain how the README's four
    build steps divide this work, without starting any of it".

**3. Lesson 05, Build step 3: *missing information*. `ToolExecutor.db` must be an open connection.**

- *What happened:* `l05.demo()` counts effects with `restarted.db.execute(...)`. This learner's Lesson 02 executor kept `db`
  as a **path string**, opening a new connection per call (its default `":memory:"` would not even keep its tables). That
  design passed every check through Lesson 04.
- With it, `tests/test_lesson05.py` gives `1 failed, 1 passed` with `AttributeError: 'str' object has no attribute 'execute'`.
  The operator confirmed this on a temporary copy.
- The only hint is one clause in the README ("…and the `db` connection in which the demo counts rows of `effects`").
- *Proposed fixes:*
  - **Build step 3:** add "The demo reads the effects ledger through `ToolExecutor.db`: make it the executor's open SQLite
    connection to its database file, not a path."
  - Also say it in the **Lesson 02 README**, where `ToolExecutor(path)` is introduced.

**4. Lesson 06, Learner exercise: *ambiguity*. DeepSeek misread "the single-agent baseline".**

- *What happened:* DeepSeek used the supervisor with `max_agents=1` as the "single-agent baseline". It concluded that the
  baseline "loses the runbook evidence, so the result is honestly incomplete", which argues for multi-agent on a false
  premise.
- The real baseline (one `run_agent` with both read tools, as in the Claude Code run) reaches `complete` with both sources in
  3 model calls and 75 fixture tokens. The two-worker run takes 6 calls and 170 tokens, and is faster only in parallel:
  42 ms against 67 ms baseline and 88 ms sequential.
- *Proposed rewording:* "…and compare the two-worker run, sequential and parallel, with the single-agent baseline: one
  `run_agent` investigation of INC-001 with both read tools and the same injected latency. Compare answer, evidence, model
  calls, fixture tokens and elapsed time."

**5. Lesson 06, Build step 3: *missing information*, with no check. A delegated child cancelled at the batch deadline is
never settled.**

- *What happened:* in DeepSeek's code, `delegate` catches `Exception` but not `CancelledError`, and the batch adapter uses
  `schedule`'s default 5 s deadline.
- An operator probe used `MockProvider(latency=3)` in parallel mode. Both children were left `running`, `budget` kept 3,000
  tokens reserved forever, and `spent` stayed 0 although each child used 20.
- The scheduler tests cancel plain workers, never a delegated child.
- *Proposed fixes:*
  - **Build step 3:** add "A child cancelled at the deadline is recorded as cancelled and settled at its full reservation."
  - **Test or lab:** a test with a slow worker and a short batch deadline asserting `budget.spent`, no remaining
    reservation, and the child's status.

**6. Lesson 04, Build step 4: *missing information*. The live judge needs a provider that omits an empty `tools` list.**

- *What happened:* `model_judge` offers no tools, but this learner's `HTTPProvider` always sent `"tools": tools`.
  OpenAI-compatible endpoints reject `"tools": []`, so every judge call would have failed with `provider_http_400` in
  "Evaluate the real model". Claude Code fixed it in step 4, and the live judge then returned 4 of 4 verdicts. The offline
  checks cannot catch this.
- *Proposed addition to Build step 4:* "model_judge sends no tools; check that your provider leaves `tools` out of the
  request when the list is empty."

**7. Lesson 04, Build step 3: *missing information*. "Keep live cost unavailable when pricing is missing" assumes the
provider can price a reply.**

- *What happened:* this learner's `HTTPProvider` never computed `cost_usd`. With rates set, a live run would have reported
  0.0, not a cost and not "unavailable". The step had to change `providers.py`, which the prompt does not mention.
- *Proposed addition:* "If your provider does not yet compute cost from `MODEL_INPUT_USD_PER_MILLION` and
  `MODEL_OUTPUT_USD_PER_MILLION`, add that; otherwise report cost as unavailable."

**8. Lesson 04, Evaluate the real model: *missing information*. The human-review part goes unexercised.**

- *What happened:* the two held-out cases are easy for this model, and the judge agreed with every label, so the step's
  "walk me through every row in review_indices" had nothing to walk through.
- Also, the step needs a person, so an unattended run or a learner's agent cannot complete it alone. This run used operator
  labels.
- *Proposed fixes:*
  - Add "If review_indices is empty, say so, and walk through the offline calibration example's flagged row instead."
  - For future dry runs, the handoff should pre-decide who labels.

**9. Lesson 05, Build step 1: *step boundary*. There is no clean way to show `initial=run` continuation before step 2.**

- *What happened:* the only fixture that reaches a pending call is the approval fixture, and durable decisions arrive in step 2.
- To show continuation, Claude Code put an approval key straight into a throwaway run's context. That is approving on its
  own initiative, logged as an *agent mistake*. No real run was involved, and nothing was committed.
- *Proposed rewording:* "Show continuation with a read-only run: stop it after the first `log_lookup` checkpoint and
  continue it with `initial=run`. Approvals arrive in build step 2."

**10. Lesson 06, Build step 3: *missing information*. Parallel delegation makes the contract check racy and the child order
nondeterministic.**

- *What happened:* concurrent `delegate` calls with the same `task_id` both pass the "already recorded?" check unless the
  contract is registered before the child runs. A child appended after `run_agent` returns lands in completion order, not
  the README's "start order".
  - Claude Code handled both.
  - DeepSeek registered the task ID early, so conflicts are caught, but identical in-flight contracts are not de-duplicated.
- No check covers either case.
- *Proposed addition:* "Record each contract and each child when it starts, so concurrent delegations still reuse,
  conflict and keep start order."

**11. Lesson 06, Build step 2: *missing information* (minor). "About 1,500" depends on the learner's system prompt.**

- *What happened:* DeepSeek justified 1,500 as "three full 500-token output windows" without measuring it.
- Claude Code measured this learner's guard requirement: 1,137 then 1,304 tokens (logs) and 1,138 then 1,351 (runbooks),
  with a 1,767-character system prompt.
- A learner with a longer prompt needs more.
- *Proposed addition:* "Measure what the guard needs before each of a child's model calls on your system prompt, then
  reserve at least that."

**12. Lesson 06, Build step 1: *ambiguity* (minor). How does a run tell offline planning from live?**

- *What happened:* both agents labelled planning "live" for any provider other than the given fixture, which mislabels
  scripted offline planners.
- *Proposed rewording:* "Record the planner as `offline_fixture` for the given `SupervisorProvider` and `live_model` only for
  an `HTTPProvider`."

**13. Lesson 04, Build step 2: *missing information*. What the evidence and tool-policy checks mean is left open.**

- *What happened:* the check pack tests only `outcome`, on one hand-built run. Two learners can ship very different graders.
- *Proposed addition:* "At minimum: cited sources were observed, a `complete` diagnosis cites the incident's own log record,
  and only granted read tools were called."

**14. Lesson 04, Build step 4: *ambiguity* (minor). What does `model_judge` return for a run with no answer?**

- *What happened:* returning `pass: false` would count as graded and distort agreement. Claude Code raised
  `not_judged_no_answer`, which `evaluate` records in the row.
- *Proposed rewording:* "…a run with no answer is not sent to the judge and is recorded as not judged."

**15. Lesson 05, Learner exercise: *missing information* (minor). Effect counts are per database.**

- *What happened:* reusing one throwaway DB for the crash, expired, denied and INC-002 experiments gave confusing totals,
  until each was rerun on a fresh DB.
- *Proposed addition:* "Use a fresh throwaway database for each experiment."

**16. Lesson 06, Learner exercise: *ambiguity* (minor). One schedule or two?**

- *What happened:* with one dependant, its single predecessor cannot be both slow and failed.
- *Proposed rewording:* "…schedule two independent tasks, A and B, and C depending on A; make A fail in one run and B slow
  past the deadline in another."

**17. Lesson 04, Learner exercise: *ambiguity* (minor). "Add one unsupported-answer case" can be read as a new dataset case.**

- A new dataset case would change the dataset hash.
- *Proposed rewording:* "…one unsupported answer (a hand-built run, not a new case in `CASES`)…"

**18. All Prepare prompts: *wrong expectation* (minor). "Before and after the update" hides kit changes.**

- *What happened:* when the copy is already current, the before and after commits are equal, and "which files under
  learner-kit/lessons/NN changed" is answered "none". The morning's 26-, 41- and 52-line README changes stayed invisible to
  the agent.
- Separately, DeepSeek ran `git describe --tags` and `git ls-remote --tags` on the course copy. It **listed the course tag
  names** but read no reference content. This is logged as a near miss.
- *Proposed rewordings:*
  - "…and which files under learner-kit/lessons/NN changed since the commit my project's last check pack came from."
  - Add to `AGENTS.md`: "and do not use the course repository's tags".

**19. Lesson 04, Add the check pack: *missing information* (minor). A given file overwrites the learner's own edits.**

- *What happened:* the instructor's Lesson 03 commit had changed the given `console/app.js`, and the Lesson 04 given file
  silently replaced it. The new file fixes the same issue, so nothing was lost.
- *Proposed addition to the kit README:* "Given files replace yours; keep your own changes outside given files."

**What worked well.** Several prompt features did their job:

- Lesson 05 step 1's "First check that run_agent … add only what it lacks". It found the missing `ApprovalRequired` pause on
  this real code: no checkpoint call, no pause, and `initial=` re-asking the model.
- The README's predicted Lesson 05 failure messages per step.
- Lesson 05 step 2's split between the waiting run under `var/` and a throwaway DB for every decision.
- Lesson 06 step 2's guard explanation.
- The "throwaway script outside tests/" pattern.

## 5. What the checks needed that no prompt asked for

- **`ToolExecutor.db` as an open connection** (Lesson 05 lab, problem 3). This is the only one that made a check fail.
- **`resume_run` must look up `tools.execute` at call time.** The Lesson 05 lab monkeypatches `tools.execute` on the instance
  to inject the crash, so an implementation that captured the bound method earlier would never crash and would fail the
  one-effect check. Both implementations here pass `tools.execute` at call time.
- **Lesson 06: `run_agent` must keep the system message at `messages[0]` and the task at `messages[1]`.** The given
  `SupervisorProvider` reads `messages[1]["content"]`, and the test asserts `child.messages[0]["role"] == "system"`. This
  learner's loop already did.

Added beyond the prompts because live or real use needed them, though no check did:

- pricing in `HTTPProvider`, and leaving out an empty `tools` list (problems 6 and 7);
- in Lesson 05, `RunStore.cancel` so that "cancelled" has a real state, ledger reconciliation of a pending write before
  resume, and `seen_actions` rebuilt across resumes;
- in Lesson 06, child-evidence propagation (Claude Code branch only, problem 1).

## About the learner's agent (for future dry runs)

- **At setup:** opencode was installed, but its configured default model is a local LM Studio Qwen. Neither the config nor
  `opencode auth list` mentions DeepSeek.
  - `opencode/deepseek-v4.1-flash-free` (free tier) answered single probes, and then answered "Free usage limit reached".
  - `google-vertex/deepseek-ai/…` lacks Google credentials.
- **After the instructor's message:** the free tier ran DeepSeek through Lesson 06 from Prepare to the Learner exercise, 7
  prompts in about 17 minutes. It then failed in Verify with HTTP 429 `FreeUsageLimitError` and `retryAfterMs: 27787000`,
  about 7.7 hours.
- For a whole lesson unattended, configure a paid DeepSeek provider in opencode. With the free tier, plan for it to stop
  partway.
- With opencode 2.3.0, continue a session by its **real** ID (`-s ses_…` taken from the first run's JSON) or `-c`. Made-up
  `-s` IDs failed every time in this run.
