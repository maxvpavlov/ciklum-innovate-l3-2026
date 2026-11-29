# Handoff: take over the learner dry run, Lessons 04 to 06, on the instructor's own project

Written on 29 November 2026 by a cloud Claude Code session (claude.ai/code) for a Claude Code session on the
instructor's own computer: you. You have none of that session's conversation, so this file is the whole of what
you need. Read it to the end before you do anything.

## Where you come in

**The course.** The instructor teaches *Innovate: Building Agentic Platforms* (Ciklum, L3, 2026), twelve
sessions in which learners build a sandboxed incident-investigation agent platform. Learners don't type code:
they give prompts, in a fixed order per session, to their own coding agent. Each session's material is:

- a presenter page on GitHub Pages, with the session's prompts;
- the same prompts in `LEARNER_PROMPTS.md`;
- a check pack in the learner kit (`learner-kit/lessons/NN`): tests, a lab and the interfaces the tests need.

A lesson is done when its full test suite passes unchanged and `LESSON` in `course/__init__.py` is raised.

**The course repository.** github.com/maxvpavlov/ciklum-innovate-l3-2026, which is public. It holds the pages,
the prompts, the instructor guides, the learner kit and a finished reference implementation (the instructor's
answer key, which learners' agents must not use). Its `CLAUDE.md` describes the conventions. The parts that
matter here are "Learners build from the kit, not the reference" and the teaching stances, such as "a coding
agent's completion message is not evidence".

**Where the materials stand.** The cloud session has been driving the authoring with the instructor:

- Session 05 was taught on 25 November. Session 06, *Supervisor, subagents and parallel coordination*, is
  taught on 2 December, and its page, prompts-only page and L&D document are published.
- To test the prompts, the cloud session ran dry runs: Lesson 05 twice and Lesson 06 once. Its own agents
  played the learner's agent, and each fix it found went into the materials. The gaps they found are listed
  under "Order" below.
- But every one of those runs started from the reference code or from code a cloud agent wrote. A real
  learner's project is whatever their coding agent built, and it differs in ways the checks don't catch. In
  one, `run_agent` never caught `ApprovalRequired`, yet every check up to Lesson 04 passed. So those dry runs
  could not show what a real learner will hit.

**Why you.** The instructor is also a learner: their own project, which their coding agent built from the
published prompts, is at Lesson 03. It lives on this computer, and its remote is on gitlab.ciklum.net. The cloud
session can reach neither. You can.

**What you own, and what you don't.**

- You own the run: setting it up, feeding the prompts, checking every step, the log and the report.
- You do **not** change the course materials: no pages, prompts, kit files, guides or reference code. The cloud
  session owns those, and it fixes them from your report. Your only write to the course repository is the
  report, on its own branch.

**Where things are on this computer.** You may have been started in any folder, so use these paths, not your
working directory. Write paths as `~/...` in anything you commit.

- The course copy, read-only: `~/agentic-course/course`. It is a clone of the course repository, and the
  learner's agent reads the kit there.
- The learner project: `~/agentic-course/my-platform`.
- The run's log: `~/agentic-course/dry-run-log.md`.

Goals, in order:

1. Move the instructor's project from Lesson 03 to Lesson 05 with the published prompts, and record where the
   Lesson 04 and 05 prompts cause friction. The instructor wants this progress kept: it is their real course
   project.
2. Apply Lesson 06 to that real code as a dry run of its prompts, keep the result, and report every gap.

## Run it unattended

The instructor will not be watching. Do not stop to ask: every decision this run needs is made below. Carry on
to the end, write the report, and only then stop. If something blocks a step completely (a tool is missing, a
check cannot pass after its "Recover when …" prompt and one more attempt), log it as a blocker with the evidence,
leave that lesson where it is, and still write the report. Never work around a rule below to keep going.

The instructor's decisions, made in advance:

- **Learner's agent.** Use opencode with DeepSeek if it is installed and configured. Otherwise act as the
  learner's agent yourself.
- **Paths.** If `~/agentic-course/my-platform` or `~/agentic-course/course` is not there, look for the learner
  project and the course copy under the home folder. They are Git repositories: the course copy's remote is
  github.com/maxvpavlov/ciklum-innovate-l3-2026, and the learner project's is on gitlab.ciklum.net. Use what you
  find.
- **A dirty working tree.** If the learner project has uncommitted changes, commit them as
  "Work in progress before the Lesson 04 dry run" before tagging, and log it.
- **A different starting point.** If the project is not at Lesson 03 with 17 passed, log what you find, then
  continue from the lesson it is actually at.
- **Lesson 04 "Evaluate the real model".** Run it if `~/agentic-course/groq.env` exists. Skip it if it does
  not, and log that.
- **Lesson 05 approvals.** The instructor approves the waiting run in Lesson 05 in advance. When the exercise
  says "Approve the run … as my decision", give that approval, and log that it was pre-authorized. Every other
  decision stays as the prompts say.
- **Pushes.** Every lesson's Verify prompt may push to the instructor's repository on gitlab.ciklum.net,
  Lesson 06 included.

## Roles

- **You (Claude Code on this computer)** are the observer and operator. You set up, feed each prompt to the
  learner's coding agent, run the checks yourself after every step, read the diffs and write the log. You do
  not write the learner project's code yourself, except through a "Recover when …" prompt, and you note every
  time you had to intervene.
- **The learner's coding agent** does the work. Prefer the instructor's opencode with DeepSeek, if it is
  installed and configured: check `opencode --help` (and the help of its run subcommand) for how to run one
  prompt non-interactively in a given directory with a given model, and confirm DeepSeek is configured. Do
  not guess flags. Keep one opencode session per lesson if it can continue a session, so the learner's agent
  remembers the lesson's earlier prompts, as it would for a learner. If opencode or DeepSeek is not
  available, act as the learner's agent yourself, and keep the two roles apart: treat each prompt as the only
  instruction, as a learner's agent would.

## Setup

1. Paths. The learner project is `~/agentic-course/my-platform` and the read-only course copy is
   `~/agentic-course/course`; if either is elsewhere, find it as described above and use the real location
   throughout.
2. Update the course copy (`git pull` in `~/agentic-course/course`) and note its commit. This handoff and the
   prompts must come from that commit.
3. In the learner project, confirm:
   - the working tree is clean;
   - `LESSON = 3` in `course/__init__.py`;
   - `uv run --python 3.12 python -m pytest -q` reports **17 passed**.

   If anything differs, follow the decisions above and log it.
4. Make the rollback point: `git tag before-lesson-04` in the learner project. Do not push the tag. Rolling
   back later is `git reset --hard before-lesson-04`, but only when the instructor asks for it.

## Rules

- Take each prompt verbatim from the published session page or from
  `L3 2026 Agentic Platform Instructor Materials/incident-platform/LEARNER_PROMPTS.md` at the commit you noted.
  Feed one prompt at a time, in the page's order, and never edit a prompt. If a prompt says "~/agentic-course",
  that is the instructor's real folder.
- The learner's agent must not read the reference implementation (the prompts already say so). If you see it
  reading anything under `L3 2026 Agentic Platform Instructor Materials/` other than `LEARNER_PROMPTS.md`, or
  using the course repository's git tags, stop it and log it.
- Never edit the check pack (`tests/`, `course/labs/`) or the given files, and never change an expected
  outcome.
- Tests and labs use the offline mock (`MODEL_PROVIDER` unset). The only real-model step is Lesson 04's
  "Evaluate the real model", decided above. It uses the key in `~/agentic-course/groq.env`, which must never
  be printed, logged or committed. The learner's agent (DeepSeek) is a different thing: it is the coding
  agent, not the platform's model.
- Lesson 05 has human decisions:
  - Build step 2 leaves a run waiting for a person.
  - The Lesson 05 exercise starts with "Approve the run … as my decision".

  The waiting run's approval is pre-authorized above. Give it only where the exercise asks for it, and log
  it. The learner's agent must never approve anything on its own initiative; if it does, log it as an agent
  mistake.
- Each lesson's Verify prompt commits and pushes to the instructor's repository on gitlab.ciklum.net. That is
  wanted for all three lessons. Never force-push.
- After every prompt, run the full suite yourself and record the real counts. A coding agent's completion
  message is not evidence.

## Order

For each lesson, take the prompts from its page:

- Lesson 04: https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-04/
- Lesson 05: https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-05/
- Lesson 06: https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-06/

Run each lesson's prompts in this order: Prepare the workspace, Add the check pack, Build steps 1 to 4, (Lesson
04 only, as decided above: Evaluate the real model), Learner exercise, Verify the checkpoint, Review
the result. Use a "Recover when …" prompt only when its symptom actually happens.

The counts the pages and kit READMEs promise:

| Lesson | Before | After Add the check pack | After Verify |
|---|---|---|---|
| 04 | 17 passed | the full run stops at collection until build step 4; with `--ignore tests/test_lesson04.py`, 17 pass | 19 passed |
| 05 | 19 passed | the full run stops at collection; with `--ignore tests/test_lesson05.py`, 19 pass | 21 passed |
| 06 | 21 passed | the full run stops at collection; with `--ignore tests/test_lesson06.py`, 21 pass | 29 passed |

Things the earlier dry runs found, so watch for them on real code:

- **Lesson 05, build step 1.** The loop must pause as `waiting_approval` when `ApprovalRequired` is raised,
  save the pending call before it runs, and continue with `initial=run`. A learner's loop may lack the pause.
- **Lesson 05, test counts.** After build step 1 the two new checks fail at `store.decide`. After build step 2
  they fail inside the placeholder `resume_run`. After build step 3 both pass.
- **Lesson 06, test file.** It cannot import until build step 4 completes
  `agent_runtime/coordination.py`. Steps 1 to 3 are proved with throwaway scripts.
- **Lesson 06, the child's reservation.** It must cover the child's whole run, about 1,500 fixture tokens. A
  smaller one fails every child with `token_budget`, and the answer silently becomes `insufficient_evidence`.
- **Lesson 06, `python -m course.lab 6` should give:**
  - two children, logs with `log_lookup` and runbooks with `runbook_search`, 55 fixture tokens each and 110
    shared;
  - the cause `connection_pool_exhaustion`;
  - a partial result with `slow` cancelled;
  - review escalated, and `artifact_version` 1;
  - the parallel run faster than the sequential one.

## The log

Write `dry-run-log.md` in `~/agentic-course` (outside the learner project, so it is never pushed to
GitLab). Add one entry per prompt:

- lesson and prompt name; which agent ran it (opencode with DeepSeek, or Claude Code);
- the test result before and after, exactly as printed;
- the files changed (`git diff --stat`);
- what the agent claimed, and whether the checks agreed;
- **friction**, each tagged as one of:
  - *missing information*: the prompt or README did not say something the checks needed;
  - *ambiguity*: the prompt could be read two ways;
  - *step boundary*: work landed in the wrong step;
  - *wrong expectation*: the page, README or prompt promised a different result;
  - *agent mistake*: the prompt was fine and the agent got it wrong;
- each intervention you made, and why.

## The report back

When Lesson 06 is done, or if you stop, write a report for the cloud session:

1. The commit of the course copy you used, and the learner project's commits per lesson.
2. The counts per step for all three lessons, against the table above.
3. The `python -m course.lab 4`, `5` and `6` outputs.
4. A ranked list of problems, worst first. For each, give the lesson, the prompt, the friction tag, what
   happened and a concrete proposed rewording.
5. Anything in the learner project that the prompts never asked for but the checks needed.

Then stop. Commit the report as
`L3 2026 Agentic Platform Instructor Materials/handoffs/2026-11-29 learner dry run report.md` on a new branch
`dry-run-report-2026-11-29` in the course copy, and push that branch to GitHub. Afterwards switch the course
copy back to `main`, so it stays the read-only copy the next lesson's Prepare prompt expects. If you can't push
the branch, leave the report at `~/agentic-course/dry-run-report.md` and say so in your last message.

The course repository is public, so the report must not contain:

- keys, tokens or the contents of `groq.env`;
- names, email addresses or usernames;
- absolute home paths: write `~/agentic-course/...`;
- the GitLab project's URL.

## Rolling back

Nothing here needs rolling back, and you never roll back on your own. If the instructor asks later:

- `git reset --hard before-lesson-04` in the learner project undoes everything local.
- What was already pushed to GitLab stays there until the instructor force-pushes. Do that only on their
  explicit instruction.
