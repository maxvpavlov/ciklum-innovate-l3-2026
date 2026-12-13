# Lesson 07 check pack

## Given files

Copy these into your project as described. They are data and test doubles that everyone
shares, so results are comparable; they are not what this lesson teaches.

- `given/course/local_service.py`: copy to `course/local_service.py`.

## Checks

Copy `checks/` into your project root unchanged: it holds this lesson's demo in
`course/labs/` and the tests for this lesson and every earlier one in `tests/`.
This lesson's tests fail until you have built the capability; at first its test file may
fail to import, because the modules it needs do not exist yet. Never edit the tests to
make them pass.

Use this lesson's folder and your own code. The folders of later lessons test what you have
not built yet: do not read them for hints.

When everything is built, set `LESSON = 7` in `course/__init__.py`. The full
suite should then report **31 passed**, and `python -m course.lab 7`
prints the lesson's demo result.

## Completion criteria

The Verify prompt checks your work against these, as well as the passing count:

- The card is fetched from the well-known endpoint and advertises the runbooks skill.
- The real HTTP stream contains task progress, an evidence artifact and completion.
- Unauthenticated task requests receive HTTP 401.
- The client rejects an incompatible tenant before making a request.
- The slow remote task reaches TASK_STATE_CANCELED.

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
- `course`: `LESSON`

The checks also rely on these, beyond the imported names:

- `app` in `agent_runtime/a2a_service.py`: the demo starts it with the given `course/local_service.py`
  as a separate uvicorn process on a free loopback port, with `A2A_BASE_URL` set to that address and
  `MODEL_PROVIDER=mock`. It serves the Agent Card at `/.well-known/agent-card.json` without a
  credential (the launcher polls it until it answers 200) and the A2A JSON-RPC endpoint at `/a2a`,
  which answers a request without the bearer credential, even an empty `{}`, with HTTP 401. The card
  advertises a skill with the ID `runbooks`: no check reads it yet, but from Lesson 08 the platform
  finds the specialist by that skill;
- `RemoteSpecialist(url)` with `await investigate(task, context)`: for a context whose tenant is not
  `astro` it raises `PermissionError` with `tenant_mismatch` in its message before any request;
  otherwise it returns a dict with the remote `answer` and `events`, the streamed events (at least
  three); for INC-001 the answer's `cause` is `connection_pool_exhaustion`;
- `cancel_slow_task(url)`: starts a deliberately slow task, cancels it by its task ID and returns
  the final state's name, `TASK_STATE_CANCELED`. It takes no caller context, so keep it callable
  with the URL alone; the service accepts a cancel by task ID from anyone who holds the credential;
- the demo passes no credential to `RemoteSpecialist` or `cancel_slow_task`, so both use the
  service's local teaching credential by default.

Your choice, and not checked: the codes for a card without the skill, for a card that cannot be
fetched and for a stream that ends without completion, the artifact's name and the body of the 401
response. Give each failure a name of its own.

Asked for by build steps 3 and 4, and not checked: a card that cannot be fetched or read raises
your named error before any task is sent; a stream that stops before a terminal state, whether it
ends early, times out or loses its connection, raises your named error with the remote task ID,
never an answer or the HTTP library's own exception; and any call that takes a caller's context,
cancellation included, checks its tenant as `investigate` does. No check covers these, so all the
checks pass without them; read your adapter for them. Run the specialist on the offline mock
provider: the Groq key belongs to the platform process only.

Along the way: this lesson's test file imports from the start, but both its checks fail until
`agent_runtime/a2a_client.py` exists (29 passed, 2 failed). The tenant check passes after build
step 3 (30 passed) and the demonstration after build step 4 (31 passed). The tests call the
demonstration directly; `python -m course.lab 7` runs only once the Verify prompt has set
`LESSON = 7`.
