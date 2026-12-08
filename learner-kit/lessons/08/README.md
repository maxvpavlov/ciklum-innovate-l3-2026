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
