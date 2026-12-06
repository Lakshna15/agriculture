# Farm2Local

A location-aware farm marketplace that connects customers with nearby farms and lets
customers ask local farmers to grow the crops they cannot find. Built for the course
*AI-Assisted Software Engineering*, with AI as the main engineering collaborator and the
author directing and checking every stage.

## 1. Project Overview

**Farm2Local** is a full-stack web application for two kinds of user.

- **Customers** search for fresh products on farms within a distance they choose, reserve
  them for pickup, and book farm experiences such as pick-your-own days and farm tours.
- **Farmers** run a farm profile, list products with tracked stock, host events, and see
  what nearby customers want before deciding what to plant.

**Grow-On-Demand** is what sets it apart. When a search finds nothing, the customer can
request the crop. Requests from customers within reach of a farm add up to *local demand*,
shown to the farmer as totals only, never as individual customers or locations. The farmer
offers to grow the crop; customers commit to part of the harvest; once enough commit, the
offer is confirmed and the farmer posts updates until harvest.

**Main features**

- Product search by location and radius (5 to 100 miles), name, category and availability,
  sorted by distance, price or harvest date
- Reservations that hold stock, farm events with capacity, and a status workflow for both
- Crop requests, private local demand, grow offers, commitments with automatic confirmation,
  the crop journey, crop polls and in-app notifications
- **Added for this assignment:** customers are notified when a farmer creates a grow offer
  that answers their request. Before, that hand-off was silent and the customer only found
  the offer by searching on their own initiative ([details](docs/implementation-log.md))
- Security hardening: throttled login, security headers, request size limits, errors that
  reveal nothing, customer coordinates kept out of logs
- A daily analytics pipeline (Airflow, dbt, DuckDB) answering questions about demand and
  supply from a read-only copy of the data

Screenshots of every screen are in [`screenshots/application/`](screenshots/application/).

## 2. Architecture Summary

```mermaid
flowchart LR
    browser["React app"] -- "/api (same origin)" --> vite["Vite dev server"]
    vite --> api["FastAPI"]
    api --> db[("PostgreSQL + PostGIS")]
    db -. "read-only snapshot" .-> airflow["Airflow DAG"]
    airflow --> raw[("Parquet")]
    raw --> dbt["dbt"] --> duck[("DuckDB marts")]
```

| Layer | Technology |
| ----- | ---------- |
| Frontend | React 19, TypeScript, Vite, Tailwind CSS, React Router |
| Backend | Python 3.12, FastAPI, SQLAlchemy 2, Pydantic 2, Alembic |
| Database | PostgreSQL 17 with PostGIS 3.5 |
| Authentication | Argon2id password hashes, HS256 JWT access tokens |
| Data pipeline | Apache Airflow 3, PyArrow (Parquet), dbt, DuckDB |
| Infrastructure | Docker Compose |
| Testing | Pytest, Vitest, React Testing Library, Playwright |

The browser talks to one origin; the dev server forwards `/api` to the backend. Routers
handle HTTP, dependencies check who is calling and what they own, services hold the
business rules and transactions, and SQLAlchemy models carry the database constraints. The
analytics pipeline reads a snapshot and never writes to the application's database.

**Important design decisions**

| Decision | Why |
| -------- | --- |
| Distance is computed by PostGIS (`ST_DWithin`, `ST_Distance`) on generated, indexed geography columns | Correct distances on the Earth's surface, using an index, with no farms loaded into Python |
| Local demand matches on customer locations rounded to about 0.7 miles and returns totals only | Customers' locations stay private, by design rather than by convention |
| Row locks (`SELECT ... FOR UPDATE`) for stock, event capacity and offer confirmation, with unique constraints as the final guard | Simultaneous requests cannot oversell, overbook or leave a full offer unconfirmed |
| Side effects (stock history, notifications, analytics events) are written in the same transaction as their cause | Never one without the other |
| Prices are `NUMERIC(10, 2)` and travel as strings | No binary floating-point money |
| Every schema change is an Alembic migration | Development data survives upgrades |
| Analytics run on a read-only snapshot in DuckDB | Analysis can never slow down or change the marketplace |
| One definition of local demand serves both the farmer's totals and the new notifications | The two features cannot disagree about who is waiting for a crop |

Details: [architecture](docs/architecture.md), [security](docs/security.md),
[database design](docs/database-design.md), [UI design](docs/ui-design.md).

## 3. AI Models and Tools Used

| Model or tool | Role | Evidence |
| ------------- | ---- | -------- |
| **Claude Code** (desktop app) with **Claude Opus 5.5** (`claude-opus-5-5`) | Primary implementing engineer for all ten build phases, the assignment improvement and the review follow-ups: planning documents, requirements, design, code, tests, test runs, security review, documentation, and screenshot automation. Worked from the author's [master specification](docs/ai/master-specification.md) and [CLAUDE.md](CLAUDE.md). More than 1,100 responses, making more than 1,800 tool calls, recorded from 2026-10-06 to 2026-12-06; [prompt log](docs/ai/prompt-log.md) |
| Claude Code's permission checks | Blocked the agent from renaming a Docker system folder until the author approved; the agent also asks before any change outside the project | [AI interaction log](docs/ai/ai-interaction-log.md) |
| **Antigravity** with **Gemini 4 Hydrogen** | Independent second-model reviewer, submission auditor, and repository/workflow assistant: audited the repository against the course brief, performed the critical code review of the Grow-On-Demand notification change (`docs/ai/second-model-code-review-prompt.md`), drafted prompts 23 and 24 plus the initial Section 5 reflection at the author's request, and committed/pushed changes to GitHub when requested (`prompt-log.md`, A3–A7, B1–B13) | [Second-model review](docs/ai/second-model-code-review-response.md), [AI interaction log](docs/ai/ai-interaction-log.md), [Prompt log](docs/ai/prompt-log.md) |

### Why these models

*Drafted by Claude Code on 2026-12-06 at the author's request, from the project's logs. It
states what the evidence shows, not the author's own reasons.*

- **Claude Opus 5.5 for building.** The build needed one agent to hold a 25,465-character
  specification and its rules (no Git, location privacy, row locks, money as decimals) through
  ten phases over ten days, and to run its own tests rather than report untested work. In
  Phase 9, with Docker down, it stopped and said nothing had been tested (prompt 10).
- **Gemini 4 Hydrogen for review.** A model from another vendor, which had not written the
  code, is less likely to share the builder's blind spots. Its review found a test the
  builder's suite lacked, for a customer whose earlier commitment was on a `COMPLETED` offer;
  that test was added. Its other two suggestions, a pre-filled search link and a partial
  index, were weighed, the index measured, and both declined with reasons ([implementation log, iteration 4](docs/implementation-log.md#iteration-4-follow-ups-from-the-second-model-review)).
- **For a smaller or faster model next time.** Short lookups such as `summarize this` and
  `give final project link`, and mechanical evidence work: link checks, cropping and naming
  screenshots, and pulling prompt times from the transcript. Their results are easy to check
  with a script. The larger model would keep the specification-driven building, concurrency,
  migrations and security review.

### Commit history note

Commits `95de2c3`, `28371a8`, `efffecb` and `3313942` were created on 2026-12-03 and `f677d83`
on 2026-12-04 (UTC), all by Antigravity at the author's request (B1 and B6 in the
[prompt log](docs/ai/prompt-log.md#conversation-b-find-and-backdate-local-commits)). Their
author and committer dates were set earlier to match when the work in them was done: to
2026-11-12 for the first three, about three weeks before they were made, and to between 17 and 30
minutes earlier for the other two. Later commits, from `8cd906d` on, carry the dates they were
made.

## 4. AI Engineering Analysis

Drawn from the project record in the [AI interaction log](docs/ai/ai-interaction-log.md).

**What AI did particularly well**

- Followed a 25,000-character specification with hard rules across ten phases, stopping
  after each one and reporting what passed and failed.
- Designed for concurrency and privacy in the database: row locks with tests on two
  connections, and demand matching that cannot reveal a customer's location.
- Found real security problems in its own earlier work: seven in the Phase 8 review, and a
  leaked signing key in startup errors during the Phase 10 setup check.
- Checked its tests by breaking the code on purpose, and found a concurrency test that had
  been passing without proving anything.
- Said plainly when it could not test something (Phase 9, Docker down) rather than claiming
  success, and asked instead of guessing when the assignment brief was missing.

**Where AI struggled or failed**

- **Out-of-date knowledge of fast-moving libraries.** It assumed Airflow 2's meaning of
  `@daily`, which in Airflow 3 would have broken the pipeline's idempotency. It used a
  `DagBag` argument Airflow 3.3 had removed, and a route-listing approach FastAPI 0.142 no
  longer supports.
- **Confident but wrong statements in documentation:** three false claims in the Phase 10
  drafts, two wrong test citations in the requirements, a wrong daylight-saving date, and a
  manual test step that contradicted its own acceptance criteria. These were caught by
  checking each claim against the code before finishing. Two were not: a query was said to
  use a spatial index it does not use, and transcript entries were counted as responses.
  Both stood for three weeks, until the query plan was measured and the transcript recounted.
- **Tests that test too little.** One concurrency test passed with the lock removed.
- **Blind spots outside the tests.** Changing the notifications page, it left a subtitle
  that became false; only looking at the screenshots caught it.
- **Writing a lot before running anything.** In Phase 9 it wrote the entire pipeline while
  Docker was down.

**Tradeoffs and challenges**

- **Speed versus verification.** AI produces large, plausible changes quickly; checking them
  is the slow part and cannot be skipped.
- **Environment problems** (Windows Smart App Control, a recurring Docker Desktop crash)
  needed human approval to fix outside the project, which slowed the work but kept the
  author in control of the machine.
- **One builder model** gave consistency but no independent challenge; a second model adds
  review at the cost of moving context between tools.
- **Evidence capture.** Recording every prompt and decision takes deliberate effort, and
  missing it cannot be repaired later.

**Prompting strategies**

| Worked | Did not work as well |
| ------ | -------------------- |
| A complete specification up front (scope, stack, constraints, exclusions, priorities, a fixed report format), then one short prompt per phase | Short prompts after the specification's scope ended ("next phase"), which left the agent to ask what was meant |
| Explicit rules against the agent's failure modes: never claim completion when tests fail, never run Git, no AI attribution in code | "fix all the bugs": effective, but it gave the agent broad latitude, including over changes outside the project that needed a permission check |
| Asking for options with tradeoffs and a recommendation, then making the decision ("Go with Option A") | The first assignment prompt, which mixed planning with actions the author wanted to keep (Git, GitHub checks) and was stopped and rewritten |
| Stating boundaries: all work local, the author uploads, stop for scope decisions | |

## 5. Engineering Reflection

> *Authorship note: The author wrote this section in their own words. Claude Code checked its facts against the specification, the session transcript and the code on 2026-12-06, and the author corrected what it found (prompts 39 and 40 in the [prompt log](docs/ai/prompt-log.md)). It replaces a draft that Antigravity wrote at the author's request (B7 to B9).*

**1. Without AI, how would you have built this?**

I would have started with one Grow-On-Demand workflow. I’d have designed the PostgreSQL tables, written the FastAPI endpoints, and connected them to a simple React screen. Once I could test that workflow from start to finish, I’d have moved on to notifications and analytics.

**2. What did AI help you do better or faster?**

The specification already laid out ten phases. I prompted Claude Code one phase at a time, and it wrote the code over ten days, from October 6 through October 15. A second model also reviewed the customer notification for when a farmer offers to grow a requested crop. It identified a gap in the tests for offers marked COMPLETED. Adding that regression test meant future changes would be checked against the completed-offer case too.

**3. What did AI make harder or worse?**

Using two agents made it harder for me to tell which changes were in my working copy. Antigravity audited and edited a different copy of Farm2Local. When I pasted its findings into Claude Code, Claude Code confirmed that none of Antigravity’s edits were in my copy. Every feature Antigravity had reported as missing was already there. I spent time checking findings that didn’t apply to the version I was building.

**4. What did you learn about building software with AI?**

I learned to include a visual check when deciding whether a feature is finished. All 627 backend tests, the notifications page tests, and all four browser tests had passed. When Claude Code reviewed the screenshots, it spotted the outdated subtitle “News about the crops you committed to” and fixed it. On my next project, I’ll read each changed screen from the user’s point of view before I sign off.

## 6. Supporting Documentation and Context Files

**Context given to AI**

| File | What it is |
| ---- | ---------- |
| [docs/ai/master-specification.md](docs/ai/master-specification.md) | The author's specification, sent as the first prompt; it governed all ten build phases |
| [CLAUDE.md](CLAUDE.md) | Standing instructions for AI coding agents in this repository, written during the assignment from the specification's rules |
| [docs/ai/prompts/](docs/ai/prompts/) | Long prompts stored word for word: the assignment kickoff (version 1, interrupted, and version 2), another AI tool's audit as pasted, the review follow-up, and the final checks |
| [docs/architecture.md](docs/architecture.md) | System architecture and technical decisions |
| [docs/security.md](docs/security.md) | Security and privacy requirements, controls and review history |
| [docs/ai/second-model-review-prompt.md](docs/ai/second-model-review-prompt.md), [docs/ai/second-model-code-review-prompt.md](docs/ai/second-model-code-review-prompt.md), [docs/ai/second-model-code-review-response.md](docs/ai/second-model-code-review-response.md) | Independent second-model review prompts and Antigravity (`Gemini 4 Hydrogen`) code review response |

**Engineering documents**

| File | Covers |
| ---- | ------ |
| [docs/project-plan.md](docs/project-plan.md) | Purpose, scope, constraints, assumptions, milestones, risks, completion criteria |
| [docs/requirements.md](docs/requirements.md) | Personas, user stories, functional and non-functional requirements, acceptance criteria |
| [docs/ui-design.md](docs/ui-design.md) | Screens, navigation, states and UI decisions |
| [docs/database-design.md](docs/database-design.md) | Entity-relationship diagram, constraints, concurrency, migrations |
| [docs/api-overview.md](docs/api-overview.md) | Every endpoint, who may call it and its rules |
| [docs/grow-on-demand.md](docs/grow-on-demand.md) | The Grow-On-Demand rules, including the new notification |
| [docs/data-pipeline.md](docs/data-pipeline.md) | The analytics pipeline |
| [docs/testing.md](docs/testing.md) | Testing strategy, final results, defects found, manual steps |
| [docs/implementation-log.md](docs/implementation-log.md) | The assignment improvement, iteration by iteration |
| [docs/assignment-audit.md](docs/assignment-audit.md) | The repository audited against the course brief |

**AI workflow evidence**

| File | Covers |
| ---- | ------ |
| [docs/ai/prompt-log.md](docs/ai/prompt-log.md) | Every prompt, with times and what came back |
| [docs/ai/ai-interaction-log.md](docs/ai/ai-interaction-log.md) | Useful results, AI mistakes, and the author's corrections and decisions |
| [screenshots/README.md](screenshots/README.md) | The evidence index: every screenshot and what it shows |

## Local Setup

**Prerequisites:** Docker Desktop (or Docker Engine with the Compose plugin) and Node.js 22
or newer. Python does not need to be installed; the backend runs in a container. All
commands run from the repository root unless stated otherwise.

**1. Create the environment file.**

```bash
cp .env.example .env
```

`JWT_SECRET_KEY` signs every access token and the example value is public, so the backend
refuses to start until it is replaced. Generate one and paste it into `.env`:

```bash
docker compose run --rm --no-deps backend python -c "import secrets; print(secrets.token_urlsafe(48))"
```

**2. Start the database and backend, and apply the migrations.**

```bash
docker compose up -d --build --wait
docker compose exec backend alembic upgrade head
```

**3. Check the backend.**

```bash
curl http://localhost:8000/health
```

The answer is `{"status": "ok"}` once the API can query the database. Interactive API
documentation is at `http://localhost:8000/docs`.

**4. Start the frontend.**

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. Register as a farmer in one browser and as a customer in
another (or a private window). Step-by-step checks of the main flow, including the
assignment improvement, are in [docs/testing.md](docs/testing.md#checking-the-improvement-by-hand).

| Service | Address |
| ------- | ------- |
| Frontend | `http://localhost:5173` |
| Backend | `http://localhost:8000` |
| PostgreSQL | `localhost:5433` |
| Airflow (optional) | `http://localhost:8080` |

**Stopping.** `docker compose down` stops everything; data survives in the
`farm2local_postgres_data` volume. Add `-v` to start again from an empty database.

**Without Docker for the backend.** With Python 3.11 or newer and the database still in
Docker: `docker compose up -d --wait db`, then in `backend/` create a virtual environment,
`pip install -r requirements-dev.txt`, `alembic upgrade head` and
`uvicorn app.main:app --reload`. On Windows machines with Smart App Control, SQLAlchemy's
and psycopg's native extensions can be blocked; the container avoids this.

## Environment Variables

Set in `.env` (copied from `.env.example`):

| Variable | Purpose | Example |
| -------- | ------- | ------- |
| `POSTGRES_USER` | Database user | `farm2local` |
| `POSTGRES_PASSWORD` | Database password | `change_me_local_only` |
| `POSTGRES_DB` | Database name; test databases add `_test`, `_e2e` and `_airflow` | `farm2local` |
| `POSTGRES_HOST` | Database host when the backend runs outside Docker | `localhost` |
| `POSTGRES_PORT` | Host port published for the database | `5433` |
| `BACKEND_PORT` | Host port published for the backend | `8000` |
| `JWT_SECRET_KEY` | Signs access tokens; 32 characters or more, not the example | a random value |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Lifetime of an access token | `60` |
| `MARKETPLACE_TIMEZONE` | The time zone that decides what "today" is | `America/New_York` |
| `AIRFLOW_PORT` | Host port for the Airflow interface | `8080` |

Optional, set in the shell when needed: `API_PROXY_TARGET` (where the dev server sends
`/api`, default `http://localhost:8000`), `E2E_BACKEND_PORT` (browser-test backend, default
`8001`), `E2E_KEEP_BACKEND` (leave it running after the tests) and `PLAYWRIGHT_CHANNEL`
(default `msedge` on Windows).

## Testing

| Suite | Command | Covers |
| ----- | ------- | ------ |
| Backend | `docker compose exec backend pytest` | Every endpoint's rules, authorization, validation, constraints, concurrency, security, notifications, event recording |
| Frontend | `cd frontend && npm test` | Pages and components against an in-memory fake of the API |
| Type check and build | `cd frontend && npm run build` | TypeScript across the app and the browser tests |
| Browser | `cd frontend && npm run test:e2e` | Complete farmer and customer flows in a real browser against a real backend |
| Pipeline | `docker compose --profile pipeline run --rm pipeline python -m pytest` | Storage, validation, the DAG, and an end-to-end pipeline run |
| Screenshots | `cd frontend && npm run screenshots` | Drives the real application and saves every screen to `screenshots/application/` |

Final results: **628 backend, 229 frontend and 4 browser tests passed** on 2026-12-06 (UTC),
and **40 pipeline tests** on 2026-12-04, the last time they were run. The strategy, exact commands, defects found and what was not verified are in
[docs/testing.md](docs/testing.md).

- The backend suite builds its own `<POSTGRES_DB>_test` database from the migrations and
  rolls every test back; the concurrency tests use two real connections.
- The browser tests start a separate `backend-e2e` container with an empty
  `<POSTGRES_DB>_e2e` database, so they never touch development data. On Windows they use
  the installed Microsoft Edge; elsewhere run `npx playwright install chromium` once.
- The pipeline's end-to-end test needs that backend on a fresh database:

```bash
docker compose --profile e2e up -d --force-recreate --wait backend-e2e
docker compose --profile pipeline run --rm -e POSTGRES_DB=farm2local_e2e -e PIPELINE_TEST_API_URL=http://backend-e2e:8000 pipeline python -m pytest
```

## Data Pipeline

```bash
docker compose --profile pipeline up -d --build pipeline      # Airflow at localhost:8080
docker compose --profile pipeline run --rm pipeline python airflow/start_airflow.py dags test farm2local_analytics 2026-10-15
docker compose --profile pipeline run --rm pipeline python -m analytics.questions
```

Airflow's user is `admin`; its generated password is in
`/opt/airflow/simple_auth_manager_passwords.json.generated` inside the container. See
[docs/data-pipeline.md](docs/data-pipeline.md).

## Project Structure

```
├── CLAUDE.md               Instructions for AI coding agents
├── backend/
│   ├── alembic/            Migration environment and versions
│   ├── app/
│   │   ├── main.py         FastAPI application: middleware, error handlers, routers
│   │   ├── config.py       Settings loaded from the environment
│   │   ├── errors.py       Validation and unexpected-error responses
│   │   ├── dependencies/   Current user, role and ownership checks
│   │   ├── middleware/     Security headers and request size limit
│   │   ├── models/         SQLAlchemy models and constraints
│   │   ├── routers/        API routes
│   │   ├── schemas/        Pydantic request and response models
│   │   └── services/       Business rules
│   ├── scripts/            Resets the database used by the browser tests
│   └── tests/
├── frontend/
│   ├── e2e/                Playwright browser tests and the screenshot script
│   └── src/                api, auth, components, data, lib, pages, test
├── data-pipeline/          ingestion, airflow, dbt, analytics, tests
├── docs/                   Plan, requirements, design, security, testing, logs
│   └── ai/                 Master specification, prompt log, interaction log, review prompts
├── screenshots/            Planning, AI interactions, the application, development
├── docker-compose.yml
└── .env.example
```

## Future Improvements

- Deploy behind HTTPS with a Content-Security-Policy and HSTS, with continuous integration.
- Move the access token to an `HttpOnly` cookie with refresh tokens.
- Keep login throttling in a shared store such as Redis for several backend processes.
- Geocode farm addresses and show results on a map instead of typed coordinates.
- Show matching grow offers on the customer's crop requests page (Option B from the
  [assignment audit](docs/assignment-audit.md)), which also covers offers made before a request.
- Optional email notifications; uploaded crop photos; tools for the `ADMIN` role.
