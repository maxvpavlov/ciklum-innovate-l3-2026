# Session 07 content development: A2A across independent agent services

> Markdown copy of [`07 A2A across independent agent services - content development.docx`](07%20A2A%20across%20independent%20agent%20services%20-%20content%20development.docx) for reading on GitHub. The Word document in this repository is the single source of truth; edit it, then regenerate this page with `guide-builder/content_md.py`.

## 1. Topic Overview

### 1.1 Topic Title - Remote agents: A2A across independent agent services (Session 07)

**Owner: [SME]**

### 1.2 Short Topic Description

**Owner: [SME]**

Write 2–4 sentences explaining what the topic is about, why it matters and what learners will explore.

**Your input:**

This session connects the platform to an agent it does not run: a runbook specialist in its own HTTP service, reached over the A2A protocol with the official SDK. The service publishes an Agent Card at a well-known address, guards its task endpoint with a bearer token, and reports each task as a stream of events: submitted, working, an evidence artifact, then one ending. On the platform's side a client adapter refuses the wrong tenant before any request, refuses a card without the skill it needs, believes a result only when the task completed with its evidence, and cancels a slow task by its ID. Learners also compare three ways to reach a capability: an in-process child run, an MCP tool and a remote agent.

### 1.3 Level

**Owner: [SME + L&D]**

Select Beginner / Intermediate / Advanced and add context if useful.

**Your input:**

**Context:** L3 is the advanced, selective level of the programme for experienced software engineers. Session 07 builds on Sessions 01 to 06: the remote specialist runs the same agent loop, tools and retrieval in a process of its own, and the session adds the protocol boundary between two services.

Advanced

### 1.4 Prerequisites

**Owner: [SME]**

List previous topics, knowledge, tools, access or skills required. If none, write “No prerequisites.”

**Your input:**

• Session 06 completed: your project in the course GitLab group with the Lesson 06 check pack passing (29 tests), LESSON = 6, and a Lesson 06 entry in AGENTS.md.

• Basic HTTP: requests, status codes, the Authorization header and bearer tokens. JSON-RPC and the A2A protocol are explained in the session.

• The earlier prerequisites: independent Python, async code and tests, LLM foundations, and reviewing code a coding agent writes.

• Python asyncio basics, as in Session 06: tasks, timeouts and cancellation.

• Your coding agent signed in to gitlab.ciklum.net, and a local browser for the platform console and the specialist's card.

### 1.5 Session Details

**Owner: [L&D]**

L&D provides date, calendar details and delivery logistics. SME provides estimated time needed and timing constraints.

**Date:** **Dec 9, 2026**

**Session link: zoom**

**Calendar invitation text:**

Draft for L&D: "L3 Building Agentic Platforms, Session 07: A2A across independent agent services, Dec 9, 2026 (90 min). Bring your Session 06 checkpoint. A runbook specialist runs as a service of its own; your platform finds it through its Agent Card, calls it over HTTP with a bearer token, follows the task as a stream of events and cancels it by ID. Session page: https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-07/"

**Duration (SME):** 90 minutes: 30 min discussion (recall, the concept, and a child, a tool or an agent) + 60 min guided build, practice and verification. Timing constraint: learners need their Session 06 project passing before the session; the session runs offline on the mock model, and the only network is loopback HTTP between two local processes.

### 1.6 Speaker(s)

**Owner: [SME + L&D]**

List the main speaker, co-speakers and guest experts and clarify their roles.

**Your input:**   
Maksym Pavlov

**Role:** Maksym Pavlov is the main speaker and SME: the recall discussion, the concept discussion and the guided build, showing each prompt and reviewing the change before learners run it in their own project. Learners' code is checked by the Session 07 check pack (31 tests) and the review prompt. The session page has an instructor view (the page opened with ?instructor) that carries the guide's script and timings.

## 2. Learning Objectives

**Owner: [SME]**

Define what learners should be able to do after completing the topic. Aim for 3–5 measurable objectives.

Use action verbs: explain, identify, compare, apply, analyze, create, configure, demonstrate, evaluate, troubleshoot.

Avoid vague verbs such as “understand”, “know” or “learn about”.

Example:

By the end of this topic, you will be able to:  
 • Explain the main components of a RAG architecture.  
 • Identify when RAG is an appropriate solution.  
 • Compare different retrieval approaches.  
 • Apply basic RAG concepts to a practical use case.

**Objective 1:**

Explain what an Agent Card, a task with its events and artifacts, and cancellation by task ID are in A2A, and how a remote agent differs from an in-process child run and an MCP tool.

**Objective 2:**

Implement, by directing a coding agent, an independent specialist service that publishes its Agent Card and enforces a bearer token on its task endpoint, and explain why advertising a security scheme enforces nothing.

**Objective 3:**

Implement the remote task's lifecycle with the pinned A2A SDK: the task first, then working, an evidence artifact and exactly one ending.

**Objective 4:**

Build a client adapter that refuses the wrong tenant before any request and a card without the required skill, and accepts a result only from a completed task with its evidence.

**Objective 5:**

Cancel a slow remote task by its ID, and tell an authentication failure, a capability mismatch, an incomplete stream and a confirmed cancellation apart.

## 3. Pre-work

**Owner: [SME]**

Define anything participants need to complete before the live session: reading, video, previous course/module, tool setup, account/access, short task, reflection question or preparation of data/files.

If nothing is required, write: “No pre-work required.”

**Pre-work:**

Complete your Session 06 checkpoint (the Session 06 after-class work): your project in the course GitLab group with the Lesson 06 check pack passing (29 tests) and LESSON = 6. Optional (20 min): the A2A protocol's Agent Discovery page (https://a2a-protocol.org/latest/topics/agent-discovery/). Think of one capability in your team's systems you would call as a tool, and one you would call as an agent: what makes the difference?

## 4. Live Session Design

### 4.1 Session Agenda

**Owner: [SME]**

Provide the proposed flow and approximate timing.

| Section | Topic | Approx. time | Format |
|---|---|---|---|
| 1 | Reconnect: the Session 06 runbooks child, and what changes when it leaves the process | 0–10 min | Discussion |
| 2 | Concept: Agent Card, task, event, artifact, cancel; a child, a tool or an agent | 10–30 min | Presentation + discussion |
| 3 | Build steps 1 and 2: the card and the bearer check, the task's lifecycle | 30–45 min | Guided build |
| 4 | Build steps 3 and 4: the client adapter, cancellation and the full demonstration | 45–60 min | Guided build |
| 5 | Exercise: no token, a card without the skill, a slow task cancelled, a stream cut short | 60–75 min | Hands-on practice |
| 6 | Verify and push (31 checks) | 75–85 min | Verification |
| 7 | Questions and handoff to Session 08 | 85–90 min | Discussion |

### 4.2 Topic-by-Topic Content

**Owner: [SME]**

For each section, provide:

Key concepts — what does the participant need to know?

Common misconceptions — what do learners frequently misunderstand?

Key message — the one thing participants should remember from this section.

**Section 1:**

Discovery and authentication

**Key concepts:** the specialist publishes an Agent Card at /.well-known/agent-card.json: its name, one skill (runbooks), one interface (/a2a over JSON-RPC, protocol version 1.0), streaming and a bearer security scheme. The card is public, so a caller can learn how to authenticate before it does. A middleware guards only /a2a, compares the Authorization header with the expected token in constant time and answers 401 to anything else. Today one shared demo token identifies nobody; Session 10 replaces it with a delegated, audience-bound token.

**Common misconceptions:** advertising a security scheme protects the endpoint; the card is a permission; a card read once can be trusted on every later call (Session 08 pins its hash).

**Key message:** the card describes; the service's own code enforces.

**Section 2:**

The remote task's lifecycle

**Key concepts:** the service's executor enqueues the task first (SUBMITTED; the SDK rejects a status update before it), sends WORKING, runs its own run_agent loop with a Context fixed in its code (tenant astro, only runbook_search), publishes the evidence as an artifact and ends COMPLETED; a run that completes with an insufficient_evidence answer is still a completed task. A run that does not complete ends FAILED with no artifact, and a cancel request ends the task CANCELED. For INC-001 the client sees four events. A task whose text contains SLOW waits two seconds first: the fixture the cancellation check needs.

**Common misconceptions:** status and evidence arrive together; the caller's message can set the specialist's tenant or tools; a task can end more than once.

**Key message:** one task, one lifecycle, exactly one ending, each change reported as an event.

**Section 3:**

The client adapter

**Key concepts:** RemoteSpecialist checks the tenant before any request (a PermissionError naming tenant_mismatch, the only failure name the checks fix), reads the card and refuses one without the runbooks skill (a card that cannot be fetched is a failure of its own, before any task is sent; the reference lets the SDK's AgentCardResolutionError through), reads the stream, and returns a result only if the task ended COMPLETED with its evidence artifact; otherwise, and when the stream times out or its connection drops, it raises one named error that keeps the remote task ID. The reference names only a stream that ends early (a timeout or a dropped connection reaches its caller as the SDK's own error), and no check breaks a stream, so learners read their adapter for it. Learners choose the other codes; the reference's are unsupported_capability and incomplete_remote_task. It returns a plain dict (the answer, the fixture tokens, the remote run ID and every event), so the SDK's Protocol Buffer types stay inside the adapter. Today the lab calls it directly; from Session 08 the team's runbooks work goes through it.

**Common misconceptions:** an artifact alone proves the task completed; a remote failure can be turned into a best-guess answer; the protocol makes a remote agent trustworthy.

**Key message:** believe a remote result only when the protocol says the task finished, with its evidence.

**Section 4:**

Cancellation and cleanup

**Key concepts:** cancel_slow_task sends a SLOW task without streaming, so the service answers at once with the submitted task, then sends a cancel request with its ID and gets TASK_STATE_CANCELED back, in about 10 ms instead of the task's 2 s. A client that disconnects leaves the remote task WORKING until it ends or is cancelled. Nothing binds a task to the caller who created it: the service accepts a cancel or a lookup by task ID from anyone who holds the shared credential, so the client's tenant check belongs on every call that takes a caller's context, cancellation included, and the real guard belongs in the service. cancel_slow_task takes no caller context, so it checks no tenant. The given launcher starts the service on a free loopback port, waits until its card answers and stops it in a finally block.

**Common misconceptions:** closing the connection cancels the remote work; a fixed port is always free; a disconnected stream can be reported as success.

**Key message:** keep the task ID: it is the only handle on work running in someone else's process.

### 4.3 Interactive Activities

**Owner: [SME content + L&D learning design]**

Identify where participants should actively engage.
- Poll**✔ (card block) Does advertising a bearer scheme on the card protect the endpoint?**
- Discussion**✔ (opening, 0–10 min) Recall: which parts of the Session 06 runbooks child stop holding when it runs in another process?**
- Case study**✔ (design choice) A child, a tool or an agent: which fits runbook search, and why?**
- Breakout activity
- Quiz
- Hands-on exercise**✔ (30–75 min) Learners run the build prompts and break the remote call on purpose in their own project**
- Live demo**✔ (30–60 min) The instructor shows each prompt, its change and the specialist's card, stream, 401 and cancellation**
- Problem-solving activity**✔ (cancellation block) The connection drops mid-task: what does the client know, and what must it do?**
- Reflection**✔ (close) Mark the remote specialist and the boundary it sits behind on your platform blueprint**

**Activity details (SME content and L&D will turn into activity in zoom or whiteboard):**

For each activity include: Purpose • Instructions • Time • Expected outcome • Debrief / discussion points.

**1. Discussion: recall the child.** Purpose: connect Session 06 to today. Instructions: three questions: which of your memory, your budget's lock and your deadline's cancellation still hold when the child runs as a service; why the specialist is not one more MCP tool; what happens to a remote task when its service restarts. Time: 10 min. Expected outcome: none of them by themselves; a tool is one call inside your loop, an agent has its own loop and task state; the in-memory task is lost, and the client sees its connection drop and must report it incomplete, with the task ID. Debrief: only what the protocol carries crosses the boundary: a card, a task, events, artifacts and a cancel request.

**2. Poll: does the card protect the endpoint?** Options: yes, the security scheme protects it / no, the service's own code must enforce it / only over HTTPS. Correct: the service's own code. Time: 2 min. Debrief: the middleware's comparison answers 401, not the card.

**3. Guided build: the four build steps.** Purpose: learners build the specialist and the adapter in their own project. Instructions: for each step the instructor explains it and runs the prompt; learners run the same prompt and compare the agent's change and the checks with the excerpt on the session page, then answer the page's 'Read your code' questions. Time: 30 min. Expected outcome: the card and bearer check, the executor's lifecycle, RemoteSpecialist and cancel_slow_task, with the Lesson 07 checks passing (31). Debrief: which check in your adapter runs before any network call?

**4. Case study: a child, a tool or an agent.** Purpose: choose the right integration. Instructions: compare the Session 06 child run, a Session 02 MCP tool and today's A2A agent by who runs the loop, what comes back, the state while it works and how you stop it, and decide which fits runbook search. Time: 5 min. Expected outcome: a tool when your own agent does the reasoning; an agent when the work needs its own loop, model or data access, or another team owns it. Debrief: the remote run's 55 fixture tokens sit outside your Session 06 shared budget.

**5. Hands-on: break the remote call on purpose.** Purpose: tell the failures apart. Instructions: run the specialist on its own loopback port, predict, then try in a throwaway script: no bearer token; a card without the runbooks skill; tenant locomotive; a slow task cancelled by ID; a stream cut short by a client timeout shorter than the slow task. The specialist runs on the mock model, without the Groq key. Time: 15 min. Expected outcome: 401, the missing skill refused by name, a PermissionError (tenant_mismatch) with no request sent, TASK_STATE_CANCELED, and the cut-short stream named with its task ID, never a success or the HTTP library's own exception; learners tell the four failures apart in a table (who decides, the signal, whether a task exists, what to do next). Debrief: which of these did the service decide, and which your client?

**6. Problem-solving: the connection drops mid-task.** Purpose: reason about state you do not hold. Instructions: the client loses its connection while the specialist works; decide what the client knows, what it must keep and what it should do next. Time: 3 min. Expected outcome: the task may still be WORKING; keep the task ID, ask for its state, cancel it if it is no longer wanted, and never report success from a partial stream.

**7. Reflection: the specialist on the blueprint.** Purpose: connect today to the platform. Instructions: mark the remote specialist and its boundary; Session 08 pins its card in the registry and records the remote call as a child of the team's run, and Session 10 replaces the shared token with a delegated, audience-bound one. Time: 3 min. Expected outcome: an updated sketch.

### 4.4 Practical Application After the Session

**Owner: [SME]**

Describe what participants will actually do.

**Task:**

Finish the Session 07 build in your own project, and tell each kind of remote failure apart.

**Instructions:**

• Finish any prompt you did not complete in class, in order: Prepare, Add the check pack, Build steps 1–4, the exercise, Verify and push, and Review.

• Read each change before running the next prompt, using the page's 'Read your code' questions. The check pack must pass unchanged; never edit it to get a pass.

• Practice: compare local and remote specialist execution on the same task and record the additional failure modes.

• Practice: decide which Agent Card fields a registry should pin, and what review should happen before a changed card is trusted again.

• In the browser: with the specialist running on 127.0.0.1:8010, open its card at /.well-known/agent-card.json (no sign-in) and its /a2a endpoint (401). The console still runs the single agent (INC-001, 75 tokens).

• Read the A2A specification's overview and its Agent Discovery page, about 1 hour.

**Expected result:**

Your project in the course GitLab group with the Lesson 07 check pack passing unchanged (31 tests), LESSON = 7, a Lesson 07 entry in AGENTS.md, and the demonstration's result: the INC-001 answer from the remote specialist, complete with connection_pool_exhaustion and citing rb-pool-v1, 4 stream events, 401 for the unauthenticated request and TASK_STATE_CANCELED for the slow task. Estimated time: 2.5 hours.

**Feedback / debrief points:**

• Did the coding agent's claims match the check output? Unrun or skipped checks are not passes.

• Which of your adapter's checks run before any request, and which only after the stream ends?

• If a call to another team's service in your systems loses its connection, how would you find out whether the work stopped?

## 5. Presentation

### 5.1 Presentation Content

**Owner: [SME]**

Provide the presentation content or draft. Recommended logic: Context → Concept → Example → Application → Practice → Summary.

**Presentation / slide deck:**

The Session 07 page is the presentation, with Read and Present views (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-07/), plus an Instructor view for the presenter (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-07/?instructor) and a prompts-only page (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-07-just-prompts/). No slide deck is made: the session page replaces it. Outline:

• 1. Recall: every agent so far ran in your process; what changes when one runs in another.

• 2. Words first: Agent Card, task, event, artifact, cancel; two processes and the HTTP between them (a diagram).

• 3. Design choice: a child, a tool or an agent, compared part by part.

• 4. Discovery: the card describes, the middleware enforces; the card as a client reads it (a diagram).

• 5. Lifecycle: submitted, working, an artifact, then one ending (a diagram).

• 6. Client adapter: tenant, card, skill, stream, ending; four named failures (a diagram).

• 7. Cancellation: cancel by task ID against a dropped connection (a diagram).

• 8. Application: the prepare and check-pack prompts, then the four build prompts, each with 'Read your code'.

• 9. Practice and verification: break the remote call on purpose; 31 passed.

• 10. Summary (what changed in the project, what to try in the browser and the console), recovery prompts and the after-class assignment.

## 6. Session Wrap-up

### 6.1 Conclusions / Key Takeaways

**Owner: [SME]**

Define 3–5 essential messages participants should leave the session with. These will also be used in e-learning.

**Key takeaway 1:**

A remote agent runs its own loop in its own process; only what the protocol carries crosses the boundary: a card, a task, events, artifacts and a cancel request.

**Key takeaway 2:**

The card describes and grants nothing: the service's own code enforces authentication, and your client checks the skill it needs.

**Key takeaway 3:**

A remote task has one lifecycle and exactly one ending; believe a result only when it ended COMPLETED with its evidence.

**Key takeaway 4:**

Refuse what you can before the network: a request for the wrong tenant never leaves your process.

**Key takeaway 5:**

Cancel by task ID: a dropped connection stops nothing, so keep the ID.

### 6.2 Lesson Reflection

**Owner: [SME]**

Provide 2–4 questions that help participants connect the topic to their own work.

Suggested framing: “Before moving on, consider:”

**Reflection question 1:**

Which capability in your own systems would you call as a remote agent rather than a tool, and who owns it?

**Reflection question 2:**

When a service in your systems advertises what it can do, what actually enforces it?

**Reflection question 3:**

If a call to another team's service loses its connection, how do you find out whether the work stopped?

### 6.3 What's Next

**Owner: [SME + L&D]**

Identify the logical next step: next session, next topic, practice assignment, certification or deeper learning.

**What's next:**

Session 08, Platform core, agent registry and console (90 min): an agent registry with versioned definitions and a durable run API, the specialist's card pinned by its hash, and the team's runbooks work sent to the specialist as a child of the team's run. Bring your Session 07 checkpoint.

## 7. Post-session E-learning Content

The e-learning version will be available to anyone interested in the topic, including people who did not attend the live session.

### 7.1 Session Recording

**Owner: [L&D]**

L&D records the session, uploads the recording and adds it to the topic page. SME ensures the session content is suitable for recording and future access.

**Your input:**

### 7.2 Short Learning Version

**Owner: [SME + L&D]**

L&D structures, edits and adapts the content for self-paced learning. SME can provide an outline + detailed notes or a draft script.

**Your input:**

Outline for a 20–25 minute self-paced version:

• Video 1 (5 min): what changes when an agent runs in another process; a child, a tool or an agent.

• Video 2 (5 min): the Agent Card and the bearer check: describing against enforcing.

• Video 3 (4 min): the remote task's lifecycle, its events and the evidence artifact.

• Video 4 (5 min): the client adapter's checks, and cancelling by task ID.

• Knowledge check (7.4) and the self-paced assignment (7.5).

Source material: the Session 07 page (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-07/) and instructor guide 07.

### 7.3 Examples / Use Cases

**Owner: [SME]**

Provide examples that can stand on their own in e-learning. Include enough context for someone who was not at the live session.

**Your input:**

**Example 1: a card without the skill.** A service at the expected address publishes a card whose only skill is logs. The adapter reads the card, finds no runbooks skill and refuses it by name (the reference raises unsupported_capability) before sending any task: nothing is asked of a service that never said it could do the work.

**Example 2: a request without the token.** A request to /a2a with no Authorization header, or the wrong token, gets HTTP 401 from the service's middleware (the reference's body is {"error": "unauthorized"}), while the card at /.well-known/agent-card.json stays readable: discovery is public, the task endpoint is not.

**Example 3: a client that walks away.** The client sends a slow task and disconnects. Asked by its task ID a moment later, the specialist reports the task still WORKING: it runs to its end unless someone sends a cancel request with that ID, which ends it CANCELED within milliseconds.

### 7.4 Knowledge Check

**Owner: [SME]**

Provide 3–5 questions testing the most important concepts. Include question, options if applicable, correct answer and explanation. L&D adapts them into the final interaction.

**Your input:**

**Q1. Where does an A2A agent publish its Agent Card?** A) at /.well-known/agent-card.json  B) inside every task reply  C) in the client's configuration. Correct: A.

**Q2. The card names a bearer security scheme. What does that do?** A) it blocks unauthenticated requests  B) it documents the scheme; the service's own code must enforce it  C) it issues tokens. Correct: B.

**Q3. The stream delivered an artifact but ended without COMPLETED. What should the client report?** A) success, the artifact is there  B) a named failure, such as incomplete_remote_task  C) keep retrying until it completes. Correct: B. An artifact alone could be partial.

**Q4. A request for tenant locomotive reaches the adapter. When is it refused?** A) after the service answers  B) before any request is sent  C) never. Correct: B.

**Q5. The client's connection drops while the remote task works. What state is the task in?** A) cancelled  B) failed  C) still working, until it ends or is cancelled by its ID. Correct: C.

### 7.5 Practice / Assignment

**Owner: [SME]**

Create a task that can be completed without attending the live session. Include task, context, expected output, estimated time, success criteria and resources.

**Your input:**

**Task:** Using your own coding agent and the learner kit in the course repository, build the Session 07 checkpoint: an independent runbook specialist with an Agent Card, a bearer check and a task lifecycle, and a client adapter with tenant, capability and completion checks and cancellation by task ID.

**Context:** Start from your Session 06 checkpoint. Run the prompts on the Session 07 page in order (Prepare, Add the check pack, Build steps 1–4, the exercise, Verify and push, Review); the same prompts are in LEARNER_PROMPTS.md (Lesson 07). The kit gives one file, the service launcher course/local_service.py. No model key is needed: the specialist runs on the mock model.

**Expected output:** your repository in the course GitLab group with the Lesson 07 check pack passing unchanged (31 tests), LESSON = 7, and the lab result: protocol A2A 1.0 JSON-RPC, the INC-001 answer complete with connection_pool_exhaustion and citing rb-pool-v1, 4 stream events, unauthorized_status 401 and remote_cancellation TASK_STATE_CANCELED.

**Estimated time:** 2.5 hours.

**Success criteria:** the card is fetched from the well-known endpoint and advertises the runbooks skill; the real HTTP stream contains task progress, an evidence artifact and completion; unauthenticated task requests receive HTTP 401; the client rejects an incompatible tenant before making a request; the slow remote task reaches TASK_STATE_CANCELED.

**Resources:** the Session 07 page, learner-kit/lessons/07 in the course repository, LEARNER_PROMPTS.md (Lesson 07), and the 7.7 reading.

### 7.6 Lesson Reflection

**Owner: [SME]**

Provide reflection questions for independent learners. These may be the same as or adapted from the live session.

**Your input:**

Use the three live-session questions (6.2), plus: 'For one service your team depends on, which of its failures would your client mistake for success today?'

### 7.7 Deep Dive / Additional Resources

**Owner: [SME]**

Provide articles, videos, books, documentation, research, internal resources, tools, tutorials or examples. Distinguish Recommended / Essential from Optional / Deep Dive.

**Your input:**

**Essential:** A2A protocol specification: https://a2a-protocol.org/latest/specification/

**Essential:** A2A Agent Discovery, on Agent Cards and the well-known address: https://a2a-protocol.org/latest/topics/agent-discovery/

**Optional / deep dive:** A2A Python SDK documentation (the course pins SDK 1.1.2 and protocol 1.0): https://a2a-protocol.org/dev/sdk/python/api/index.html

**Optional / deep dive:** one finished implementation, the course reference at tag lesson-07 (agent_runtime/a2a_service.py and agent_runtime/a2a_client.py) and TESTING.md; read it after building your own.

### 7.8 What's Next

**Owner: [L&D + SME]**

Define the next topic, recommended learning path, practice or next action.

**Your input:**

Next: Session 08, Platform core, agent registry and console. Recommended path: complete the 7.5 assignment first; Session 08 starts from the Session 07 checkpoint, pins the specialist's card in the registry and sends the team's runbooks work to it.

## 8. Materials & Assets

**Owner: [SME]**

Indicate which assets are needed and provide them where applicable.
- Presentation**✔ the Session 07 page (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-07/), with Read and Present views, an Instructor view (?instructor) and the prompts-only page**
- Speaker notes**✔ SAY sections of instructor guide 07, also shown in the page's Instructor view**
- Script**✔ instructor guide 07 (complete)**
- Examples**✔ three worked examples in 7.3**
- Case study**✔ a child, a tool or an agent: three ways to reach a capability (activity 4)**
- Demo**✔ the learner kit (learner-kit/lessons/07 in the course repository); the reference tags lesson-06 → lesson-07**
- Screenshots
- Diagrams**✔ five on the Session 07 page: two processes and the HTTP between them, the card against what enforces it, the task's lifecycle, the client adapter's checks, cancel by ID against a dropped connection**
- Templates**✔ the 'Read your code' questions after each build step, on the Session 07 page**
- Sample files**✔ the given service launcher (learner-kit/lessons/07/given/course/local_service.py) and the Lesson 07 check pack (course/labs/l07.py, tests/test_lesson07.py)**
- Quiz questions**✔ five questions in 7.4**
- Practice assignment**✔ 7.5 and LEARNER_PROMPTS.md, Lesson 07**
- Additional resources**✔ 7.7**
- Other:

## 9. Content Accuracy & SME Notes

### 9.1 Important Terminology

**Owner: [SME]**

List terminology that must be used consistently.

**Your input:**

• A2A: the Agent2Agent protocol for calling an agent that runs as its own service; the course pins the A2A Python SDK 1.1.2 and protocol version 1.0 over the JSON-RPC binding.

• Agent Card: the JSON description a service publishes at /.well-known/agent-card.json: name, description, version, interfaces, capabilities, skills and security schemes.

• Skill: a named capability on the card; the specialist offers one, runbooks.

• Task: one unit of remote work, with an ID, a context ID and a state.

• Task states: TASK_STATE_SUBMITTED, TASK_STATE_WORKING, then one of TASK_STATE_COMPLETED, TASK_STATE_FAILED or TASK_STATE_CANCELED.

• Event and stream: with streaming, one HTTP response carries the task, its status updates and its artifact updates as they happen.

• Artifact: a named output of a task; here one evidence artifact (runbook-evidence in the reference), a JSON text part with the answer, the fixture tokens and the remote run ID.

• Bearer credential: the token expected in the Authorization header on /a2a; today the shared demo token (demo-specialist-token, or A2A_TOKEN), replaced in Session 10.

• RemoteSpecialist and cancel_slow_task: the platform's adapter in agent_runtime/a2a_client.py; SpecialistExecutor and app: the service in agent_runtime/a2a_service.py.

• Error codes: the checks fix only a PermissionError naming tenant_mismatch and HTTP 401; learners choose the rest. The reference uses unsupported_capability and incomplete_remote_task, and the 401 body {"error": "unauthorized"}.

• local_service: the given launcher that starts a service on a free loopback port, waits for it and stops it.

• Fixture tokens: the mock's teaching measurement (the remote run reports 55 for INC-001), not tokenizer counts or cost.

### 9.2 Common Misconceptions

**Owner: [SME]**

List frequent misunderstandings. This will inform explanations, examples, knowledge checks and FAQs.

**Your input:**

• 'The card's security scheme protects the endpoint.' The service's middleware enforces it; the card only documents it.

• 'An artifact means the task completed.' Only a COMPLETED status with the artifact does; an artifact alone may be partial.

• 'Closing the connection cancels the remote task.' It stays WORKING until it ends or is cancelled by its ID.

• 'A2A is MCP for agents.' An MCP tool is one call inside your agent's loop; an A2A agent runs its own loop and keeps its own task state.

• 'The remote agent's tokens are in my budget.' They come back in its artifact after the work; nothing on your side reserved them.

• 'Any A2A tutorial will do.' Older examples use names the pinned SDK 1.1.2 does not have; its types are Protocol Buffer messages.

### 9.3 Important Nuances

**Owner: [SME]**

Document exceptions, limitations, risks, assumptions or cases where the recommended approach does not apply.

**Your input:**

• The specialist keeps its tasks in memory: a restarted service loses them. Durable remote task storage is the service's responsibility.

• One shared demo token identifies no caller, and nothing pins the card yet; Sessions 08 and 10 close those gaps.

• The specialist's tenant (astro) and tool are fixed in its code; from Session 10 the tenant comes from verified token claims.

• Only local HTTP with the official SDK on both sides was tested: no third-party A2A agent, remote network, enterprise identity provider or live model inside the specialist.

• In Session 07 nothing in the platform shell or the supervisor calls the specialist: the lab calls the adapter directly, and the console still runs the single agent.

• All incident data are synthetic, and the demo identities and token are for loopback use only.

## 10. L&D Production & Delivery

**Owner: [L&D]**

L&D will coordinate:

- Learning design
- Presentation formatting
- Session link
- Calendar invitation
- Recording
- E-learning page
- Content editing
- Interactive elements
- Knowledge checks
- Assignment formatting
- Resource formatting
- Publishing
- Participant communication
- Learning tracking
- Feedback collection
