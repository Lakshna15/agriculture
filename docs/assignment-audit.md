# Assignment Audit

An audit of this repository against the course brief *Final Project: AI-Assisted Software
Engineering*, written on 2026-11-12 at the start of the assignment work. The
[final check](#final-check) at the end records where each requirement stands now.

## Starting point

- **Application:** Farm2Local, built between 2026-10-06 and 2026-10-15 in ten phases with
  Claude Code, following the author's [master specification](ai/master-specification.md).
- **Baseline:** the folder `C:\Users\laksh\agriculture` matched Git commit `b2dc970` with no
  uncommitted changes when last checked on 2026-11-11. Everything changed after that is
  assignment work. (No Git commands are run during the assignment; the author manages Git.)
- **The two copies.** The application was built in `C:\Projects\farm2local` and copied here
  for GitHub. On 2026-11-11 the two were identical apart from one `.gitignore` line
  (`.claude/`) added here.

**Verified** means a command was run and its result observed. **Documented** means the
claim appears in a file but was not re-checked for this audit.

| Evidence | Last verified | How |
| -------- | ------------- | --- |
| Backend tests: 614 passed | 2026-10-15 | `docker compose exec backend pytest`, on code identical to this folder |
| Frontend tests: 227 passed; type-checked build | 2026-10-15 | `npx vitest run`, `npm run build` |
| Browser tests: 4 passed, including every step of both user flows | 2026-10-15 | `npx playwright test` |
| Pipeline: 40 tests passed; `dbt build` PASS=137 | 2026-10-15 | `pytest` in the pipeline container; `airflow dags test` |
| Documented setup works | 2026-10-15 | Compose with `.env.example`, key generation, migrations, `/health`, `npm ci`, dev server and proxy |
| No real secrets in tracked files | 2026-10-15 | Case-insensitive scan of every project file |
| This folder runs as well | **Not yet** | Re-run planned as the implementation baseline |
| Repository is public | **Not checked** | Left to the author, as requested |

## Requirement by requirement

### 1A. A complete application

| Requirement | Evidence | Status |
| ----------- | -------- | ------ |
| A functional web, mobile or desktop application | `backend/`, `frontend/`, `data-pipeline/`; [README](../README.md) features; the tests above | **Met** (verified 2026-10-15) |
| Shows prompt, context, spec and loop engineering and model selection | The master specification sets scope, stack, constraints, phase control, a daily inspect-plan-implement-test-review protocol and a report format. Ten short phase prompts drove it. | **Exists but undocumented.** The spec lived only in the chat; it is now saved in [docs/ai/](ai/master-specification.md). No document yet explains the practices or why one model was used. |

### 1B. More than one AI model and tool

| Requirement | Evidence | Status |
| ----------- | -------- | ------ |
| More than one model and tool, each with a role | The session transcript records one model for all 1,749 of its assistant entries (replies, tool calls and reasoning steps): **Claude Opus 5.5** (`claude-opus-5-5`) in the Claude Code desktop app. The author plans to use **Antigravity** to upload to GitHub. | **Gap.** Only one model is evidenced. Planned: a second model as an independent reviewer at chosen checkpoints (see [the review prompt](ai/second-model-review-prompt.md)), plus any other tools the author actually used, once named. |

### 1C. AI across the six SDLC areas

| Area | What the brief asks | Evidence now | Gap |
| ---- | ------------------- | ------------ | --- |
| 1. Planning | Purpose, scope, constraints, assumptions, a full plan | The master specification: purpose, stack, 10 phases, constraints, exclusions, priorities | No plan document in the repository; milestones, risks and assumptions are not written up |
| 2. Requirements | Functional and non-functional requirements, personas, user stories | Functional requirements are implied by the spec's phases; some non-functional ones exist (security, privacy, money as decimals) | **No personas, no user stories**, no requirements document, no acceptance criteria |
| 3. System and UI design | System design, UI/UX plan, design decisions | [architecture.md](architecture.md), [database-design.md](database-design.md), [api-overview.md](api-overview.md), [grow-on-demand.md](grow-on-demand.md), with Mermaid diagrams | **No UI/UX document:** screens, navigation, empty/loading/error states and why are not written down |
| 4. Implementation | AI generated and refined the app across iterations | Ten phases, each ending in a completion report; real bugs found and fixed (see [the interaction log](ai/ai-interaction-log.md)) | The iterations are in the chat, not the repository; the repository's 5 commits do not show them |
| 5. Testing | Strategy, manual and/or automated tests, verification | 614 + 227 + 4 + 40 automated tests; a testing table in the README and architecture doc | **No testing strategy or results document**; no manual test steps |
| 6. Documentation | Clear, professional documentation | README with 16 sections; five guides in `docs/` | The README lacks the six sections the brief requires (below) |

### 2. Evidence of the AI-assisted workflow

| Required evidence | Status |
| ----------------- | ------ |
| Screenshots of **all** prompts | **Gap.** No screenshots exist. The 18 prompts so far are listed with times in [the prompt log](ai/prompt-log.md) so each can be found and captured. |
| Iterations: improving prompts, handling bugs, results | **Partly.** Recorded in the chat and now summarized in [the interaction log](ai/ai-interaction-log.md); screenshots needed |
| Where AI produced useful results | Logged (for example, the concurrency tests and the security review) |
| Where AI made mistakes or misled | Logged: about 20 real cases, from a wrong Airflow schedule to false claims in documentation drafts |
| Where the author questioned, corrected or rejected AI | **Thin.** Few explicit human corrections are on record: the scope and phase controls in the spec, "fix all the bugs", the interrupted-and-revised kickoff prompt. The assignment work is the chance to add real ones, starting with the scope decision below. |

### 3. Submission contents

| Item | Status |
| ---- | ------ |
| Public GitHub repository | Exists at github.com/Lakshna15/agriculture; public access not checked (author's step) |
| All source code and assets | Present |
| `/screenshots` folder | **Missing** (created with this audit, empty) |
| README.md with the six required sections | **Missing all four AI sections.** Has Project Overview; "System Architecture" exists but not as "Architecture Summary"; no AI Models and Tools Used, AI Engineering Analysis or Engineering Reflection; doc links exist but no "Supporting Documentation and Context Files" section |
| `architecture.md` | Present |
| `security.md` | **Missing** as a file; the content is spread over the README and architecture doc |
| `CLAUDE.md` or equivalent | **Missing.** The real agent context was the master specification, now saved in `docs/ai/`. Note: `.gitignore` excludes `.claude/`, so context files must not be put there. |

### 4. Grading categories

| Category | Strongest evidence | Weakest point |
| -------- | ------------------ | ------------- |
| Prompt quality | The master specification and its daily protocol | The phase prompts are one-liners; their quality depends on the spec, which needs explaining |
| Engineering rigor | Tests, concurrency proofs, migrations, security review | Not yet described as decisions the author made |
| AI orchestration | None yet beyond one model | Needs a second model with a defined role, used and recorded |
| System completeness | All SDLC areas have artifacts except requirements and UI design | Personas, user stories, UI design, test results |
| Critical reflection | Real AI mistakes are on record | Needs the author's own observations |

## The Grow-On-Demand journey, as it works today

Traced through the code and observed in the full-flow browser test on 2026-10-15:

1. **Search finds nothing.** A customer searches for "bok choy". The page says *No nearby
   farms currently have this crop* and offers **Request this crop**
   (`frontend/src/pages/customer/ProductSearchPage.tsx`).
2. **Request.** The request form opens with the crop and the remembered location filled in.
   `POST /api/crop-requests` saves it and the request shows as **Open**
   (`CropRequestsPage.tsx`, `backend/app/services/crop_requests.py`).
3. **Farmer sees demand.** The farmer's Grow-On-Demand page shows *Bok Choy, 1 customer
   interested, 2 bunch/week*: totals only, matched with the request's rounded location and
   travel radius (`GET /api/demand`).
4. **Farmer responds.** The farmer creates a grow offer from that row
   (`create_grow_offer` in `backend/app/services/grow_offers.py`). **Nobody is told.** The
   service records an analytics event and nothing else.
5. **The customer's next action is left to chance.** The request still says **Open**, with
   no link to offers (`CropRequestsPage.tsx` has none). Notifications go only to customers
   who have *already committed* to an offer (`notify_committed_customers`). To find the
   offer, the customer must think to open Grow offers, enter a location, search and join
   (`GrowOffersPage.tsx` reads nothing from the page that sent them there). The browser
   test had to do exactly that.

The loop breaks at its most important hand-off: the farmer has answered the demand, and the
customer who created it does not find out.

## Two candidate improvements

### Option A: tell requesters when a farmer answers (push)

When a grow offer is created, notify each customer with an **open request for that crop
whose travel radius reaches the farm** and who has not already joined an offer for it: the
same rule the demand endpoint uses. The notification names the farm and crop, and links to
Grow offers.

- **Who benefits.** Customers learn about the offer without checking back; farmers reach
  their minimum sooner. The effect is measurable in the existing pipeline
  (`customers_who_requested_first` in `mart_crop_commitment_conversion`).
- **Tradeoffs.** A schema change: a new notification type means an Alembic migration that
  alters a CHECK constraint. More notifications: one per offer per matching customer, so a
  farmer making several offers for one crop sends several. Requests created *after* the
  offer get nothing. Privacy must hold: matching runs on the server with the rounded
  location, and the farmer never learns who was told.
- **Tests.** Backend: who is and is not notified (crop, radius, cancelled requests, covered
  requests, other customers, the farmer); nothing sent if offer creation fails; the
  migration upgrades and downgrades. Frontend: the notification's link. Browser: the full
  flow gains a step where the customer is notified before joining.

### Option B: show the answering offers on "My crop requests" (pull)

Each open request shows the joinable offers for that crop within the customer's own travel
radius, such as *1 grow offer nearby: View offers*. The link opens Grow offers with the
crop and the request's location filled in, already searched.

- **Who benefits.** Customers see their next step exactly where they track the request,
  including offers made before the request. No new notifications, no schema change.
- **Tradeoffs.** It only helps customers who come back to the page. It adds a distance
  subquery to the requests list. It must apply exactly the offer-search rules (status,
  harvest date, distance) or the count and the search will disagree.
- **Tests.** Backend: the count for each rule (distance, crop, status, harvest date,
  cancelled request). Frontend: the badge, the empty case, the pre-filled search. Browser:
  the customer goes from the request to the joined offer in two clicks.

### Recommendation

**Option A.** The failure in the journey is that the customer is never told the demand was
answered, and only a notification reaches a customer who does not come back. It reuses the
notification system and the demand-matching rule, and it is measurable with the existing
analytics. Option B is smaller and has no migration, and the two combine well: B is a
natural follow-up. This is the author's decision.

## Final check

Re-checked on 2026-11-12 after the improvement was built, on 2026-12-04 (UTC) after the
second-model review's follow-ups ([implementation log, iteration 4](implementation-log.md#iteration-4-follow-ups-from-the-second-model-review)),
and on 2026-12-06 (UTC) before submission (prompt 42 in the [prompt log](ai/prompt-log.md)).
**Done** means the evidence is in this folder; **Author** means it depends on something only
the author can supply; **Partly** means some of the evidence is here and the rest is the
author's to add.

| Brief requirement | Evidence | Status |
| ----------------- | -------- | ------ |
| A complete, functional application | The application. On 2026-12-06: 628 backend, 229 frontend and 4 browser tests passed, with `alembic check` and `npm audit` clean, and the three fault-injection checks run again and reverted. The 40 pipeline tests, pyflakes and pip-audit last ran on 2026-12-04 ([testing](testing.md)) | Done |
| Prompt, context, spec and loop engineering, model selection | [Master specification](ai/master-specification.md), [CLAUDE.md](../CLAUDE.md), phase prompts in the [prompt log](ai/prompt-log.md), README section 4. README section 3, "Why these models", was drafted by Claude Code from the logs at the author's request and says so | Done; **Author:** may replace the model reasons with their own |
| More than one AI model and tool, with roles | Claude Code (`Claude Opus 5.5`) for building and Antigravity (`Gemini 4 Hydrogen`) for independent code review, submission audit, prompt drafting (23–24), and Git commits/pushes ([review response](ai/second-model-code-review-response.md)); its follow-ups acted on or declined with reasons in the [implementation log](implementation-log.md#iteration-4-follow-ups-from-the-second-model-review). The backdated commit dates are disclosed in README section 3 | Done |
| 1. Planning | [Project plan](project-plan.md) | Done |
| 2. Requirements: functional, non-functional, personas, user stories | [Requirements](requirements.md) | Done |
| 3. System and UI design, decisions | [Architecture](architecture.md), [UI design](ui-design.md), [database](database-design.md), [security](security.md) | Done |
| 4. Implementation over iterations | [Implementation log](implementation-log.md); the ten phases in the [prompt log](ai/prompt-log.md) | Done |
| 5. Testing strategy, tests, verification | [Testing](testing.md): strategy, results, defects, manual steps | Done |
| 6. Documentation | README and `docs/` | Done |
| Screenshots of all prompts | 64 prompts: 44 in Claude Code and 20 in Antigravity. Captured: prompts 1 to 7, 9 to 11, 14 and 24, in 44 specification images (`planning/01-master-specification/`) and 82 conversation images (`ai-interactions/`); for prompts 8 and 12 the replies are captured but not the prompts. Not captured: Claude Code prompts 13, 15 to 23 and 25 to 44, and all 20 Antigravity prompts. Each has a file name in [the evidence index](../screenshots/README.md) | **Partly.** **Author:** capture the rest |
| Iterations, useful results, AI mistakes, corrections | [AI interaction log](ai/ai-interaction-log.md), [implementation log](implementation-log.md) | Done; author may add their own |
| `/screenshots` folder, organized and named | `planning/` (44 images), `ai-interactions/` (82), `application/` (20 real screens), `development/` (empty: four optional images, with the commands for three in the [implementation log](implementation-log.md#rerun-of-the-fault-injection-checks-2026-12-06)) | Done; development images optional |
| README: Project Overview, Architecture Summary | README sections 1 and 2 | Done |
| README: AI Models and Tools Used | README section 3: both tools and their roles, "Why these models", and the commit history note | Done |
| README: AI Engineering Analysis | README section 4, drawn from the logs | Done; **Author:** review and edit |
| README: Engineering Reflection | README section 5, written by the author and fact-checked by Claude Code on 2026-12-06 (prompts 39 and 40 in the [prompt log](ai/prompt-log.md)); it replaced Antigravity's earlier draft (B7 to B9). An authorship note at the top of the section says so | Done |
| README: Supporting Documentation and Context Files | README section 6; `architecture.md`, `security.md`, `CLAUDE.md` and the others present | Done |
| Public GitHub repository | https://github.com/Lakshna15/agriculture opens without signing in (HTTP 200 on 2026-12-06). GitHub's `main` is at `c5bf141`; the changes made since, for prompts 33 to 44, are committed locally (`b5713f1` and the commit after it) but not pushed | **Author:** push |
