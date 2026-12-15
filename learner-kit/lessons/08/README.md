# Lesson 08 check pack

This lesson has no given files: copy `checks/` only.

## The platform is yours from here

The platform shell in `agentic_platform/` is no longer given: from this lesson you extend
it with the registry and durable runs behind the same routes. Keep the shell's routes
and responses; the two shell tests in `tests/test_lesson02.py` still check them.

## Checks

Copy `checks/` into your project root unchanged: it holds this lesson's demo in
`course/labs/` and the tests for this lesson and every earlier one in `tests/`.
This lesson's tests fail until you have built the capability; at first its test file may
fail to import, because the modules it needs do not exist yet. Never edit the tests to
make them pass.

Use this lesson's folder and your own code. The folders of later lessons test what you have
not built yet: do not read them for hints.

When everything is built, set `LESSON = 8` in `course/__init__.py`. The full
suite should then report **37 passed**, and `python -m course.lab 8`
prints the lesson's demo result.

## Completion criteria

The Verify prompt checks your work against these, as well as the passing count:

- Definitions are schema-validated, use only known tools and cannot be rewritten under an existing version; the active version cannot be retired and a retired version cannot run.
- Remote agents are pinned by Agent Card hash and discoverable by skill, and a changed card is refused at registration and at call time.
- Single and team configurations complete through the same API, and each run records its definition version and hash.
- A second lease claim is rejected, another tenant's run returns 404, and a decision requires an operator and the current action key.
- The console is served at /console under a strict Content-Security-Policy, renders API data as text only and shows each identity only its tenant's runs; every API handler is asynchronous.

## Interfaces your code must provide

The checks import these names from your packages. Read the tests to see
how each one is called and what it must return.

- `agent_runtime.a2a_client`: `RemoteSpecialist`, `cancel_slow_task`
- `agent_runtime.a2a_service`: `app`
- `agent_runtime.context`: `EvidenceStore`, `context_tools`, `retrieve`, `select_context`
- `agent_runtime.coordination`: `Envelope`, `WorkItem`, `accept_reply`, `bounded_review`, `schedule`
- `agent_runtime.core`: `ApprovalRequired`, `Context`, `Limits`, `Reply`, `Run`, `run_agent`
- `agent_runtime.durable`: `RunStore`, `resume_run`
- `agent_runtime.evaluate`: `evaluate`, `grade`, `judge_agreement`
- `agent_runtime.mcp_bridge`: `MCPReadAdapter`, `stdio_client`
- `agent_runtime.providers`: `HTTPProvider`, `provider_from_env`
- `agent_runtime.supervisor`: `SharedBudget`, `Supervisor`
- `agent_runtime.tools`: `ToolExecutor`, `action_key`
- `agentic_platform.api`: `create_app`
- `agentic_platform.platform`: `Platform`
- `course`: `LESSON`

The checks also rely on these, beyond the imported names:

- `Platform(path)` on one SQLite file, with `registry`, `store`,
  `submit(tenant, role, incident_id, agent="single", version=None)`, returning the run ID, and
  `await wait(tenant, run_id)`, returning the finished run with its `status`. `create_app(platform)`
  serves the platform it is given, and `create_app()` with no arguments builds one on the file named
  by `PLATFORM_DB` (the Lesson 02 shell tests set it);
- the platform seeds `single`, `team` and `remediator` at version 1. `single` and `team` advertise
  the skill `incident-investigation` and the `remediator` does not, so
  `discover("incident-investigation")` returns exactly those two; no local agent advertises
  `runbooks`;
- `registry.register(name, version, spec)` raises `ValueError` with `invalid_definition` for an
  unknown field (such as `api_key`), `unknown_tool` for a tool the platform does not know (such as
  `shell_exec`), and a message containing `immutable` for different content under an existing
  version. Two details follow from how the checks call it: the definition schema must not list
  the tool names itself (an `enum` on `allowed` would answer `invalid_definition` where the check
  expects `unknown_tool`), and the check rewrites `single` version 1 with `context_chars` 4000 and
  registers version 2 with 4500, so the schema must accept both and the seeded value must be
  another (registering identical content again is not a change);
  `get(name, version=None)` returns a dict with `version` and `spec`, for the active
  version when none is given; `agents()` lists every version with its `name` and `version`;
  `activate(name, version)` raises `retired_version` for a retired version, `retire(name, version)`
  raises `active_version` for the active one, and `submit` raises `retired_version` too;
- `registry.register_remote(name, url, card)` pins a card given as a dict and raises
  `agent_card_changed` when the same name comes back with a different card; `discover(skill)`
  returns a list of dicts with each agent's `name`, local and remote agents together;
- `store.claim(tenant, run_id, owner)`: a second owner's claim raises `ValueError` with
  `already_owned` in its message;
- the API: `POST /runs` with `incident_id` and an optional `agent` (default `single`) and `version`
  answers 202 with the run's `id`; `GET /runs` answers 401 without a credential and lists only the
  caller's tenant's runs, each with its `id`; `GET /runs/{id}` returns `status`, `configuration`
  with the recorded `version`, `children` (two for a team run), `approved` and, while the run waits,
  `proposal` with its `key`, and 404 for another tenant's run; `POST /runs/{id}/decision` with
  `{"key": ...}` answers 409 for a key that is not the current proposal's and 200 for the current
  one, after which `approved` is true; `POST /runs/{id}/resume` lets the run finish `completed`;
  `POST /registry/agents/{name}/activate` with `{"version": ...}` answers 403 to an analyst;
  `GET /registry` returns `{"agents": [...]}`; `GET /platform` returns the blueprint's `components`;
- a `remediator` run submitted by `demo-operator` on the mock stops at `waiting_approval` with a
  pending `mock_remediate` call, so something must propose one: the Lesson 05 demonstration in
  `course/labs/l05.py` has a provider that does;
- `/console/` keeps the shell's Content-Security-Policy, including `script-src 'self'` and
  `frame-ancestors 'none'`, and no script under `agentic_platform/console/` contains `innerHTML`,
  `outerHTML`, `insertAdjacentHTML`, `eval(`, `http://` or `https://`, not even in a comment;
- every route handler is `async def`.

Asked for by the build steps, and not checked: the pin compared again at call time, a team run
sending its runbooks work to a pinned remote specialist, cancelling a run, and the Registry,
Approvals and Runs views. Read your code and open the console for them. Run the specialist on
the offline mock provider: the Groq key belongs to the platform process only.

Along the way: this lesson's test file imports `agentic_platform.platform`, so the whole test run
stops at collection until build step 3 creates it. Until then run the earlier tests with
`--ignore tests/test_lesson08.py` (31 pass) and prove build steps 1 and 2 with a throwaway script
outside `tests/`. After build step 3, 36 pass and one fails: the demonstration's check needs the
Overview to list the registry as built, which the given blueprint does only from `LESSON = 8`. The
Verify prompt sets it; then 37 pass, and `python -m course.lab 8` runs.
