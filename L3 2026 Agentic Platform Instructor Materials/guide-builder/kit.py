"""Build the public learner kit from the reference checkpoints.

Learners do not clone the reference. They start from the kit's starter project, copy each
lesson's given files and check pack into their own project, and build the rest themselves.

    uv run python kit.py            # regenerate learner-kit/ at the repository root from the lesson tags
    uv run python kit.py --verify   # also run every lesson's checks against its reference tag

For lesson N the kit holds:
  given/   data and deterministic test doubles that every learner must use unchanged, so
           everyone gets the same results (whole files, or one definition to paste in)
  checks/  the lesson's lab and the cumulative tests at lesson-N, copied unchanged
Plus README.md with the interfaces the checks import from the learner's code.
"""

import argparse
import ast
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from guidelib import HERE as REPO, MATERIALS, tag_name

KIT = MATERIALS.parent / "learner-kit"
KIT_URL = "https://github.com/maxvpavlov/ciklum-innovate-l3-2026/tree/main/learner-kit"

# What is given rather than built: synthetic data, deterministic model doubles, the local service
# launcher, and the platform shell (run API and console) that learners extend from Session 08.
# (path, definition, last lesson it is given in) with definition None for a whole file.
SHELL = ["agentic_platform/__init__.py", "agentic_platform/api.py", "agentic_platform/console/app.js",
         "agentic_platform/console/console.css",
         "agentic_platform/console/index.html", "agentic_platform/console/views/index.js",
         "agentic_platform/console/views/overview.js", "agentic_platform/console/views/runs.js"]
GIVEN = [
    ("course/fixtures.py", None, 12),
    ("agent_runtime/providers.py", "MockProvider", 12),
    ("agent_runtime/evaluate.py", "CASES", 12),
    ("agent_runtime/supervisor.py", "SupervisorProvider", 12),
    ("course/local_service.py", None, 12),
    ("agent_runtime/tuning.py", "EfficientMockProvider", 12),
    ("agentic_platform/blueprint.py", None, 12),
    ("agentic_platform/console/views/tools.js", None, 12),
] + [(path, None, 7) for path in SHELL]
STARTER_FILES = [".gitignore", "pyproject.toml", "uv.lock", "incident/__init__.py",
                 "incident/lab.py", "incident/labs/__init__.py", "tests/test_setup.py"]
PACKAGES = {"agent_runtime", "agentic_platform", "course", "incident"}
# Lessons 00 and 01 keep everything in one incident/ package; the first Lesson 02 prompt moves the
# project to agent_runtime/, agentic_platform/ and course/. GIVEN uses the new paths; at() maps them back.
OLD_LAYOUT_UNTIL = 1
OLD_NAMES = [("course/__init__.py", "incident/__init__.py"), ("course/labs/", "incident/labs/"),
             ("course.lab ", "incident.lab "), ("from your packages", "from your `incident` package")]
TEST_COUNTS = [1, 7, 12, 17, 19, 21, 29, 31, 37, 41, 47, 52, 55]


# The learner's briefing for coding agents. It starts in Lesson 02 (the move-and-start prompt adds it
# and fills in the Lesson 01 entry); every Prepare prompt from Lesson 03 reads it and every Verify
# prompt from Lesson 02 adds one progress entry. It lives outside given/, which "Add the check pack"
# copies wholesale, so a learner's filled-in log is never overwritten.
AGENTS_TEMPLATE = """# AGENTS.md

Briefing for any coding agent working in this project. Read it at the start of every session and
follow it; the prompt for the current lesson says what to do next.

## What this project is

My incident-investigation agent platform for the course *Building Agentic Platforms* (Ciklum
Innovate, L3 2026), built one lesson at a time from the course kit. All data are synthetic, and the
model is an offline, deterministic mock unless I say otherwise.

- Course kit (read-only): `~/agentic-course/course/learner-kit`. Each `lessons/NN/README.md` lists
  that lesson's given files, its checks and the interfaces the checks import.
- My repository: the `origin` remote, in my course group on gitlab.ciklum.net. Push there when a
  lesson is verified.

## Layout

| Folder | What it holds |
|---|---|
| `agent_runtime/` | The agent runtime I build: the loop, model providers, tools and the MCP bridge, and later context, durable runs, evaluation, the supervisor and A2A. |
| `agentic_platform/` | The platform: the run API and console, given in Lesson 02 and unchanged until Lesson 08; then the registry, tool gateway, identity and operations I build. |
| `course/` | Course scaffolding: `LESSON` in `__init__.py` (the checkpoint marker), the lab runner, the lesson demos in `labs/` and the given data. |
| `tests/` | The checks, one file per lesson. |

## Rules

- The checks (`tests/`, `course/labs/`) and the given files come from the course kit unchanged.
  Never edit them to get a pass, and never change an expected outcome.
- Build from the kit and my own code. The course repository also holds a finished reference
  implementation: do not read, copy or search it.
- Use the offline mock model. Never call a paid or remote model unless I ask for it.
- Python 3.12 with uv, using the pinned lock file. Run the tests with `uv run python -m pytest -q`,
  not bare `pytest`.
- A completion message is not evidence. Show the change and the test output, and say plainly what
  was not run or did not pass.
- Raise `LESSON` in `course/__init__.py` only when that lesson's checks pass.
- Do not ask me to run terminal commands.

## Running it

- Tests: `uv run python -m pytest -q`
- A lesson's demo: `uv run python -m course.lab N`, for N up to `LESSON`
- Platform and console: `uv run uvicorn agentic_platform.api:app --port 8000` on loopback, console at
  `http://127.0.0.1:8000/console/`; sign in as `demo-astro`, `demo-operator` or `demo-locomotive`.
  When I ask for it, keep it running in the background and tell me how to stop it.

## Progress log

One entry per verified lesson, added by the Verify prompt. Facts only: the checkpoint, the test
result actually observed, and what the lesson added, named as in that lesson's check-pack README.

- Lesson 01: LESSON = 1, 7 passed. <what Lesson 01 added: the run contract and run_agent in agent_runtime/core.py, the providers in agent_runtime/providers.py>
"""


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, check=True).stdout


def at(n, path):
    """Where a (new-layout) path lives at lesson n."""
    if n > OLD_LAYOUT_UNTIL:
        return path
    if path == "course/__init__.py":
        return "incident/__init__.py"
    top, _, rest = path.partition("/")
    return f"incident/{rest}" if top in ("agent_runtime", "course") else path


def show(n, path):
    try:
        return git("show", f"{tag_name(n)}:{path}")
    except subprocess.CalledProcessError:
        return None


def ls(n, prefix):
    return [p for p in git("ls-tree", "-r", "--full-tree", "--name-only", tag_name(n), "--", at(n, prefix)).split()
            if p.endswith(".py")]


def definition(source, name):
    """Source text of a top-level class, function or assignment, decorators included."""
    tree = ast.parse(source)
    for node in tree.body:
        names = [node.name] if hasattr(node, "name") else \
            [t.id for t in getattr(node, "targets", []) if isinstance(t, ast.Name)]
        if name in names:
            start = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
            return "\n".join(source.splitlines()[start - 1:node.end_lineno]) + "\n"
    return None


def given_text(n, path, name):
    source = show(n, at(n, path))
    if source is None:
        return None
    return source if name is None else definition(source, name)


def given_for(n):
    """Given items that first appear, or change, at lesson n."""
    items = []
    for path, name, until in GIVEN:
        if n > until:
            continue
        now, before = given_text(n, path, name), given_text(n - 1, path, name) if n > 1 else None
        if now is not None and now != before:
            items.append((path, name, now, before is not None))
    return items


def interfaces(n, given_names):
    """{module: [names]} that lesson n's checks import from the learner's packages."""
    found = {}
    for path in ls(n, "tests") + ls(n, "course/labs"):
        for node in ast.walk(ast.parse(show(n, path))):
            if isinstance(node, ast.ImportFrom) and node.module and node.module.split(".")[0] in PACKAGES:
                if node.module.startswith(("course.labs", "incident.labs")):
                    continue
                for alias in node.names:
                    if (node.module, alias.name) not in given_names:
                        found.setdefault(node.module, set()).add(alias.name)
            # An app the checks start as a service, named as "module:attribute" (for uvicorn), is an
            # interface too: Lesson 07's lab launches agent_runtime.a2a_service:app without importing it.
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                match = re.fullmatch(r"([A-Za-z_][\w.]*):([A-Za-z_]\w*)", node.value)
                if match and match.group(1).split(".")[0] in PACKAGES and match.group(1) != "course" \
                        and (match.group(1), match.group(2)) not in given_names:
                    found.setdefault(match.group(1), set()).add(match.group(2))
    return {m: sorted(v) for m, v in sorted(found.items())}


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def build_starter():
    out = KIT / "starter"
    for f in STARTER_FILES:
        write(out / f, show(0, f))
    write(out / "README.md", "\n".join([
        "# Incident platform: your project",
        "",
        "This is the starting point for your own agentic platform in the course *Building Agentic",
        "Platforms*. Your coding agent copies it into a new repository in your course GitLab group on",
        "gitlab.ciklum.net, and every session adds to it.",
        "",
        "The default model is an offline, deterministic mock, so the checks need no API keys and",
        "everyone sees the same results. Its usage figures are teaching measurements, not costs.",
        "",
        "Each lesson's given files and checks are in the learner kit of the course repository:",
        KIT_URL,
        "",
    ]))


def build_lesson(n, known_given):
    nn = f"{n:02d}"
    out = KIT / "lessons" / nn
    items = given_for(n)
    for path, name, text, changed in items:
        if name is None:
            write(out / "given" / at(n, path), text)
        else:
            header = (f"# Given for Lesson {nn}. Paste this definition unchanged into {at(n, path)}"
                      f"{', replacing the earlier version' if changed else ''}.\n"
                      "# Keep or add the imports it needs in that file.\n\n")
            write(out / "given" / f"{name}.py", header + text)
        if path.endswith(".py"):
            until = next(u for p, d, u in GIVEN if p == path and d == name)
            for module in {path, at(0, path)}:  # checks before and after the move import different names
                known_given.add((module[:-3].replace("/", "."), name or "*", until))
    for path in ls(n, "tests") + ls(n, "course/labs"):
        write(out / "checks" / path, show(n, path))

    current = {(m, d) for m, d, until in known_given if n <= until}
    given_names = current
    whole = {m for m, d in current if d == "*"}
    contract = {m: names for m, names in interfaces(n, given_names).items() if m not in whole}
    if n == OLD_LAYOUT_UNTIL + 1:
        write(out / "AGENTS.template.md", AGENTS_TEMPLATE)
    lines = [f"# Lesson {nn} check pack", ""]
    if n == OLD_LAYOUT_UNTIL + 1:
        lines += ["## First: move to the course layout and start the platform", "",
                  "Before the check pack, move your Lesson 01 project out of `incident/`: the runtime",
                  "(`core.py`, `providers.py`) into `agent_runtime/`, and `__init__.py` (with your `LESSON`),",
                  "`lab.py` and `fixtures.py` into `course/`. Take `tests/test_setup.py`, `tests/test_lesson01.py`",
                  "and `course/labs/` (`__init__.py`, `l01.py`) from `checks/` rather than editing them, and",
                  "update the imports in your own modules. The suite must still report 7 passed.", "",
                  "Then copy everything under `given/agentic_platform/` into a top-level `agentic_platform/`",
                  "folder: that folder is the platform, and the agent runtime you build stays in",
                  "`agent_runtime/`. Start it on loopback with the offline mock provider and sign in as",
                  "`demo-astro`. The platform map shows checkpoint lesson-01, INC-001 completes with cited",
                  "evidence, and the Tools view says the tool boundary is not built yet: this lesson builds it.", "",
                  "Finally add `AGENTS.template.md` from this folder to your project root as `AGENTS.md`, the",
                  "briefing every later coding-agent session reads first, and fill in its Lesson 01 entry from",
                  "your checkpoint and test result. If your coding agent reads a different file (Claude Code reads",
                  "`CLAUDE.md`), add that file with a line pointing to `AGENTS.md`. From now on each Verify prompt",
                  "adds one entry to its progress log.", ""]
    if items:
        lines += ["## Given files", "",
                  *(["Copy these into your project unchanged. They are data, test doubles and the platform",
                     "shell (run API and console) that everyone shares, so results are comparable; they are",
                     "not what this lesson teaches."]
                    if any(str(path).startswith("agentic_platform") for path, *_ in items) else
                    ["Copy these into your project as described. They are data and test doubles that everyone",
                     "shares, so results are comparable; they are not what this lesson teaches."]),
                  ""]
        if n == OLD_LAYOUT_UNTIL + 1:
            lines += ["The `agentic_platform/` files below are the platform shell you copied in the first step;",
                      "leave them unchanged.", ""]
        for path, name, _, changed in items:
            path = at(n, path)
            if name is None:
                lines.append(f"- `given/{path}`: copy to `{path}`.")
            else:
                if changed:
                    lines.append(f"- `given/{name}.py`: replace `{name}` in `{path}` with this version.")
                else:
                    lines.append(f"- `given/{name}.py`: add `{name}` to `{path}` in the build step that creates that file.")
        lines.append("")
    if not items:
        lines += ["This lesson has no given files: copy `checks/` only.", ""]
    if n == 8:
        lines += ["## The platform is yours from here", "",
                  "The platform shell in `agentic_platform/` is no longer given: from this lesson you extend",
                  "it with the registry and durable runs behind the same routes. Keep the shell's routes",
                  "and responses; the two shell tests in `tests/test_lesson02.py` still check them.", ""]
    lines += ["## Checks", "",
              "Copy `checks/` into your project root unchanged: it holds this lesson's demo in",
              "`course/labs/` and the tests for this lesson and every earlier one in `tests/`.",
              "This lesson's tests fail until you have built the capability; at first its test file may",
              "fail to import, because the modules it needs do not exist yet. Never edit the tests to",
              "make them pass.", "",
              *(["Use this lesson's folder and your own code. The folders of later lessons test what you have",
                 "not built yet: do not read them for hints.", ""] if n < 12 else []),
              f"When everything is built, set `LESSON = {n}` in `course/__init__.py`. The full",
              f"suite should then report **{TEST_COUNTS[n]} passed**, and `python -m course.lab {n}`",
              "prints the lesson's demo result.", "",
              "## Completion criteria", "",
              "The Verify prompt checks your work against these, as well as the passing count:", ""]
    criteria = json.loads((Path(__file__).parent / "specs" / f"{n:02d}.json").read_text())["completion_criteria"]
    lines += [f"- {c}" for c in criteria] + ["",
              "## Interfaces your code must provide", "",
              "The checks import these names from your packages. Read the tests to see",
              "how each one is called and what it must return.", ""]
    lines += [f"- `{m}`: " + ", ".join(f"`{x}`" for x in names) for m, names in contract.items()]
    if n == OLD_LAYOUT_UNTIL + 1:
        lines += ["", "The given platform shell (`agentic_platform/api.py`) also uses `agent_runtime.tools`:",
                  "", "- `ToolExecutor()` with no arguments, so every parameter needs a default (an in-memory",
                  "  database and the Session 01 readers);",
                  "- `ToolExecutor.schemas`, every tool the executor knows, including `mock_remediate`; the",
                  "  Tools view lists it, and a shell test checks it.", "",
                  "Along the way: this lesson's test file cannot import until `agent_runtime.tools` provides",
                  "`action_key` (build step 2), the MCP test passes only after build step 4, and",
                  "`python -m course.lab 2` runs only once `LESSON = 2`. Until then the console's Overview",
                  "shows checkpoint lesson-01."]
    if n == 3:
        lines += ["", "The checks also call these, beyond the imported names:", "",
                  "- `run_agent(..., select_messages=...)`: the selection the next model request gets, while",
                  "  the run keeps its full history; `run_agent` calls it with the messages alone, so",
                  "  `select_context(messages, max_chars=6000)` needs a default allowance, and a system prompt",
                  "  and task that cannot fit raise `ValueError`;",
                  "- `Reply.model` and `Reply.host` (default `mock` and `offline`), recorded with `elapsed_ms` in",
                  "  every model event; a request that fails still records a model event with its `error` code;",
                  "- `HTTPProvider(kind, model, key, ..., transport=..., reasoning_effort=...)` and its failure codes",
                  "  `provider_rate_limited`, `provider_unavailable`, `provider_http_<status>`, `provider_timeout`",
                  "  and `provider_tool_call_invalid`, plus `invalid_final_answer` for a reply with no JSON object.", "",
                  "Along the way: this lesson's test file cannot import until `agent_runtime.context` provides",
                  "every name above (build step 3), and its two real-model tests pass only after the hardening",
                  "prompt."]
    if n == 4:
        lines += ["", "The checks also rely on these, beyond the imported names:", "",
                  "- `CASES` (given): the five cases, pasted into `agent_runtime/evaluate.py` unchanged;",
                  "- `evaluate(factory=MockProvider, trials=..., split=\"all\", judge=None)`, called by the checks with only",
                  "  `trials` and `split`, returning a report with `dataset_sha256`, `success_rate` and `rows`, one per case and trial, each with its",
                  "  `split`; `factory()` is called for a fresh provider before each case in each trial, and a given",
                  "  `judge(case, run)` is awaited after each run (the live evaluation prompt uses both);",
                  "- `grade(run, case)`, returning a dict whose `outcome`, `evidence` and `tool_policy` are booleans;",
                  "- `judge_agreement(human_labels, judge_labels)`, returning `agreement` and `review_indices`.", "",
                  "Optional and not checked: `model_judge(provider, case, run)`, returning",
                  "`{\"pass\": true or false, \"reason\": ...}` and raising `invalid_judge_verdict` for any other reply.", "",
                  "Along the way: this lesson's test file cannot import until `agent_runtime.evaluate` provides",
                  "`evaluate`, `grade` and `judge_agreement`, so it imports only after build step 4."]
    if n == 5:
        lines += ["", "The checks also rely on these, beyond the imported names:", "",
                  "- `run_agent(..., initial=..., checkpoint=...)`: tool calls are recorded in `run.pending` and",
                  "  `checkpoint(run)` is called before they are dispatched; when `execute` raises `ApprovalRequired`",
                  "  the run stops with status `waiting_approval`, keeps the call pending and is saved; and",
                  "  `initial=run` continues a stored run by dispatching its pending calls before the next model call;",
                  "- `Run.snapshot()`, a JSON-serialisable dict from which `Run(**snapshot)` rebuilds the run once",
                  "  its `context` dict is turned back into a `Context`;",
                  "- `RunStore(path)` with `save(run)` (passed as `checkpoint`), `load(tenant, run_id)` raising",
                  "  `KeyError` (`run_not_found`) for a run another tenant owns, and",
                  "  `decide(tenant, run_id, decision=\"approve\", ttl=300)` returning the pending call's `key`, `name`,",
                  "  `args` and `decision`; it accepts only `approve` or `deny` and refuses a run that is not",
                  "  `waiting_approval` with a pending call; `deny` makes the run `denied`, and a negative `ttl` stores",
                  "  an approval that has already expired;",
                  "- `resume_run(store, tenant, run_id, provider, tools)`: a completed run is returned unchanged, a",
                  "  denied or cancelled one raises `PermissionError`, and otherwise the run continues in the same",
                  "  `run_agent` with only the approvals still valid, so an expired one leaves it `waiting_approval`;",
                  "  whether a `failed` run may resume is your choice, so explain the one you make;",
                  "- `ToolExecutor(path)` on the same database file as the store, with `tools.available(context)`",
                  "  and the `db` connection in which the demo counts rows of `effects`.", "",
                  "Along the way: this lesson's test file and demo cannot import until `agent_runtime.durable`",
                  "provides `RunStore` and `resume_run`, which stops the whole test run; until build step 1 adds",
                  "them (`resume_run` as a placeholder), run the earlier tests with `--ignore tests/test_lesson05.py`",
                  "(19 pass). After build step 1 both new checks import but fail at `store.decide`",
                  "(`AttributeError`) until build step 2 adds it, then with `NotImplementedError` from the",
                  "placeholder `resume_run` until build step 3; then both pass. After a crash right after a write the",
                  "stored status can still read `waiting_approval`: the effects ledger, not the status, is the evidence."]
    if n == 6:
        lines += ["", "The checks also rely on these, beyond the imported names:", "",
                  "- `run_agent(..., execute_batch=None)`: when given, the loop hands all pending calls to",
                  "  `execute_batch(pending, context)` at once, which returns a result per tool-call ID; without it the",
                  "  loop behaves as before;",
                  "- `Supervisor(worker_factory=MockProvider, budget=None)` with `children` (the child runs, in start",
                  "  order), `budget`, `delegate(name, args, parent)` and",
                  "  `investigate(task=\"Investigate INC-001 payments latency\", context=None, provider=None, parallel=False)`,",
                  "  which runs the supervisor with the given `SupervisorProvider` unless a provider is passed, and uses",
                  "  the batch hook only when `parallel` is true;",
                  "- `delegate` returns the child's answer as `data` with `ok`, `child_run_id`, `task_id`, `status` and",
                  "  `error`, or `{\"ok\": false, \"error\": ...}` with `invalid_delegation`, `task_id_conflict`,",
                  "  `child_privilege_escalation` or `delegation_budget`; a child gets a new run ID, the parent's run ID",
                  "  as `parent_id`, its role name as `role`, only its role's tool (`logs`: `log_lookup`, `runbooks`:",
                  "  `runbook_search`) and no approvals, and never the `delegate` tool; each started child counts once",
                  "  in `budget.spawned`, and reusing an identical contract starts no child and does not count;",
                  "- `SharedBudget(remaining=5000, max_agents=2, max_depth=1)` with `spawned`, `spent`,",
                  "  `reserve(tokens, depth)` and `settle(reserved, used)`. Reserve enough for a child's whole run:",
                  "  the loop's token guard counts the request plus `max_output_tokens` (500) before every model call,",
                  "  so a child on the mock needs about 1,500 (it then settles to 55); a smaller reservation fails",
                  "  every child with `token_budget`;",
                  "- `WorkItem(id, payload, depends_on=())` and `schedule(items, runner, concurrency=2, deadline=5)`,",
                  "  returning `status` (`completed` or `partial`) and `results` by item ID, each with a `status` of",
                  "  `completed`, `failed` (the runner raised or returned `ok: false`), `blocked` (a predecessor did not",
                  "  complete) or `cancelled` (unfinished or not started at the deadline); a cycle raises `ValueError`",
                  "  (`dependency_cycle`) before any work starts;",
                  "- `Envelope(correlation_id, task_id, artifact_id, version, body)`; `accept_reply(request, reply)`",
                  "  returns the reply's `body` and raises `ValueError` for another request's reply or a version other",
                  "  than the next one; `bounded_review(artifact, producer, reviewer, max_rounds=2)` returns `status`",
                  "  (`accepted` or `escalated`), the final `artifact`, the `rounds` used and every review;",
                  "- `MockProvider(latency=...)`, given since Lesson 04, which the demo uses to compare sequential and",
                  "  parallel runs.", "",
                  "Along the way: this lesson's test file imports `Envelope`, `WorkItem`, `accept_reply`,",
                  "`bounded_review` and `schedule` from `agent_runtime.coordination`, so it cannot import until build",
                  "step 4 completes that module. Until then run the earlier tests with",
                  "`--ignore tests/test_lesson06.py` (21 pass), and prove each step with a throwaway script outside",
                  "`tests/`."]
    if n == 7:
        lines += ["", "The checks also rely on these, beyond the imported names:", "",
                  "- `app` in `agent_runtime/a2a_service.py`: the demo starts it with the given `course/local_service.py`",
                  "  as a separate uvicorn process on a free loopback port, with `A2A_BASE_URL` set to that address and",
                  "  `MODEL_PROVIDER=mock`. It serves the Agent Card at `/.well-known/agent-card.json` without a",
                  "  credential (the launcher polls it until it answers 200) and the A2A JSON-RPC endpoint at `/a2a`,",
                  "  which answers a request without the bearer credential, even an empty `{}`, with HTTP 401. The card",
                  "  advertises a skill with the ID `runbooks`: no check reads it yet, but from Lesson 08 the platform",
                  "  finds the specialist by that skill;",
                  "- `RemoteSpecialist(url)` with `await investigate(task, context)`: for a context whose tenant is not",
                  "  `astro` it raises `PermissionError` with `tenant_mismatch` in its message before any request;",
                  "  otherwise it returns a dict with the remote `answer` and `events`, the streamed events (at least",
                  "  three); for INC-001 the answer's `cause` is `connection_pool_exhaustion`;",
                  "- `cancel_slow_task(url)`: starts a deliberately slow task, cancels it by its task ID and returns",
                  "  the final state's name, `TASK_STATE_CANCELED`. It takes no caller context, so keep it callable",
                  "  with the URL alone; the service accepts a cancel by task ID from anyone who holds the credential;",
                  "- the demo passes no credential to `RemoteSpecialist` or `cancel_slow_task`, so both use the",
                  "  service's local teaching credential by default.", "",
                  "Your choice, and not checked: the codes for a card without the skill, for a card that cannot be",
                  "fetched and for a stream that ends without completion, the artifact's name and the body of the 401",
                  "response. Give each failure a name of its own.", "",
                  "Asked for by build steps 3 and 4, and not checked: a card that cannot be fetched or read raises",
                  "your named error before any task is sent; a stream that stops before a terminal state, whether it",
                  "ends early, times out or loses its connection, raises your named error with the remote task ID,",
                  "never an answer or the HTTP library's own exception; and any call that takes a caller's context,",
                  "cancellation included, checks its tenant as `investigate` does. No check covers these, so all the",
                  "checks pass without them; read your adapter for them. Run the specialist on the offline mock",
                  "provider: the Groq key belongs to the platform process only.", "",
                  "Along the way: this lesson's test file imports from the start, but both its checks fail until",
                  "`agent_runtime/a2a_client.py` exists (29 passed, 2 failed). The tenant check passes after build",
                  "step 3 (30 passed) and the demonstration after build step 4 (31 passed). The tests call the",
                  "demonstration directly; `python -m course.lab 7` runs only once the Verify prompt has set",
                  "`LESSON = 7`."]
    if n == 8:
        lines += ["", "The checks also rely on these, beyond the imported names:", "",
                  "- `Platform(path)` on one SQLite file, with `registry`, `store`,",
                  "  `submit(tenant, role, incident_id, agent=\"single\", version=None)`, returning the run ID, and",
                  "  `await wait(tenant, run_id)`, returning the finished run with its `status`. `create_app(platform)`",
                  "  serves the platform it is given, and `create_app()` with no arguments builds one on the file named",
                  "  by `PLATFORM_DB` (the Lesson 02 shell tests set it);",
                  "- the platform seeds `single`, `team` and `remediator` at version 1. `single` and `team` advertise",
                  "  the skill `incident-investigation` and the `remediator` does not, so",
                  "  `discover(\"incident-investigation\")` returns exactly those two; no local agent advertises",
                  "  `runbooks`;",
                  "- `registry.register(name, version, spec)` raises `ValueError` with `invalid_definition` for an",
                  "  unknown field (such as `api_key`), `unknown_tool` for a tool the platform does not know (such as",
                  "  `shell_exec`), and a message containing `immutable` for different content under an existing",
                  "  version. Two details follow from how the checks call it: the definition schema must not list",
                  "  the tool names itself (an `enum` on `allowed` would answer `invalid_definition` where the check",
                  "  expects `unknown_tool`), and the check rewrites `single` version 1 with `context_chars` 4000 and",
                  "  registers version 2 with 4500, so the schema must accept both and the seeded value must be",
                  "  another (registering identical content again is not a change);",
                  "  `get(name, version=None)` returns a dict with `version` and `spec`, for the active",
                  "  version when none is given; `agents()` lists every version with its `name` and `version`;",
                  "  `activate(name, version)` raises `retired_version` for a retired version, `retire(name, version)`",
                  "  raises `active_version` for the active one, and `submit` raises `retired_version` too;",
                  "- `registry.register_remote(name, url, card)` pins a card given as a dict and raises",
                  "  `agent_card_changed` when the same name comes back with a different card; `discover(skill)`",
                  "  returns a list of dicts with each agent's `name`, local and remote agents together;",
                  "- `store.claim(tenant, run_id, owner)`: a second owner's claim raises `ValueError` with",
                  "  `already_owned` in its message;",
                  "- the API: `POST /runs` with `incident_id` and an optional `agent` (default `single`) and `version`",
                  "  answers 202 with the run's `id`; `GET /runs` answers 401 without a credential and lists only the",
                  "  caller's tenant's runs, each with its `id`; `GET /runs/{id}` returns `status`, `configuration`",
                  "  with the recorded `version`, `children` (two for a team run), `approved` and, while the run waits,",
                  "  `proposal` with its `key`, and 404 for another tenant's run; `POST /runs/{id}/decision` with",
                  "  `{\"key\": ...}` answers 409 for a key that is not the current proposal's and 200 for the current",
                  "  one, after which `approved` is true; `POST /runs/{id}/resume` lets the run finish `completed`;",
                  "  `POST /registry/agents/{name}/activate` with `{\"version\": ...}` answers 403 to an analyst;",
                  "  `GET /registry` returns `{\"agents\": [...]}`; `GET /platform` returns the blueprint's `components`;",
                  "- a `remediator` run submitted by `demo-operator` on the mock stops at `waiting_approval` with a",
                  "  pending `mock_remediate` call, so something must propose one: the Lesson 05 demonstration in",
                  "  `course/labs/l05.py` has a provider that does;",
                  "- `/console/` keeps the shell's Content-Security-Policy, including `script-src 'self'` and",
                  "  `frame-ancestors 'none'`, and no script under `agentic_platform/console/` contains `innerHTML`,",
                  "  `outerHTML`, `insertAdjacentHTML`, `eval(`, `http://` or `https://`, not even in a comment;",
                  "- every route handler is `async def`.", "",
                  "Asked for by the build steps, and not checked: the pin compared again at call time, a team run",
                  "sending its runbooks work to a pinned remote specialist, cancelling a run, and the Registry,",
                  "Approvals and Runs views. Read your code and open the console for them. Run the specialist on",
                  "the offline mock provider: the Groq key belongs to the platform process only.", "",
                  "Along the way: this lesson's test file imports `agentic_platform.platform`, so the whole test run",
                  "stops at collection until build step 3 creates it. Until then run the earlier tests with",
                  "`--ignore tests/test_lesson08.py` (31 pass) and prove build steps 1 and 2 with a throwaway script",
                  "outside `tests/`. After build step 3, 36 pass and one fails: the demonstration's check needs the",
                  "Overview to list the registry as built, which the given blueprint does only from `LESSON = 8`. The",
                  "Verify prompt sets it; then 37 pass, and `python -m course.lab 8` runs."]
    if n <= OLD_LAYOUT_UNTIL:
        for new, old in OLD_NAMES:
            lines = [line.replace(new, old) for line in lines]
    write(out / "README.md", "\n".join(lines) + "\n")


def build_readme():
    write(KIT / "README.md", "\n".join([
        "# Building Agentic Platforms: learner kit",
        "",
        "Everything you need to build your own incident-investigation agent platform, one session at",
        "a time, by prompting your own coding agent. The kit contains no solutions: you build the",
        "platform yourself and prove it with the checks.",
        "",
        "| Folder | What it is |",
        "|---|---|",
        "| `starter/` | The starting project (checkpoint lesson-00). Your coding agent copies it into a new private repository in your course GitLab group on gitlab.ciklum.net. |",
        "| `lessons/NN/given/` | Synthetic data, deterministic test doubles such as the mock model, and the platform shell (run API and console, from Session 02, copied into `agentic_platform/`) that everyone uses unchanged until Session 08. |",
        "| `lessons/NN/checks/` | The lesson's demo and tests, cumulative. Copy them unchanged; they fail until you build the capability. |",
        "| `lessons/NN/README.md` | What to copy where, and the interfaces your code must provide. |",
        "",
        "From Session 02 your project keeps the agent runtime in `agent_runtime/`, the platform in",
        "`agentic_platform/` and the course scaffolding in `course/`; the starter README describes the layout.",
        "It also carries `AGENTS.md`, a briefing for your coding agent that the Session 02 kit adds",
        "(`lessons/02/AGENTS.template.md`): start each session by having the agent read it, and each",
        "verified lesson adds one entry to its progress log.",
        "",
        "The prompts for each session are on the session page your instructor shares, and in the",
        "course's learner prompts. All data is synthetic, and nothing here touches a real system.",
        "",
    ]))


def verify():
    ok = True
    for n in range(1, 13):
        with tempfile.TemporaryDirectory() as tmp:
            top = git("rev-parse", "--show-toplevel").strip()
            subprocess.run(f"git archive {tag_name(n)} | tar -x -C {tmp}", shell=True, cwd=top, check=True)
            shutil.copytree(KIT / "lessons" / f"{n:02d}" / "checks", tmp, dirs_exist_ok=True)
            r = subprocess.run(["uv", "run", "-q", "--python", "3.12", "python", "-m", "pytest", "-q"],
                               cwd=tmp, capture_output=True, text=True)
            last = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or ["no output"])[-1]
            good = r.returncode == 0 and re.match(rf"{TEST_COUNTS[n]} passed\b", last)
            ok &= bool(good)
            print(f"{n:02d}: {'ok ' if good else 'FAIL'} {last}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    if KIT.exists():
        shutil.rmtree(KIT)
    build_readme()
    build_starter()
    known = set()
    for n in range(1, 13):
        build_lesson(n, known)
    print(f"wrote {KIT}")
    if args.verify and not verify():
        sys.exit(1)


if __name__ == "__main__":
    main()
