# Session 08 content development: Platform core agent registry and console

> Markdown copy of [`08 Platform core agent registry and console - content development.docx`](08%20Platform%20core%20agent%20registry%20and%20console%20-%20content%20development.docx) for reading on GitHub. The Word document in this repository is the single source of truth; edit it, then regenerate this page with `guide-builder/content_md.py`.

## 1. Topic Overview

### 1.1 Topic Title - Platform core: agent registry, run API and console (Session 08)

**Owner: [SME]**

### 1.2 Short Topic Description

**Owner: [SME]**

Write 2–4 sentences explaining what the topic is about, why it matters and what learners will explore.

**Your input:**

This session turns the capabilities of Sessions 01 to 07 into a platform. An agent registry holds validated, immutable, versioned definitions with a content hash, one active version per agent, and remote A2A agents pinned by the hash of their Agent Card. A run service resolves a definition, records exactly which version and hash each run used, and gives each run to one worker through a durable lease, behind the same API the console has used since Session 02. The console gains Registry and Approvals views and a fuller Runs view, and shows each identity only its tenant's runs, with every value rendered as text under a strict Content-Security-Policy.

### 1.3 Level

**Owner: [SME + L&D]**

Select Beginner / Intermediate / Advanced and add context if useful.

**Your input:**

**Context:** L3 is the advanced, selective level of the programme for experienced software engineers. Session 08 builds on Sessions 01 to 07: the single agent, the team and the remediator become registered definitions, the Session 05 store keeps every run, and the Session 07 specialist becomes a pinned remote agent.

Advanced

### 1.4 Prerequisites

**Owner: [SME]**

List previous topics, knowledge, tools, access or skills required. If none, write “No prerequisites.”

**Your input:**

• Session 07 completed: your project in the course GitLab group with the Lesson 07 check pack passing (31 tests), LESSON = 7, and a Lesson 07 entry in AGENTS.md.

• Basic web security: what a Content-Security-Policy header does and why untrusted text must never be rendered as HTML. Both are explained in the session.

• The earlier prerequisites: independent Python, async code and tests, HTTP and bearer tokens, LLM foundations, and reviewing code a coding agent writes.

• SQLite basics, as in Session 05: tables, transactions and one shared connection.

• Your coding agent signed in to gitlab.ciklum.net, and a desktop browser on the machine where it runs, for the platform console.

### 1.5 Session Details

**Owner: [L&D]**

L&D provides date, calendar details and delivery logistics. SME provides estimated time needed and timing constraints.

**Date:** **Dec 16, 2026**

**Session link: zoom**

**Calendar invitation text:**

Draft for L&D: "L3 Building Agentic Platforms, Session 08: Platform core, agent registry and console, Dec 16, 2026 (90 min). Bring your Session 07 checkpoint. Every agent becomes a registered, versioned definition, every run records exactly which one ran, the Session 07 specialist is pinned by its card's hash, and the console shows each identity its own runs, the registry and the approvals. Session page: https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-08/"

**Duration (SME):** 90 minutes: 30 min discussion (recall, the concept: registry, run service and console) + 60 min guided build, practice in the console and verification. Timing constraint: learners need their Session 07 project passing before the session and a desktop browser for the console; the session runs offline on the mock model, on loopback.

### 1.6 Speaker(s)

**Owner: [SME + L&D]**

List the main speaker, co-speakers and guest experts and clarify their roles.

**Your input:**   
Maksym Pavlov

**Role:** Maksym Pavlov is the main speaker and SME: the recall discussion, the concept discussion and the guided build, showing each prompt and reviewing the change before learners run it in their own project. Learners' code is checked by the Session 08 check pack (37 tests) and the review prompt. The session page has an instructor view (the page opened with ?instructor) that carries the guide's script and timings.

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

Explain what an agent registry, a versioned definition with a content hash, an active and a retired version, a pinned Agent Card and a run lease are, and why a run must record the exact definition it used.

**Objective 2:**

Implement, by directing a coding agent, a registry that validates definitions against a strict schema and the platform's known tools, refuses different content under an existing version and keeps lifecycle state apart from content.

**Objective 3:**

Pin a remote A2A agent by the SHA-256 of its Agent Card, find agents by skill, and refuse a changed card at registration and at call time.

**Objective 4:**

Build a run service and API that resolve a definition, record its version and hash in the queued run, claim a durable lease and keep every route within the caller's tenant, with 404 for another tenant's run and 409 for a stale action key.

**Objective 5:**

Extend the console with Registry and Approvals views that render every value as text under a strict Content-Security-Policy, and explain why hiding an operator button is usability while the API's 403 is the control.

## 3. Pre-work

**Owner: [SME]**

Define anything participants need to complete before the live session: reading, video, previous course/module, tool setup, account/access, short task, reflection question or preparation of data/files.

If nothing is required, write: “No pre-work required.”

**Pre-work:**

Complete your Session 07 checkpoint (the Session 07 after-class work): your project in the course GitLab group with the Lesson 07 check pack passing (31 tests) and LESSON = 7. Optional (20 min): the OWASP Cross Site Scripting Prevention Cheat Sheet (https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html). Think of one agent or automation in your team: if its output looked wrong last week, could you name the exact version that produced it?

## 4. Live Session Design

### 4.1 Session Agenda

**Owner: [SME]**

Provide the proposed flow and approximate timing.

| Section | Topic | Approx. time | Format |
|---|---|---|---|
| 1 | Reconnect: which agent produced last week's answer, and could you prove it? | 0–10 min | Discussion |
| 2 | Concept: registry, run service and console; definition, version, hash, lease, pinned card | 10–30 min | Presentation + discussion |
| 3 | Build steps 1 and 2: the registry, pinned remote agents and discovery by skill | 30–45 min | Guided build |
| 4 | Build steps 3 and 4: the platform core and run API, and the console's new views | 45–60 min | Guided build |
| 5 | Exercise: the console as three identities, and a registry version experiment | 60–75 min | Hands-on practice |
| 6 | Verify and push (37 checks) | 75–85 min | Verification |
| 7 | Questions and handoff to Session 09 | 85–90 min | Discussion |

### 4.2 Topic-by-Topic Content

**Owner: [SME]**

For each section, provide:

Key concepts — what does the participant need to know?

Common misconceptions — what do learners frequently misunderstand?

Key message — the one thing participants should remember from this section.

**Section 1:**

The agent registry

**Key concepts:** a definition (kind, description, owner, allowed tools, skills, prompt and context budget in the reference) is validated against a strict schema with no extra fields, so an api_key field is refused, and its tools against the tools the platform runs, so shell_exec is refused. It is stored under a name and a version with the SHA-256 of its canonical JSON; the same content again is harmless, different content under an existing version is refused. One version per agent is active; the active version cannot be retired, and a retired version can no longer run or be activated. Lifecycle state is kept outside the hash. The platform seeds single, team and remediator at version 1.

**Common misconceptions:** a new version replaces the old one; retiring a version rewrites the runs that used it; the active flag is part of what a version means.

**Key message:** a version's content never changes; its state can, and old runs keep the exact version they used.

**Section 2:**

Pinned remote agents and discovery

**Key concepts:** the platform registers the Session 07 specialist once: it fetches the Agent Card, hashes it and pins the hash with the URL. A different card under the same name is refused (agent_card_changed in the reference) unless someone explicitly accepts it after review. At run time the client fetches the card again, hashes it the same way and compares it with the pin before creating a client. Discovery by skill returns active local agents and pinned remote agents together: runbooks finds the specialist, incident-investigation finds single and team. When a specialist is pinned, a team run sends its runbooks work there as a child run.

**Common misconceptions:** checking the card at registration is enough; a pinned card proves the agent behaves well; hashing the raw bytes once and a parsed card later gives the same hash.

**Key message:** a remote agent is trusted only as far as the card you pinned, compared on every call.

**Section 3:**

The platform core and the run API

**Key concepts:** a request carries a bearer credential, which the platform maps to a tenant and a role, and a body with only the incident, the agent and an optional version. Submission resolves the requested or active definition, refuses a retired version and a remediator for anyone but an operator, builds the run's Context from the definition's tools, and saves the queued run with the definition's version and hash before any work. A worker claims the run's durable lease; a second claim is refused. Every route loads within the caller's tenant: another tenant's run is 404, a decision needs an operator and the current action key (409 otherwise), and resume goes back through the lease. Every handler is asynchronous, because workers and handlers share one SQLite connection.

**Common misconceptions:** a 403 for another tenant's run is safer than a 404; the request may name its tenant or tools; a lease makes external effects happen once.

**Key message:** resolve, record, then run: every run names the definition that produced it, within one tenant.

**Section 4:**

The console

**Key concepts:** static files served by the platform at /console since Session 02: an HTML shell, a stylesheet and ES modules, with no build step and nothing from another origin. A middleware adds a strict Content-Security-Policy (default-src 'none', script-src 'self', frame-ancestors 'none' and more). One element helper turns every API value into a text node, so a model answer containing markup is shown, not run; a check reads every console script for HTML sinks, eval and external URLs. The views call the same API with the signed-in credential, so each identity sees only its tenant, and operator controls appear only for operators while the API answers 403 to anyone else.

**Common misconceptions:** hiding a button is access control; a console needs a privileged back door to show the platform; a policy alone is enough without text rendering.

**Key message:** the console is a window, not a back door: it shows each identity what the API allows, and every value as text.

### 4.3 Interactive Activities

**Owner: [SME content + L&D learning design]**

Identify where participants should actively engage.
- Poll**✔ (console block) If the API already refuses an analyst, why hide the operator buttons, and why not rely on hiding alone?**
- Discussion**✔ (opening, 0–10 min) Recall: an answer looks wrong next week; what must you know about the agent that produced it?**
- Case study**✔ (registry block) A second business agent as a registry definition: which fields, and which would the schema refuse?**
- Breakout activity
- Quiz
- Hands-on exercise**✔ (30–75 min) Learners run the build prompts, then use the console as three identities and move a version**
- Live demo**✔ (30–60 min) The instructor shows each prompt, its change, a run's recorded definition and the console's headers**
- Problem-solving activity**✔ (pinning block) The specialist restarts on another port and its card changes: what happens to the next team run?**
- Reflection**✔ (close) Mark the registry, the run service and the console on your platform blueprint**

**Activity details (SME content and L&D will turn into activity in zoom or whiteboard):**

For each activity include: Purpose • Instructions • Time • Expected outcome • Debrief / discussion points.

**1. Discussion: which agent produced it?** Purpose: connect Sessions 05 to 07 to today. Instructions: three questions: what the Session 05 run store does not save that you would need to explain a run next month; what could change on the Session 07 card between two calls without anyone noticing; what happens to the console's in-memory runs, and a run waiting for approval, when the platform restarts. Time: 10 min. Expected outcome: the agent's definition and version; anything on the card; they are lost. Debrief: today every run records its definition, the card is pinned, and runs are durable.

**2. Poll: why hide a button the API already refuses?** Options: it is the security control / it is usability; the API's 403 is the control / it is not needed. Correct: usability; the 403 is the control. Time: 2 min. Debrief: anyone can call the API without the console.

**3. Guided build: the four build steps.** Purpose: learners build the registry, the pins, the platform core and the console views in their own project. Instructions: for each step the instructor explains it and runs the prompt; learners run the same prompt and compare the agent's change and the checks with the excerpt on the session page, then answer the page's 'Read your code' questions. Time: 30 min. Expected outcome: the full suite at 36 passed and 1 failed after step 3, the demonstration waiting for LESSON = 8, which Verify sets (37). Debrief: where does a run's Context get its tools?

**4. Case study: a second business agent.** Purpose: design a definition. Instructions: draft a change-review assistant as a registry definition: its kind, tools, skills and owner, and which fields the schema would refuse (an inline API key, a tool the platform does not run). Time: 5 min. Expected outcome: a definition with read-only tools and its own skill; credentials only as references, never inline. Debrief: who should be allowed to register it?

**5. Hands-on: the console as three identities, then a new version.** Purpose: see tenant scope, operator control and versioning. Instructions: as demo-astro submit INC-001 with single and team and compare the run details; as demo-locomotive confirm the Astro runs are absent; as demo-operator submit the remediator and decide the pending action; then register single version 2, try to rewrite version 1, activate version 2 in the console, run it, retire version 1 and try to run it. Time: 15 min. Expected outcome: two child runs for the team, no Astro runs for Locomotive, the remediator waiting until approved and resumed, the rewrite and the retired version refused, and the older run still recording version 1 and its hash. Debrief: which refusals came from the registry and which from the API?

**6. Problem-solving: a changed card.** Purpose: reason about a pinned dependency. Instructions: the specialist restarts on another port, so its card's URL changes; decide what the next team run does and what the operator should do. Time: 3 min. Expected outcome: the run stops with agent_card_changed; the operator compares the pinned and fetched cards and accepts the change only if it is expected, never by removing the check.

**7. Reflection: the platform on the blueprint.** Purpose: connect today to the platform. Instructions: mark the registry, the run service and the console; Session 09 puts every tool call behind one gateway, Session 10 replaces the demo credentials with signed tokens, and Session 11 adds traces and admission control. Time: 3 min. Expected outcome: an updated sketch.

### 4.4 Practical Application After the Session

**Owner: [SME]**

Describe what participants will actually do.

**Task:**

Finish the Session 08 build in your own project, and use the console as each identity.

**Instructions:**

• Finish any prompt you did not complete in class, in order: Prepare, Add the check pack, Build steps 1–4, the exercise, Verify and push, and Review.

• Read each change before running the next prompt, using the page's 'Read your code' questions. The check pack must pass unchanged; never edit it to get a pass.

• Practice: draft a second business agent, such as a change-review assistant, as a registry definition: its tools, skills and owner, and which fields the schema would reject.

• Practice: decide whether the registry should stay platform-wide while runs are tenant-scoped, and who should be allowed to register a definition.

• In the browser: with the platform on loopback, sign in as demo-astro, demo-locomotive and demo-operator and follow the page's summary steps; then start your specialist on the mock with its URL configured and run a team investigation through it.

• Read the A2A Agent Discovery page and the OWASP Cross Site Scripting Prevention Cheat Sheet, about 1 hour.

**Expected result:**

Your project in the course GitLab group with the Lesson 08 check pack passing unchanged (37 tests), LESSON = 8, a Lesson 08 entry in AGENTS.md, and the demonstration's result: single and team completed through the API with definition version 1 (the team with two child runs), 404 for another tenant, versions [1, 2] of single with version 1 still active, and the console served under its policy with the registry built. Estimated time: 2.5 hours.

**Feedback / debrief points:**

• Did the coding agent's claims match the check output? Unrun or skipped checks are not passes.

• Where does a run's Context get its tenant, role and tools, and could the request change any of them?

• For an agent or automation in your own systems, could you name the exact version that produced last week's output?

## 5. Presentation

### 5.1 Presentation Content

**Owner: [SME]**

Provide the presentation content or draft. Recommended logic: Context → Concept → Example → Application → Practice → Summary.

**Presentation / slide deck:**

The Session 08 page is the presentation, with Read and Present views (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-08/), plus an Instructor view for the presenter (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-08/?instructor) and a prompts-only page (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-08-just-prompts/). No slide deck is made: the session page replaces it. Outline:

• 1. Recall: an answer looks wrong next week; what must you know about the agent that produced it?

• 2. Words first: registry, definition, version, run service, lease; three boxes and two scopes (a diagram).

• 3. Registry: validate, check the tools, hash, refuse a rewrite; the lifecycle outside the hash (a diagram).

• 4. Remote agents: pin the card once, compare it on every call; discovery by skill (a diagram and a console screenshot).

• 5. Platform core: resolve, record, lease and run, within the caller's tenant (a diagram and a team run's detail).

• 6. Console: the element helper and the Content-Security-Policy; hiding a button against the API's 403 (a diagram).

• 7. Application: the prepare and check-pack prompts, then the four build prompts, each with 'Read your code'.

• 8. Practice: the console as three identities, and a registry version experiment (console screenshots).

• 9. Verification: 37 passed, and what each check asserts against what you look at yourself.

• 10. Summary (what changed in the project, what to try in the console), recovery prompts and the after-class assignment.

## 6. Session Wrap-up

### 6.1 Conclusions / Key Takeaways

**Owner: [SME]**

Define 3–5 essential messages participants should leave the session with. These will also be used in e-learning.

**Key takeaway 1:**

Every agent is a registered definition with a version and a content hash; a version's content never changes, only its state.

**Key takeaway 2:**

Every run records the exact definition version and hash it used, so an old result stays explainable after the registry moves on.

**Key takeaway 3:**

A remote agent is trusted only as far as the card you pinned, compared again on every call.

**Key takeaway 4:**

Tenant and tools come from application code, never from the request: another tenant's run is simply not found.

**Key takeaway 5:**

The console is a window, not a back door: every value is text, and the API, not a hidden button, enforces who may act.

### 6.2 Lesson Reflection

**Owner: [SME]**

Provide 2–4 questions that help participants connect the topic to their own work.

Suggested framing: “Before moving on, consider:”

**Reflection question 1:**

For one agent or automation in your systems, where is the record of exactly which version produced each result?

**Reflection question 2:**

Which external service do you depend on today without pinning what you trusted about it?

**Reflection question 3:**

Which of your internal tools hides an action from some users but would still accept it if they called the API directly?

### 6.3 What's Next

**Owner: [SME + L&D]**

Identify the logical next step: next session, next topic, practice assignment, certification or deeper learning.

**What's next:**

Session 09, MCP tool gateway and policy (90 min): every tool call from every agent, worker and remediator goes through one gateway with one policy and audit point over shared MCP sessions, tool definitions are pinned like today's cards, and the console gains a Gateway view. Bring your Session 08 checkpoint.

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

• Video 1 (5 min): from lab entry points to a platform: registry, run service and console.

• Video 2 (5 min): versioned definitions, content hashes, active and retired versions.

• Video 3 (4 min): pinning a remote agent's card, and discovery by skill.

• Video 4 (5 min): resolve, record, lease and run; the console's two layers against injected markup.

• Knowledge check (7.4) and the self-paced assignment (7.5).

Source material: the Session 08 page (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-08/) and instructor guide 08.

### 7.3 Examples / Use Cases

**Owner: [SME]**

Provide examples that can stand on their own in e-learning. Include enough context for someone who was not at the live session.

**Your input:**

**Example 1: a rewrite under an old version.** Someone lowers single's context budget and registers it again as version 1. The registry hashes the new content, finds a different hash under an existing version and refuses it (immutable_definition in the reference). The change has to become version 2, so every run made with version 1 keeps meaning what it meant.

**Example 2: another tenant's run.** A Locomotive analyst opens the address of an Astro run in the console. The API loads runs only within the caller's tenant, so the run is not found: 404 run_not_found, not 403, so the API does not even confirm the run exists. The Locomotive Runs view lists nothing of Astro's.

**Example 3: a card that changed.** The runbook specialist was pinned at registration. It restarts with a different card, and the next team run fetches the card, hashes it and finds it no longer matches the pin, so the run stops with agent_card_changed instead of following the new card. An operator compares the two cards and accepts the change only after review.

### 7.4 Knowledge Check

**Owner: [SME]**

Provide 3–5 questions testing the most important concepts. Include question, options if applicable, correct answer and explanation. L&D adapts them into the final interaction.

**Your input:**

**Q1. A definition under single version 1 is registered again with a smaller context budget. What happens?** A) version 1 is updated  B) it is refused; new content needs a new version  C) it becomes version 2 automatically. Correct: B.

**Q2. Why is the active or retired state kept outside the content hash?** A) to save space  B) so activating or retiring never changes what a version means, and old runs still match their definition  C) hashes cannot include booleans. Correct: B.

**Q3. A team run fetches the specialist's card and its hash differs from the pin. What should happen?** A) use the new card  B) refresh the pin automatically  C) stop with agent_card_changed until someone reviews the change. Correct: C.

**Q4. A Locomotive analyst requests an Astro run by its ID. What should the API answer?** A) 403 forbidden  B) 404 not found  C) the run without its answer. Correct: B. A 403 would confirm the run exists.

**Q5. The API already refuses an analyst's approval. Why does the console still hide the Approve button?** A) it is the security control  B) usability: analysts do not see actions they cannot take; the API's 403 is the control  C) to save requests. Correct: B.

### 7.5 Practice / Assignment

**Owner: [SME]**

Create a task that can be completed without attending the live session. Include task, context, expected output, estimated time, success criteria and resources.

**Your input:**

**Task:** Using your own coding agent and the learner kit in the course repository, build the Session 08 checkpoint: an agent registry with validated, immutable, versioned definitions and pinned remote agents, a platform core and run API that record each run's definition and lease it to one worker, and a console with Registry and Approvals views.

**Context:** Start from your Session 07 checkpoint. Run the prompts on the Session 08 page in order (Prepare, Add the check pack, Build steps 1–4, the exercise, Verify and push, Review); the same prompts are in LEARNER_PROMPTS.md (Lesson 08). The kit gives no files this time: the platform shell is yours to extend. No model key is needed: everything runs on the mock model.

**Expected output:** your repository in the course GitLab group with the Lesson 08 check pack passing unchanged (37 tests), LESSON = 8, and the lab result: registered agents remediator, single and team; single and team completed with definition_version 1 and 0 and 2 child runs; cross_tenant_status 404; versions_of_single [1, 2] with active_single_version 1; the console at status 200 under its policy, with registry among the built components.

**Estimated time:** 2.5 hours.

**Success criteria:** definitions are schema-validated, use only known tools and cannot be rewritten under an existing version; the active version cannot be retired and a retired version cannot run; remote agents are pinned by Agent Card hash and discoverable by skill, and a changed card is refused at registration and at call time; single and team configurations complete through the same API, and each run records its definition version and hash; a second lease claim is rejected, another tenant's run returns 404, and a decision requires an operator and the current action key; the console is served at /console under a strict Content-Security-Policy, renders API data as text only and shows each identity only its tenant's runs; every API handler is asynchronous.

**Resources:** the Session 08 page, learner-kit/lessons/08 in the course repository, LEARNER_PROMPTS.md (Lesson 08), and the 7.7 reading.

### 7.6 Lesson Reflection

**Owner: [SME]**

Provide reflection questions for independent learners. These may be the same as or adapted from the live session.

**Your input:**

Use the three live-session questions (6.2), plus: 'If an agent in your systems produced a wrong answer last month, what would you need to reproduce exactly the agent that gave it?'

### 7.7 Deep Dive / Additional Resources

**Owner: [SME]**

Provide articles, videos, books, documentation, research, internal resources, tools, tutorials or examples. Distinguish Recommended / Essential from Optional / Deep Dive.

**Your input:**

**Essential:** A2A Agent Discovery, on Agent Cards and how clients find agents: https://a2a-protocol.org/latest/topics/agent-discovery/

**Essential:** OWASP Cross Site Scripting Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

**Optional / deep dive:** MDN, Content Security Policy: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP ; and on separating agent execution from the control plane: https://www.anthropic.com/engineering/managed-agents

**Optional / deep dive:** one finished implementation, the course reference at tag lesson-08 (agentic_platform/registry.py, agentic_platform/platform.py, agentic_platform/api.py and the console views) and TESTING.md; read it after building your own.

### 7.8 What's Next

**Owner: [L&D + SME]**

Define the next topic, recommended learning path, practice or next action.

**Your input:**

Next: Session 09, MCP tool gateway and policy. Recommended path: complete the 7.5 assignment first; Session 09 starts from the Session 08 checkpoint and puts every tool call behind one gateway.

## 8. Materials & Assets

**Owner: [SME]**

Indicate which assets are needed and provide them where applicable.
- Presentation**✔ the Session 08 page (https://maxvpavlov.github.io/ciklum-innovate-l3-2026/lesson-08/), with Read and Present views, an Instructor view (?instructor) and the prompts-only page**
- Speaker notes**✔ SAY sections of instructor guide 08, also shown in the page's Instructor view**
- Script**✔ instructor guide 08 (complete)**
- Examples**✔ three worked examples in 7.3**
- Case study**✔ a second business agent as a registry definition (activity 4)**
- Demo**✔ the learner kit (learner-kit/lessons/08 in the course repository); the reference tags lesson-07 → lesson-08**
- Screenshots**✔ five on the Session 08 page, from the lesson-08 checkpoint's console: Registry with a pinned specialist, Registry as an operator, a team run with a remote child, Approvals and the Overview**
- Diagrams**✔ five on the Session 08 page: registry, run service and console; registering and the lifecycle; pinning and discovery; one submission in order; the console's two layers**
- Templates**✔ the 'Read your code' questions after each build step, on the Session 08 page**
- Sample files**✔ the Lesson 08 check pack (course/labs/l08.py, tests/test_lesson08.py); no given files this lesson**
- Quiz questions**✔ five questions in 7.4**
- Practice assignment**✔ 7.5 and LEARNER_PROMPTS.md, Lesson 08**
- Additional resources**✔ 7.7**
- Other:

## 9. Content Accuracy & SME Notes

### 9.1 Important Terminology

**Owner: [SME]**

List terminology that must be used consistently.

**Your input:**

• Agent registry: the platform's catalogue of agent definitions and pinned remote agents, in agentic_platform/registry.py; platform-wide, not per tenant.

• Definition: one agent's reviewed description: kind (single, team or remediator), description, owner, allowed tools, skills, prompt and context budget in the reference; the schema refuses any other field.

• Version and content hash: a definition is stored under a name and a version number with the SHA-256 of its canonical JSON; a version's content never changes.

• Active and retired: lifecycle state kept outside the hash; one active version per agent runs by default; a retired version can no longer run or be activated.

• Skill and discovery: a named capability a definition or a card declares; single and team advertise incident-investigation, the specialist runbooks.

• Pinned card: a remote agent's Agent Card stored with its SHA-256 at registration and compared again at call time.

• Run service and Platform: agentic_platform/platform.py resolves a definition, records it in the queued run (its configuration), claims a lease and runs the agent.

• Lease: a durable, short-lived claim on one run by one worker; a second claim while it holds is refused.

• Demo identities: demo-astro (analyst), demo-operator (operator), demo-locomotive (analyst), fixed bearer strings for loopback only; Session 10 replaces them with signed tokens.

• Content-Security-Policy: the console's response header allowing scripts, styles and requests from its own origin only, and no framing.

• Error codes: the checks fix invalid_definition, unknown_tool, a message with immutable, active_version, retired_version, agent_card_changed, already_owned, 404, 409 and 403; other names (immutable_definition, run_already_owned, run_not_found, operator_required) are the reference's.

• Fixture tokens: the mock's teaching measurement (single 75, the team's supervisor 60 and each child 55 for INC-001), not tokenizer counts or cost.

### 9.2 Common Misconceptions

**Owner: [SME]**

List frequent misunderstandings. This will inform explanations, examples, knowledge checks and FAQs.

**Your input:**

• 'A new version replaces the old one.' Both stay; activation chooses which runs by default, and old runs keep the version they used.

• 'Retiring a version changes the runs that used it.' Retiring only stops future runs; the recorded version and hash stay.

• 'Checking the card once at registration is enough.' The service can change its card later; the call-time comparison catches it.

• 'Another tenant's run should be 403.' A 403 confirms the run exists; 404 reveals nothing.

• 'Hiding the button is the access control.' It is usability; the API's operator check is the control.

• 'A lease makes an effect happen once.' It stops two workers running one run at once; the Session 05 effects ledger and exact approval keep effects idempotent.

### 9.3 Important Nuances

**Owner: [SME]**

Document exceptions, limitations, risks, assumptions or cases where the recommended approach does not apply.

**Your input:**

• Agents run inside the platform's own process as a teaching compromise; production platforms separate the control plane from agent execution. Process or container isolation was not built or tested.

• The first registration of a remote card is trust on first use: nobody reviews the card the platform pins.

• The demo bearer strings are for loopback only, and every store shares one SQLite file; Session 10 brings signed tokens.

• The kit gives no files from this lesson: every console view is the learner's agent's own work, and no check opens a browser, so learners judge the views themselves.

• No check sends a team's runbooks work to the specialist, changes a card after registration or cancels a run: those are reviewed in the learner's code and in the console.

• All incident data are synthetic; tests and labs run on the mock model.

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
