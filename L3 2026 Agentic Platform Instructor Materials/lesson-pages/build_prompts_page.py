"""Build a prompts-only page for a session: every prompt in order, with what it does for the build.

    python3 build_prompts_page.py 1

Writes lesson-pages/NN-just-prompts.html and docs/lesson-NN-just-prompts/index.html. The styles and
script come from the session's full page, and the prompts are copied verbatim from LEARNER_PROMPTS.md,
so rerun this whenever either changes. The explanations below are the only text written here.
"""
import html
import re
import sys
from pathlib import Path

from publish import wrap

HERE = Path(__file__).resolve().parent
MATERIALS = HERE.parent
REPO = MATERIALS.parent
PROMPTS = MATERIALS / "incident-platform" / "LEARNER_PROMPTS.md"
SITE = "https://maxvpavlov.github.io/ciklum-innovate-l3-2026"
COURSE = "https://github.com/maxvpavlov/ciklum-innovate-l3-2026"

# Per session: the full page it borrows its look from, and what each prompt does for the build.
# Each step is (prompt heading, short title, files, what it does, expected result).
SESSIONS = {
    1: {
        "full_page": "01-agent-runtime.html",
        "title": "The ReAct runtime",
        "goal": "By the end you have the agent runtime every later agent runs on: a bounded "
                "reason-act-observe loop that answers INC-001 with cited evidence and stops every "
                "run with a named reason. Run the prompts in this order, in your coding agent "
                "started in ~/agentic-course, and read each result before you paste the next one.",
        "facts": ["<b>9 prompts</b> in order", "ends at <b>7 passed</b> · <code>LESSON = 1</code>",
                  "offline mock model · no API keys"],
        "outcomes": [("A bounded loop", "the model proposes, the runtime checks and executes, the tool observes."),
                     ("Cited answers", "INC-001 ends in a cause with the log and runbook it came from."),
                     ("Named stops", "step_budget, token_budget, TimeoutError, repeated_action.")],
        "steps": [
            ("Prepare the workspace", "Set up your project", "lesson-00 · once per course",
             "Creates the course folder, a read-only copy of the course repository with its learner kit, "
             "and your own project from the kit's starter, then signs you in to gitlab.ciklum.net and pushes "
             "the project to a private repository named after your Ciklum acronym. Everything later is built "
             "in this project.",
             "<b>1 passed</b>, <code>LESSON = 0</code>, and <code>agentic-platform-&lt;your acronym&gt;</code> "
             "in your group on gitlab.ciklum.net."),
            ("Add the check pack", "Add the check pack", "given files and checks · no code yet",
             "Copies the given synthetic Astro data and the seven checks into your project (the given mock model "
             "is pasted in at step 2), then lists the exact interfaces the checks expect. This defines done "
             "before anything is built.",
             "The new test file fails to import, because the runtime does not exist yet."),
            ("Build step 1", "The run contract", "new · incident/core.py",
             "Defines Context, Limits, Reply and Run: who the run is for and what it may use (set by the "
             "platform), how far it may go, the shape of a model's reply, and the state of a run. Nothing the "
             "model sends can change the first two.",
             "A short contract script shows the fields and defaults. No lesson test can run yet."),
            ("Build step 2", "Model adapters", "new · incident/providers.py",
             "Adds the given mock model and adapters for OpenAI-compatible and Anthropic APIs, all returning "
             "one Reply shape, so the loop never depends on which model answers. Keys come only from the "
             "environment.",
             "Both request shapes checked against mock HTTP; the check pack's adapter tests run after step 3."),
            ("Build step 3", "The loop", "incident/core.py · run_agent",
             "Builds the reason-act-observe loop: each proposed tool call is recorded before it runs, each "
             "result goes back tagged with its call ID, and the final answer must cite only sources a tool "
             "returned. Adds the first guard, the step limit.",
             "The happy path, the step limit and both adapter checks pass: <b>5 of 7</b>."),
            ("Build step 4", "The guards", "incident/core.py · token, time, repeat",
             "Adds the token budget (checked before each model call), one deadline for the whole run, and the "
             "repeated-action guard, so every run ends in an answer or a named stop. Then triggers each one "
             "on purpose.",
             "<b>7 passed</b>; INC-001 answers <b>connection_pool_exhaustion</b> citing log-astro-001 and rb-pool-v1."),
            ("Learner exercise", "Break it on purpose", "a throwaway script",
             "Changes one limit at a time, predicts the failure, then runs it: one step, a tiny token budget, "
             "a short deadline with a slow mock. You see each guard stop a run for its own reason, then "
             "restore the normal limits.",
             "step_budget, token_budget and TimeoutError as predicted; the cited answer returns afterwards."),
            ("Verify the checkpoint", "Verify and push", "LESSON = 1 · commit · push",
             "Runs the full suite and the Session 01 demo unchanged, raises the checkpoint to 1 only if the "
             "capability is there, and pushes your work. This is the evidence, not the agent's summary.",
             "<b>7 passed</b>, <code>LESSON = 1</code>, and your work on gitlab.ciklum.net."),
            ("Review the result", "Review", "no changes",
             "Walks through what you built against the completion criteria and points out the design choices "
             "the checks do not force, such as how your loop enforces its deadline, and what each costs or gains.",
             "A review you can discuss in the next session."),
        ],
        "recover": [
            ("Recover when live mode fails before a request", "Only if you switched to a real model and it fails at once."),
            ("Recover when the final message cannot be parsed", "When the run fails because the last answer is not the expected JSON."),
            ("Recover when the lesson command says the checkpoint is too early", "When the demo refuses to run because LESSON is still 0."),
            ("Recover when a native python package cannot load on macos", "When Python fails before any course code runs, on a Mac."),
        ],
        "next": "Session 02: Reliable tools and MCP integration",
    },
    2: {
        "full_page": "02-tools-and-mcp.html",
        "fold": True,
        "title": "Reliable tools and MCP",
        "goal": "By the end your project has its lasting layout, a running platform with a console, and a "
                "tool boundary every call passes through: checked before dispatch, approved per exact action, "
                "written once, and reached over a real MCP connection. Run the prompts in this order, in your "
                "coding agent started in ~/agentic-course, and read each result before you paste the next one.",
        "facts": ["<b>10 prompts</b> in order", "ends at <b>12 passed</b> · <code>LESSON = 2</code>",
                  "offline mock model · real MCP over stdio"],
        "outcomes": [("A visible platform", "your Session 01 agent runs INC-001 from the console before you build anything."),
                     ("A tool boundary", "known tool, granted to this run, valid arguments, before any handler runs."),
                     ("Exact approval, one effect", "an approval covers one action, and a repeated write happens once."),
                     ("Real MCP", "the read tools travel over stdio, and the boundary does not move.")],
        "steps": [
            ("Prepare the workspace", "Prepare", "confirms lesson-01 · refreshes the course copy",
             "Opens your project, confirms your Session 01 work still passes, and updates your read-only copy "
             "of the course repository, because the kit has changed since Session 01. Your project is not changed.",
             "the course copy moved to the latest commit, with the Lesson 02 kit files that changed; "
             "<code>learner-kit/lessons/02/README.md</code> opens with \"First: move to the course layout and start "
             "the platform\". Your project still at <code>LESSON = 1</code>, <b>7 passed</b>."),
            ("Move to the course layout and start the platform", "Move and start the platform",
             "incident/ → agent_runtime/ and course/ · new agentic_platform/",
             "Moves your runtime into <code>agent_runtime/</code> and the course scaffolding into <code>course/</code>, "
             "copies the given platform shell from the kit into <code>agentic_platform/</code> (each as its own commit), "
             "adds AGENTS.md, the briefing your coding agent reads at the start of every later session, and starts "
             "the platform. Sign in as demo-astro, submit INC-001 in Runs, and open Tools.",
             "still <b>7 passed</b>; the console shows checkpoint lesson-01, INC-001 answered with cited evidence, and "
             "a Tools view saying the tool boundary is not built yet."),
            ("Add the check pack", "Add the check pack", "checks · no code yet",
             "Copies the Session 02 checks into your project and lists the exact interfaces they expect, including "
             "what the given platform needs from your executor. This defines done before anything is built.",
             "<code>test_lesson02.py</code> fails to import, because the tool boundary does not exist yet."),
            ("Build step 1", "Validate before dispatch", "new · agent_runtime/tools.py",
             "Builds ToolExecutor: an unknown tool, a tool the run was not granted, and malformed or extra "
             "arguments are refused before any handler runs, with errors that say whether a retry can help.",
             "rejections shown in a demonstration; Session 01 tests still <b>7 passed</b> (the new test file "
             "imports from step 2)."),
            ("Build step 2", "Exact approval, one effect", "agent_runtime/tools.py · approval and ledger",
             "Adds the mock_remediate write tool, an approval bound to tenant, run, tool and arguments, and a "
             "SQLite ledger that records the effect once, so a repeated approved write is replayed, not redone.",
             "replayed false, then true after reopening; one effect stored; <b>11 passed, 1 failed</b> (the MCP check)."),
            ("Build step 3", "The MCP server", "new · agent_runtime/mcp_bridge.py",
             "Puts the two read tools and the runbook resource behind a real MCP server, with the tenant fixed "
             "by the launcher and stdout kept for the protocol.",
             "discovery lists log_lookup, runbook_search and the runbook resource; still <b>11 passed, 1 failed</b>."),
            ("Build step 4", "Reads over MCP", "agent_runtime/mcp_bridge.py · client and adapter",
             "Connects the stdio client behind the executor and runs the same investigation through it. "
             "Discovery grants nothing: the executor still decides, and a lost connection comes back as tool_unavailable.",
             "protocol 2026-07-28, the same cited answer as Session 01, and <b>12 passed</b>."),
            ("Learner exercise", "Break it on purpose", "a throwaway script and the console",
             "Predicts, then runs: a tenant argument, a write from a read-only run, a tiny output limit and an "
             "approved write repeated after reopening. Then repeats the denied and approval cases in the "
             "console's Tools view as demo-astro and demo-operator.",
             "invalid_arguments, permission_denied, output_too_large, replayed true, and approval_required with a key."),
            ("Verify the checkpoint", "Verify and push", "LESSON = 2 · commit · push",
             "Runs the full suite and the Session 02 demo unchanged, raises the checkpoint to 2 only if the "
             "capability is there, and pushes your work. This is the evidence, not the agent's summary.",
             "<b>12 passed</b>, <code>LESSON = 2</code>, a Lesson 02 entry in <code>AGENTS.md</code>, and your work on gitlab.ciklum.net."),
            ("Review the result", "Review", "no changes",
             "Walks through what you built against the completion criteria and points out the design choices "
             "the checks do not force, such as what your adapter trusts about the tenant.",
             "A review you can discuss in the next session."),
        ],
        "recover": [
            ("Recover when mcp startup or parsing fails", "When the MCP server will not start or its replies cannot be read."),
            ("Recover when result-field attribute error", "When code reading an MCP result fails on a missing field."),
            ("Recover when tool exists but returns permission_denied", "When a tool you expect to work is refused for this run."),
            ("Recover when a changed schema breaks an integration", "When a tool's contract changed and a caller now fails."),
        ],
        "next": "Session 03: Context, retrieval and memory",
    },
    3: {
        "full_page": "03-context-and-memory.html",
        "fold": True,
        "title": "Context, memory and a real model",
        "goal": "By the end your platform controls the evidence its agent reads, by tenant, by conversation round, "
                "by version and by expiry, and the same loop answers through a real model on Groq, visible in your "
                "console. Run the prompts in this order, in your coding agent started in ~/agentic-course, and read "
                "each result before you paste the next one.",
        "facts": ["<b>11 prompts</b> in order", "ends at <b>17 passed</b> · <code>LESSON = 3</code>",
                  "checks offline · your own free <a href=\"../groq-key/\">Groq key</a> for the live run"],
        "outcomes": [("Tenant-scoped retrieval", "the same query finds each tenant's own runbook, with its source and version."),
                     ("Whole rounds", "the next model request is bounded, and no tool result loses its call."),
                     ("Versions and expiry", "a stale write fails; an expired or other-tenant memory reads as nothing."),
                     ("A real model, named", "INC-001 runs on Groq, and the run page says which model answered and where.")],
        "steps": [
            ("Prepare the workspace", "Prepare", "confirms lesson-02 · refreshes the course copy",
             "Opens your project, reads its AGENTS.md, confirms your Session 02 work still passes and updates your "
             "read-only copy of the course repository, which now holds the Session 03 kit. Your project is not changed.",
             "the course copy moved to the latest commit, with the Lesson 03 kit files that changed, including "
             "<code>given/course/fixtures.py</code> and <code>given/agentic_platform/console/views/runs.js</code>. Your "
             "project still at <code>LESSON = 2</code>, "
             "<b>12 passed</b>."),
            ("Add the check pack", "Add the check pack", "two given files and checks · no code yet",
             "Copies the updated tool definitions into <code>course/</code>, the updated console run page into "
             "<code>agentic_platform/</code> and the Session 03 checks into your project, then lists the exact "
             "interfaces they expect. This defines done before anything is built.",
             "<b>12 passed</b>, and <code>test_lesson03.py</code> failing to import until "
             "<code>agent_runtime.context</code> exists."),
            ("Build step 1", "Retrieve within the tenant", "new · agent_runtime/context.py · retrieve",
             "Builds retrieval that filters the runbooks to the run's tenant before ranking them by visible word "
             "overlap, keeping each source's ID and version, and puts it behind the runbook_search tool.",
             "<code>payments</code> finds <b>rb-pool-v1</b> for Astro and <b>rb-quota-v1</b> for Locomotive; earlier "
             "checks still <b>12 passed</b>."),
            ("Build step 2", "Whole conversation rounds", "agent_runtime/context.py · select_context",
             "Selects the next model request: the instruction and task, then whole assistant/tool rounds from the newest "
             "back, within a character budget. The full history is kept separately.",
             "a reduced conversation with no orphaned tool-call IDs, and <code>task_exceeds_context_budget</code> when "
             "even the task does not fit."),
            ("Build step 3", "Versioned artifacts", "agent_runtime/context.py · EvidenceStore",
             "Saves investigation reports as tenant-scoped, versioned artifacts. A writer names the version it "
             "replaces, and a stale expectation fails inside the transaction.",
             "version <b>1</b>, then <code>stale_artifact_version</code>; <b>14 passed, 3 failed</b> (memory and the two "
             "real-model checks)."),
            ("Build step 4", "Memory that expires", "agent_runtime/context.py · remember, recall",
             "Adds tenant-scoped memory with a time to live, then compares the investigation with the full history and "
             "with bounded context, reporting the outcome as well as the size.",
             "the same cited answer either way; <b>15 passed, 2 failed</b>: the two real-model checks."),
            ("Harden the runtime for a real model", "Harden for a real model",
             "agent_runtime/core.py · agent_runtime/providers.py",
             "Prepares the loop for what real models do: a system prompt that spells out which tool to call first, "
             "with which argument names, when to stop and what the answer must hold; the JSON answer taken from a "
             "fenced or prefaced reply; a tool call Groq refuses asked for again at most twice; a reasoning-effort "
             "setting; named failures for rate limits, outages, bad keys and timeouts; and model events that record "
             "which model answered, at which host and how fast.",
             "<b>17 passed</b>; still entirely offline."),
            ("Connect the platform to Groq", "Connect Groq", "~/agentic-course/groq.env · platform restarted",
             "Writes the Groq settings to a file outside your project, including <code>MODEL_REASONING_EFFORT=low</code>, "
             "waits while you paste your key into it, checks the key without printing it and restarts only the "
             "platform on Groq. You submit INC-001, then INC-003 once it has finished. No key yet? "
             "<a href=\"../groq-key/\">Get one first</a>.",
             "INC-001's run page reads <b>tokens from qwen/qwen3.8-27b at api.groq.com</b>, with a cited answer; "
             "INC-003 should end <code>insufficient_evidence</code>. A failed run names its code."),
            ("Learner exercise", "Push on each boundary", "a throwaway script",
             "Predicts, then runs: the same query for both tenants, a stale artifact write, a smaller context budget "
             "on a long conversation, and the investigation before and after context selection.",
             "rb-pool-v1 and rb-quota-v1, stale_artifact_version, no orphaned tool-call IDs, the same cited answer."),
            ("Verify the checkpoint", "Verify and push", "LESSON = 3 · commit · push",
             "Runs the full suite and the Session 03 demo unchanged on the offline mock, raises the checkpoint to 3 "
             "only if the capability is there, and pushes your work. This is the evidence, not the agent's summary.",
             "<b>17 passed</b>, <code>LESSON = 3</code>, a Lesson 03 entry in <code>AGENTS.md</code>, your work on "
             "gitlab.ciklum.net, and no key in the commit."),
            ("Review the result", "Review", "no changes",
             "Walks through what you built against the completion criteria and points out the design choices the "
             "checks do not force, such as how your selector measures size.",
             "A review you can discuss in the next session."),
        ],
        "recover": [
            ("Recover when no runbook matches", "When a runbook search returns nothing for a query you expected to match."),
            ("Recover when a provider rejects conversation history", "When a model request fails after the history was trimmed."),
            ("Recover when an artifact update reports stale_artifact_version", "When saving a report fails because another write came first."),
            ("Recover when memory seems to disappear", "When a remembered value reads as nothing."),
            ("Recover when a real-model run fails", "When a run on Groq ends with a provider, tool-call or answer failure code."),
        ],
        "next": "Session 04: Build the agent evaluation harness",
    },
    4: {
        "full_page": "04-evaluation-harness.html",
        "fold": True,
        "title": "Build the agent evaluation harness",
        "goal": "By the end your platform has a measuring instrument: five cases with their expected outcomes, "
                "repeated trials with every row kept, separate grades for outcome, evidence and tool policy, and a "
                "judge you can calibrate. Run the prompts in this order, in your coding agent started in "
                "~/agentic-course, and read each result before you paste the next one.",
        "facts": ["<b>10 prompts</b> in order", "ends at <b>19 passed</b> · <code>LESSON = 4</code>",
                  "checks offline · one live run with your Groq key"],
        "outcomes": [("Cases first", "the expected outcome is written before any run, and the dataset has a hash."),
                     ("Three grades", "outcome, evidence and tool policy, each with its own verdict."),
                     ("Every row", "repeated trials, held-out cases apart, no average hiding a bad case."),
                     ("A checked judge", "a model that grades is calibrated against people before it counts.")],
        "steps": [
            ("Prepare the workspace", "Prepare", "confirms lesson-03 · refreshes the course copy",
             "Opens your project, reads its AGENTS.md, confirms your Session 03 work still passes and updates your "
             "read-only copy of the course repository, which now holds the Session 04 kit. Your project is not changed.",
             "your project at the lesson-03 checkpoint with <b>17 passed</b>, and the course copy moved to the latest "
             "commit with the Lesson 04 kit: <code>given/CASES.py</code>, <code>given/MockProvider.py</code>, the console's "
             "<code>given/agentic_platform/console/app.js</code> and the checks."),
            ("Add the check pack", "Add the check pack", "the checks · no code yet",
             "Copies the Session 04 checks into your project and lists the exact interfaces they expect. The two given "
             "definitions are added later, in the build steps that change their files. The given console app.js is copied "
             "now: it fixes the Runs dropdown, which used to reset to INC-001 on every refresh.",
             "the given console <code>app.js</code> copied over; <b>17 passed</b>, and <code>test_lesson04.py</code> failing to import until <code>agent_runtime.evaluate</code> "
             "provides <code>CASES</code>, <code>evaluate</code>, <code>grade</code> and <code>judge_agreement</code>."),
            ("Build step 1", "The cases", "new · agent_runtime/evaluate.py · CASES",
             "Adds the five given cases unchanged: each names a tenant, an incident and the outcome a correct "
             "investigation must reach, split into development and held-out cases, with a hash of the whole list.",
             "<code>CASES</code> exactly as given, each case explained, a dataset hash of <code>7d345084…</code>; the "
             "earlier <b>17</b> still pass."),
            ("Build step 2", "Three separate grades", "agent_runtime/evaluate.py · grade · the given mock",
             "Grades every run on its outcome, its evidence and its tool policy separately, shows a plausible but wrong "
             "answer failing, then swaps in the given mock, which no longer takes a cause from a runbook alone.",
             "the clock-skew answer for INC-001 graded <b>outcome false</b>; INC-404 ending <code>insufficient_evidence</code> "
             "and <code>unknown</code>."),
            ("Build step 3", "Repeated trials", "agent_runtime/evaluate.py · evaluate",
             "Runs every case several times with a fresh start each time, keeps a row per trial and reports the "
             "dataset, split, quality, usage and latency, with no cost unless pricing is configured.",
             "two trials on the held-out split give <b>four rows</b>, all passed on the mock."),
            ("Build step 4", "A judge you calibrate", "agent_runtime/evaluate.py · judge_agreement · model_judge",
             "Compares paired human and judge labels and flags the disagreements for a person, and adds the optional "
             "judge interface, which treats the agent's answer as data to grade.",
             "agreement <b>0.67</b> with review index <b>1</b>, and <b>19 passed</b>."),
            ("Evaluate the real model", "The real model", "a throwaway script · groq.env · held_out × 2",
             "Runs the held-out cases twice on Qwen through Groq, paced for the free tier, with a judge on a different "
             "model. You label each answer before you see the judge's verdict, then compare the two.",
             "four rows of about 3,000 tokens; usually all pass the checks, and the judge may disagree with you on an "
             "INC-003 answer; an agreement rate and the rows to review."),
            ("Learner exercise", "Break the grades on purpose", "a throwaway script",
             "Predicts, then runs: an answer with no evidence, a run that tried to remediate, two held-out trials and "
             "the calibration example.",
             "evidence false, tool_policy false, four rows, review index 1; the project restored."),
            ("Verify the checkpoint", "Verify and push", "LESSON = 4 · commit · push",
             "Runs the full suite and the Session 04 demo unchanged on the offline mock, raises the checkpoint to 4 "
             "only if the capability is there, and pushes your work. This is the evidence, not the agent's summary.",
             "<b>19 passed</b>, <code>LESSON = 4</code>, a Lesson 04 entry in <code>AGENTS.md</code> and your work on "
             "gitlab.ciklum.net."),
            ("Review the result", "Review", "no changes",
             "Walks through what you built against the completion criteria and points out the design choices the "
             "checks do not force.",
             "A review you can discuss in the next session."),
        ],
        "recover": [
            ("Recover when a comparison improves after changing the cases", "When a result looks better but the cases or the split changed."),
            ("Recover when live cost appears unavailable", "When a live evaluation reports no cost."),
            ("Recover when one live trial passes and another fails", "When repeated live trials disagree."),
            ("Recover when the judge disagrees with an obvious check", "When the model judge contradicts a deterministic check."),
        ],
        "next": "Session 05: Checkpoints, recovery and human approval",
    },
    5: {
        "full_page": "05-checkpoints-and-approval.html",
        "fold": True,
        "title": "Checkpoints, recovery and human approval",
        "goal": "By the end a run can stop and continue: its state is saved before every tool call, a write waits "
                "for a person's decision on the exact action, and a resumed run uses saved evidence, not the model, to "
                "tell what already happened. Run the prompts in this order, in your coding agent started in "
                "~/agentic-course, and read each result before you paste the next one.",
        "facts": ["<b>9 prompts</b> in order", "ends at <b>21 passed</b> · <code>LESSON = 5</code>",
                  "offline · no model key needed"],
        "outcomes": [("Saved before dispatch", "a pending call is on record before it runs, so no crash loses it."),
                     ("An exact decision", "a person approves one action key, with an expiry, as its own record."),
                     ("The same loop resumes", "pending call first, only the approvals still valid, terminal runs refused."),
                     ("Evidence, not narrative", "the ledger, not the model, says whether a write already happened.")],
        "steps": [
            ("Prepare the workspace", "Prepare", "confirms lesson-04 · refreshes the course copy",
             "Opens your project, reads its AGENTS.md, confirms your Session 04 work still passes and updates your "
             "read-only copy of the course repository, which now holds the Session 05 kit. Your project is not changed.",
             "your project at the lesson-04 checkpoint with <b>19 passed</b>, and the course copy moved to the latest "
             "commit with the Lesson 05 kit: the checks only, no given files."),
            ("Add the check pack", "Add the check pack", "the checks · no code yet",
             "Copies the Session 05 checks into your project and lists what they need from your code, including the "
             "pause and resume support your loop may not have yet.",
             "<code>test_lesson05.py</code> failing to import until <code>agent_runtime.durable</code> exists, which stops "
             "the whole run; with it ignored, <b>19 passed</b>."),
            ("Build step 1", "Save the run, stop the loop", "new · agent_runtime/durable.py · core.py if needed",
             "Adds only what your loop lacks to pause and continue a run, then saves and rebuilds a run under its tenant "
             "and run ID, with a placeholder resume_run so the new checks import.",
             "a run saved with its pending call and rebuilt from the same file; the other tenant's lookup failing as "
             "<code>run_not_found</code>; no approval recorded; <b>19 passed</b>, the two new checks failing at "
             "<code>store.decide</code> until step 2."),
            ("Build step 2", "Store the exact decision", "agent_runtime/durable.py · decide · the approvals still valid",
             "Reaches waiting_approval with the labelled remediation fixture, shows the exact proposal and stores approve "
             "or deny with an expiry. The run you are shown stays waiting for your decision.",
             "a waiting run with no effect and its run ID, kept under <code>var/</code>; the proposed <code>mock_remediate</code> on "
             "INC-001 with its action key; <code>decide</code> tried only on throwaway runs."),
            ("Build step 3", "Resume from the pending call", "agent_runtime/durable.py · resume_run · agent_runtime/tools.py if needed",
             "Continues a stored run in the same loop with only the approvals still valid, and refuses denied or "
             "cancelled runs. The demonstration counts effects through ToolExecutor.db, so that must be an open "
             "connection, not a file path.",
             "an approved run resumed to <code>completed</code> with one effect, an expired approval still waiting, a "
             "denied run refused; <b>21 passed</b>."),
            ("Build step 4", "Crash on purpose", "the check pack · the crash demonstration",
             "Confirms the check pack passes and demonstrates the crash right after the write, an expired approval and a "
             "denial, in a throwaway script.",
             "usually no new code; <code>effects_after_crash_and_resume: 1</code> and why that local guarantee does not "
             "cover a remote API."),
            ("Learner exercise", "Break the recovery on purpose", "a throwaway script",
             "Approves and resumes the run step 2 left waiting, as your decision; then predicts and runs a crash after the "
             "write, an expired approval, a denial and changed arguments.",
             "your run completed; then, each in a fresh throwaway database: completed with one effect, still waiting, "
             "PermissionError, and a new key the old approval does not cover."),
            ("Verify the checkpoint", "Verify and push", "LESSON = 5 · commit · push",
             "Runs the full suite and the Session 05 demo unchanged on the offline mock, raises the checkpoint to 5 "
             "only if the capability is there, and pushes your work. This is the evidence, not the agent's summary.",
             "<b>21 passed</b>, <code>LESSON = 5</code>, a Lesson 05 entry in <code>AGENTS.md</code> and your work on "
             "gitlab.ciklum.net."),
            ("Review the result", "Review", "no changes",
             "Walks through what you built against the completion criteria and points out the design choices the "
             "checks do not force.",
             "A review you can discuss in the next session."),
        ],
        "recover": [
            ("Recover when resume still waits after approval", "When an approved run will not continue."),
            ("Recover when a restart loses the run", "When a run is gone after a restart."),
            ("Recover when two effects appear", "When the crash check counts more than one effect."),
            ("Recover when a remote effect cannot be reconciled", "When a real external system cannot confirm a write."),
            ("Recover when the demo cannot read the effects ledger", "When the crash check cannot count effects."),
        ],
        "next": "Session 06: Supervisor, subagents and parallel coordination",
    },
    6: {
        "full_page": "06-supervisor-and-subagents.html",
        "fold": True,
        "title": "Supervisor, subagents and parallel coordination",
        "goal": "By the end one investigation is answered by a supervisor and two scoped child agents: the model proposes "
                "the work, the application decides each child's tool, budget and limits, independent work runs in "
                "parallel under a deadline, and every reply is matched to its request. Run the prompts in this order, in "
                "your coding agent started in ~/agentic-course, and read each result before you paste the next one.",
        "facts": ["<b>9 prompts</b> in order", "ends at <b>29 passed</b> · <code>LESSON = 6</code>",
                  "offline · no model key needed"],
        "outcomes": [("Contracts, not prompts", "the model proposes a task ID, a role and an objective; the application decides the rest."),
                     ("Scoped children", "a new run ID, the parent's ID, one tool, no approvals, no delegate."),
                     ("One budget", "reserved before a child starts, settled after it ends."),
                     ("Bounded coordination", "a deadline that keeps finished work, replies matched to requests, review that escalates.")],
        "steps": [
            ("Prepare the workspace", "Prepare", "confirms lesson-05 · refreshes the course copy",
             "Opens your project, reads its AGENTS.md, confirms your Session 05 work still passes and updates your "
             "read-only copy of the course repository, which now holds the Session 06 kit. Your project is not changed.",
             "your project at the lesson-05 checkpoint with <b>21 passed</b>, and the course copy moved to the latest "
             "commit with the Lesson 06 kit: <code>given/SupervisorProvider.py</code> and the checks."),
            ("Add the check pack", "Add the check pack", "the checks · no code yet",
             "Copies the Session 06 checks into your project and lists the interfaces they expect, including a small "
             "batch hook in the loop. The given planning fixture is pasted later, in build step 1.",
             "<code>test_lesson06.py</code> failing to import until build step 4 completes <code>agent_runtime/coordination.py</code>, "
             "which stops the whole run; with it ignored, <b>21 passed</b>."),
            ("Build step 1", "A contract and a scoped child", "new · agent_runtime/supervisor.py · delegate",
             "Validates the supervisor's proposals and starts each child with only its role's tool, a new run ID, the "
             "parent's ID and no approvals; reuses an identical contract and refuses a changed one.",
             "a logs child with only <code>log_lookup</code>; <code>task_id_conflict</code> and "
             "<code>child_privilege_escalation</code> shown; the answer citing <code>log-astro-001</code> and "
             "<code>rb-pool-v1</code>; no budget or batch hook yet; <b>21 passed</b>."),
            ("Build step 2", "One shared budget", "agent_runtime/supervisor.py · SharedBudget",
             "Reserves a child's share before it starts and settles what it used afterwards, with limits on agents, depth "
             "and tokens.",
             "a measured reservation (about 1,500 per child); 110 fixture tokens spent by the INC-001 team; with "
             "<code>max_agents=1</code> one child and <code>insufficient_evidence</code>."),
            ("Build step 3", "Parallel, with a deadline", "new · agent_runtime/coordination.py · agent_runtime/core.py",
             "Schedules independent work with a concurrency limit and a deadline, and lets the supervisor run its "
             "children in parallel through a small batch hook in the loop.",
             "a cycle refused, a dependant blocked, a slow item cancelled at the deadline, a cancelled child charged in "
             "full, and the parallel run faster than the sequential one, in a throwaway script; <b>21 passed</b>."),
            ("Build step 4", "Replies and review", "agent_runtime/coordination.py · accept_reply · bounded_review",
             "Accepts only the reply that matches its request at the next version, and stops a review that never "
             "converges at its round limit.",
             "a mismatched and a stale reply refused, the review escalated; the Lesson 06 tests import at last: <b>29 passed</b>."),
            ("Learner exercise", "Break the coordination on purpose", "a throwaway script",
             "Predicts, then runs: one agent allowed, a child above its parent's tools, a reused task ID, a slow worker, "
             "a failed predecessor and a stale reply, and compares the team, sequential and parallel, with one agent "
             "that has both read tools.",
             "insufficient_evidence, child_privilege_escalation, task_id_conflict, blocked, partial, ValueError; 170 "
             "fixture tokens and 6 model calls against 75 and 3, faster only in parallel and only while the "
             "supervisor's own calls cost nothing."),
            ("Verify the checkpoint", "Verify and push", "LESSON = 6 · commit · push",
             "Runs the full suite and the Session 06 demo unchanged on the offline mock, raises the checkpoint to 6 "
             "only if the capability is there, and pushes your work. This is the evidence, not the agent's summary.",
             "<b>29 passed</b>, <code>LESSON = 6</code>, a Lesson 06 entry in <code>AGENTS.md</code> and your work on "
             "gitlab.ciklum.net."),
            ("Review the result", "Review", "no changes",
             "Walks through what you built against the completion criteria and points out the design choices the "
             "checks do not force.",
             "A review you can discuss in the next session."),
        ],
        "recover": [
            ("Recover when delegation fails before a child starts", "When delegate refuses before any child runs."),
            ("Recover when the parent declares success with one failed child", "When the answer is complete despite a failed child."),
            ("Recover when the scheduler appears to hang", "When scheduled work never finishes."),
            ("Recover when parallel execution is not faster", "When the parallel run takes as long as the sequential one."),
            ("Recover when the supervisor's answer cites no evidence", "When the answer is complete but cites nothing."),
        ],
        "next": "Session 07: A2A across independent agent services",
    },
    7: {
        "full_page": "07-a2a-remote-agents.html",
        "fold": True,
        "title": "A2A across independent agent services",
        "goal": "By the end your platform can call an agent it does not run: a runbook specialist in a service of its own, "
                "found by its Agent Card, reached over HTTP with a bearer token, followed as a stream of task events and "
                "cancelled by its task ID, while your client still checks the tenant, the skill and how the task ended. "
                "Run the prompts in this order, in your coding agent started in ~/agentic-course, and read each result "
                "before you paste the next one.",
        "facts": ["<b>9 prompts</b> in order", "ends at <b>31 passed</b> · <code>LESSON = 7</code>",
                  "offline · a real local HTTP service"],
        "outcomes": [("A card, checked", "the service says what it offers; your client refuses a card without the skill it needs."),
                     ("A token, enforced", "the card names the scheme; the middleware is what answers 401."),
                     ("A task, followed", "submitted, working, an artifact and one ending, read as events."),
                     ("A cancel, by ID", "a dropped connection stops nothing; the task ID is your handle.")],
        "steps": [
            ("Prepare the workspace", "Prepare", "confirms lesson-06 · refreshes the course copy",
             "Opens your project, reads its AGENTS.md, confirms your Session 06 work still passes and updates your "
             "read-only copy of the course repository, which now holds the Session 07 kit. Your project is not changed.",
             "your project at the lesson-06 checkpoint with <b>29 passed</b>, and the course copy moved to the latest "
             "commit with the Lesson 07 kit: <code>given/course/local_service.py</code> and the checks."),
            ("Add the check pack", "Add the check pack", "the checks and the launcher · no code yet",
             "Copies the Session 07 checks and the given service launcher into your project and lists the interfaces "
             "they expect, including the <code>app</code> the lab starts as a separate service.",
             "this time the test file imports: <b>29 passed, 2 failed</b>, both Lesson 07 checks, until "
             "<code>agent_runtime/a2a_client.py</code> exists."),
            ("Build step 1", "The card and the token", "new · agent_runtime/a2a_service.py",
             "Publishes the specialist's Agent Card at its well-known address and guards the task endpoint with the "
             "bearer token. A stub executor stands in until the next step.",
             "the card read without a token, naming the <code>runbooks</code> skill, <code>/a2a</code> over JSON-RPC "
             "1.0, streaming and a bearer scheme; 401 without the token; still 29 passed, 2 failed."),
            ("Build step 2", "The task's life", "agent_runtime/a2a_service.py · SpecialistExecutor",
             "Runs the specialist's own agent loop with only <code>runbook_search</code> and reports the task as "
             "events: the task, working, the evidence artifact and one ending.",
             "four events for INC-001: <code>SUBMITTED</code>, <code>WORKING</code>, the evidence artifact and "
             "<code>COMPLETED</code>; a failed run with no artifact, while an <code>insufficient_evidence</code> answer "
             "still completes the task; still 29 passed, 2 failed."),
            ("Build step 3", "The client adapter", "new · agent_runtime/a2a_client.py · RemoteSpecialist",
             "Checks the tenant before any request, discovers the card and its skill, reads the stream and accepts only "
             "a finished task with its evidence. A card that cannot be fetched gets a name of its own, and a stream "
             "that ends early, times out or drops becomes one named error that keeps the remote task ID; no check "
             "covers either, so read your adapter for them.",
             "the answer citing <code>rb-pool-v1</code>; a wrong tenant refused with a <code>PermissionError</code> "
             "naming <code>tenant_mismatch</code>, a missing skill refused, an unreachable card named and an "
             "incomplete stream named with its task ID, by names of your choosing; <b>30 passed, 1 failed</b>."),
            ("Build step 4", "Cancel, and the full demo", "agent_runtime/a2a_client.py · cancel_slow_task",
             "Cancels a slow remote task by its ID and runs the whole demonstration over real local HTTP through the "
             "given launcher, from the Lesson 07 tests; the Verify prompt raises <code>LESSON</code>. Any call that "
             "takes a caller's context checks its tenant, cancellation included.",
             "<code>TASK_STATE_CANCELED</code>, four stream events, 401 without the token; <b>31 passed</b>, "
             "<code>LESSON</code> still 6; and who else could cancel the task by its ID: anyone holding the shared "
             "credential."),
            ("Learner exercise", "Break the remote call on purpose", "a throwaway script · the service on its own port, on the mock",
             "Predicts, then runs: no token, a card without the skill, a slow task cancelled, and a stream cut short "
             "by a client timeout, telling each kind of failure apart.",
             "401, the missing skill refused, TASK_STATE_CANCELED and the cut-short stream named with its task ID, "
             "each explained; the service stopped afterwards."),
            ("Verify the checkpoint", "Verify and push", "LESSON = 7 · commit · push",
             "Runs the full suite and the Session 07 demo unchanged on the offline mock, raises the checkpoint to 7 "
             "only if the capability is there, and pushes your work. This is the evidence, not the agent's summary.",
             "<b>31 passed</b>, <code>LESSON = 7</code>, a Lesson 07 entry in <code>AGENTS.md</code> and your work on "
             "gitlab.ciklum.net."),
            ("Review the result", "Review", "no changes",
             "Walks through what you built against the completion criteria and points out the design choices the "
             "checks do not force.",
             "A review you can discuss in the next session."),
        ],
        "recover": [
            ("Recover when an old tutorial's types or imports fail", "When the code uses names the pinned A2A SDK does not have."),
            ("Recover when the server rejects a status event", "When the service refuses a status update."),
            ("Recover when the stream ends with no complete answer", "When the stream stops before COMPLETED or without an artifact."),
            ("Recover when a local port is already occupied", "When the specialist cannot start on the port you chose."),
        ],
        "next": "Session 08: Platform core, agent registry and console",
    },
    8: {
        "full_page": "08-platform-registry-console.html",
        "fold": True,
        "title": "Platform core, agent registry and console",
        "goal": "By the end every agent is a registered, versioned definition, every run records exactly which version "
                "and hash it used, your Session 07 specialist is a remote agent pinned by its card's hash, and the console "
                "shows each identity its tenant's runs, the registry and the approvals waiting for an operator. Run the "
                "prompts in this order, in your coding agent started in ~/agentic-course, and read each result before you "
                "paste the next one.",
        "facts": ["<b>9 prompts</b> in order", "ends at <b>37 passed</b> · <code>LESSON = 8</code>",
                  "offline · the console in your browser"],
        "outcomes": [("A catalogue", "every agent a validated, immutable, versioned definition; state kept apart from content."),
                     ("A pin", "a remote agent trusted only as far as the card you registered, compared on every call."),
                     ("A front door", "one API resolves, records and leases every run, within the caller's tenant."),
                     ("A window", "the console shows each identity what the API allows, and every value as text.")],
        "steps": [
            ("Prepare the workspace", "Prepare", "confirms lesson-07 · refreshes the course copy",
             "Opens your project, reads its AGENTS.md, confirms your Session 07 work still passes and updates your "
             "read-only copy of the course repository, which now holds the Session 08 kit. Your project is not changed.",
             "your project at the lesson-07 checkpoint with <b>31 passed</b>, and the course copy moved to the latest "
             "commit with the Lesson 08 kit: the checks only, no given files."),
            ("Add the check pack", "Add the check pack", "the checks only · no code yet",
             "Copies the Session 08 checks into your project and lists the interfaces, routes, fields and codes they "
             "expect. The platform shell is yours from here: no files are given.",
             "the full run stops at collection until <code>agentic_platform/platform.py</code> exists; with the Lesson 08 "
             "file ignored, <b>31 passed</b>."),
            ("Build step 1", "The registry", "new · agentic_platform/registry.py",
             "Validated, immutable, versioned definitions with one active version per agent, seeded with single, team "
             "and remediator; single and team advertise <code>incident-investigation</code>. Proved with a throwaway "
             "script: the Lesson 08 tests cannot import yet.",
             "an unknown field, an unknown tool and a rewrite refused, the active version refused for retiring and a "
             "retired one for activating; still 31 passed with the Lesson 08 file ignored."),
            ("Build step 2", "Pinned remote agents", "agentic_platform/registry.py · agent_runtime/a2a_client.py",
             "Pins a remote agent by its card's SHA-256, finds agents by skill, and makes the A2A client compare the "
             "card with its pin before every call, against your Session 07 specialist running on the mock.",
             "<code>runbooks</code> discovered on the pinned specialist; a changed card refused at registration and at "
             "call time; still 31 passed with the Lesson 08 file ignored."),
            ("Build step 3", "The platform core and the run API", "new · agentic_platform/platform.py · agentic_platform/api.py",
             "Resolves the requested or active definition, records it in the queued run, claims a lease and runs it, "
             "behind the shell's routes; another tenant's run is not found, a stale action key is a conflict. A team "
             "run sends its runbooks work to a pinned specialist when one is configured. Verify raises <code>LESSON</code>.",
             "single and team completing with version 1 and its hash, the team with two child runs; <b>36 passed, 1 "
             "failed</b>: the demonstration waits for <code>LESSON = 8</code>."),
            ("Build step 4", "The console", "agentic_platform/console/ · Registry, Approvals, Runs",
             "Adds Registry and Approvals views and extends Runs with the agent choice, cancellation and child runs, "
             "every value rendered as text under the same strict Content-Security-Policy; operator controls only for "
             "operators, with the API still enforcing them.",
             "the console's response headers and a clean scan for HTML sinks; still <b>36 passed, 1 failed</b> and "
             "<code>LESSON</code> 7."),
            ("Learner exercise", "Three identities and a new version", "the console in your browser · a throwaway script",
             "Starts the platform on loopback with a temporary database; you use the console as demo-astro, "
             "demo-locomotive and demo-operator and decide the remediator's action yourself, then the agent registers "
             "single version 2, you activate it, and version 1 is retired.",
             "both configurations complete, no Astro runs for Locomotive, the remediator waiting for your decision, the "
             "rewrite and the retired version refused, and the older run still recording version 1 and its hash."),
            ("Verify the checkpoint", "Verify and push", "LESSON = 8 · commit · push",
             "Runs the full suite and the Session 08 demo unchanged on the offline mock, raises the checkpoint to 8 "
             "only if the capability is there, and pushes your work. This is the evidence, not the agent's summary.",
             "<b>37 passed</b>, <code>LESSON = 8</code>, a Lesson 08 entry in <code>AGENTS.md</code> and your work on "
             "gitlab.ciklum.net."),
            ("Review the result", "Review", "no changes",
             "Walks through what you built against the completion criteria and points out the design choices the "
             "checks do not force.",
             "A review you can discuss in the next session."),
        ],
        "recover": [
            ("Recover when the console loads but stays blank", "When the browser blocks a script under the console's policy."),
            ("Recover when submitting a run returns 400", "When the registry refuses the agent or version you asked for."),
            ("Recover when the team run fails with agent_card_changed", "When the specialist's card no longer matches its pin."),
            ("Recover when tests fail intermittently after adding an endpoint", "When a synchronous handler shares the database with the workers."),
        ],
        "next": "Session 09: MCP tool gateway and policy",
    },
}


def prompts_for(n):
    text = PROMPTS.read_text(encoding="utf-8")
    section = re.split(rf"^## {n:02d}\. .*$", text, flags=re.M)[1]
    section = re.split(r"^## \d\d\. ", section, flags=re.M)[0]
    return {m.group(1).strip(): m.group(2).strip()
            for m in re.finditer(r"^### (.+?)\n\n> (.+?)$", section, re.M)}


def band(pid, label, files, goal, prompt, expect=None, fold=False):
    block = f'<div class="prompt" id="{pid}-text"><span class="pfx">PROMPT ▸ </span>{html.escape(prompt, quote=False)}</div>'
    if fold:  # collapsed by default, with the expected result; the copy button outside still copies the prompt
        if expect:
            block += f'<div class="expect"><span class="pfx">EXPECT ▸ </span>{expect}</div>'
            expect = None
        block = ('<details class="fold"><summary><span class="show">Show prompt</span>'
                 f'<span class="hide">Hide prompt</span></summary>{block}</details>')
    parts = [f'  <div class="terminal" id="{pid}">',
             f'    <div class="bar"><span class="switch">{label}</span><span class="file">{files}</span></div>',
             '    <div class="body">',
             f'      <p class="goal">{goal}</p>',
             f'      {block}',
             f'      <div><button class="copy" type="button" data-copy="{pid}-text">Copy prompt</button></div>']
    if expect:
        parts.append(f'      <p class="check">Expect: {expect}</p>')
    parts += ['    </div>', '  </div>']
    return "\n".join(parts)


def build(n):
    cfg, nn = SESSIONS[n], f"{n:02d}"
    prompts = prompts_for(n)
    full = (HERE / cfg["full_page"]).read_text(encoding="utf-8")
    head = full.split("</style>", 1)[0] + "</style>"
    head = re.sub(r"<title>.*?</title>", f"<title>Session {nn} Prompts</title>", head, count=1)
    script = "<script>" + full.split("<script>", 1)[1]
    brand = re.search(r'<svg class="brand".*?</svg>', full, re.S).group(0)  # the Ciklum logo, inline

    route = []
    for i, step in enumerate(cfg["steps"]):
        route.append(f'<a href="#s{i}">{step[1]}</a>')
    bands = []
    for i, (heading, title, files, goal, expect) in enumerate(cfg["steps"]):
        label = f"Prompt {i + 1} of {len(cfg['steps'])} · {title}"
        bands.append(band(f"s{i}", label, files, goal, prompts[heading], expect, cfg.get("fold", False)))
    recover = []
    for j, (heading, when) in enumerate(cfg["recover"]):
        symptom = re.search(r"The symptom is: (.+?)\. Diagnostic", prompts[heading])
        title = symptom.group(1) if symptom else heading.removeprefix("Recover when ").capitalize()
        recover.append(band(f"r{j}", f"Recover · {html.escape(title)}", "only when you hit it", when, prompts[heading],
                            fold=cfg.get("fold", False)))
    used = {s[0] for s in cfg["steps"]} | {r[0] for r in cfg["recover"]}
    missing = set(prompts) - used
    assert not missing, f"prompts not on the page: {missing}"

    outcomes = "\n".join(f"      <div><b>{t}</b>{d}</div>" for t, d in cfg["outcomes"])
    facts = "".join(f"<span>{f}</span>" for f in cfg["facts"])
    body = f"""
<div class="view" role="group" aria-label="View">
  <button type="button" data-view="read" aria-pressed="true">Read</button>
  <button type="button" data-view="present" aria-pressed="false">Present</button>
</div>

<main>

<header class="hero" id="start">
  <p class="course">{brand}<span aria-hidden="true">·</span><span>Innovate</span><span aria-hidden="true">·</span><span>2026</span><span aria-hidden="true">·</span><span>Session {nn} of 12 · just the prompts</span></p>
  <h1>{cfg["title"]}<span class="sub">Every prompt for this session, in order, with what each one adds to your platform</span></h1>
  <p class="lede">{cfg["goal"]}</p>
  <div class="facts">{facts}</div>
</header>

<section class="ch" id="goal">
  <p class="eyebrow"><span>The build goal</span></p>
  <h2>What these prompts build</h2>
  <div class="stack">
    <div class="criteria">
{outcomes}
    </div>
    <nav class="route" id="route" aria-label="Prompt route">
      {'<span class="arr" aria-hidden="true">→</span>'.join(route)}
    </nav>
    <p class="muted">A coding agent saying "done" is not evidence: after each prompt, look at the change and at the check output before you paste the next one. The explanations, diagrams and code are on the <a href="{SITE}/lesson-{nn}/">full Session {nn} page</a>.</p>
  </div>
</section>

<section class="ch" id="prompts">
  <p class="eyebrow"><span>The prompts</span></p>
  <h2>Paste them in this order</h2>
{chr(10).join(bands)}
</section>

<section class="ch" id="recover">
  <p class="eyebrow"><span>When something breaks</span></p>
  <h2>Recovery prompts</h2>
  <p class="lede">Use one only when you see its symptom. Each asks your agent to reproduce the problem, make the smallest fix and rerun the checks.</p>
{chr(10).join(recover)}
</section>

<footer>
  <p>Full session page: <a href="{SITE}/lesson-{nn}/">{SITE.removeprefix("https://")}/lesson-{nn}/</a> · kit: <code>learner-kit/lessons/{nn}</code> · all prompts: <a href="{COURSE}/blob/main/L3%202026%20Agentic%20Platform%20Instructor%20Materials/incident-platform/LEARNER_PROMPTS.md">LEARNER_PROMPTS.md</a></p>
  <p>Next: {cfg["next"]}.</p>
</footer>
</main>
"""
    page = head + "\n" + body + "\n" + script
    (HERE / f"{nn}-just-prompts.html").write_text(page, encoding="utf-8")
    out = REPO / "docs" / f"lesson-{nn}-just-prompts" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(wrap(page), encoding="utf-8")
    print(f"wrote {nn}-just-prompts.html and {out.relative_to(REPO)}")


if __name__ == "__main__":
    for arg in sys.argv[1:] or ["1"]:
        build(int(arg))
