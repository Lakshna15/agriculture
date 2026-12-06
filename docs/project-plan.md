# Project Plan

## Purpose

Farm2Local connects customers with farms near them and lets customers ask local farmers to
grow crops nobody nearby sells. It exists to show a complete, tested application built with
AI as the main engineering collaborator, with the author directing and checking the work at
every stage of the software development life cycle.

## Scope

**In scope**

- A web application for two roles: customers and farmers ([requirements](requirements.md)).
- The marketplace: farm profiles, products with tracked stock, radius search, reservations
  and farm experiences.
- Grow-On-Demand: crop requests, private local demand, grow offers, commitments,
  confirmation, crop updates, polls and notifications.
- Security hardening, automated tests at every level, and documentation.
- A daily analytics pipeline over a read-only snapshot of the data.
- For the course assignment: one improvement to the Grow-On-Demand journey, chosen by the
  author, plus the planning, requirements, design, testing and AI-workflow evidence the
  brief asks for.

**Out of scope** (fixed in the [master specification](ai/master-specification.md))

Payments, delivery tracking, a native mobile app, social feeds, machine-learning
predictions, AI chat features, Kubernetes, microservices, Kafka, multi-region cloud
infrastructure and deployment. The `ADMIN` role exists in the data model but has no
interface.

## Constraints

| Constraint | Source | Effect |
| ---------- | ------ | ------ |
| Everything runs locally with Docker and Node.js, no cloud account | Specification | Docker Compose for the database, backend and pipeline |
| A fixed stack: React, TypeScript, FastAPI, SQLAlchemy, PostgreSQL with PostGIS | Specification | No alternative frameworks |
| Windows Smart App Control blocks native Python libraries on the host | Discovered in Phase 1 | Python code runs only in containers |
| Built one phase at a time; the agent stops after each phase | Specification | Ten reviewable increments with written reports |
| The agent never runs Git; the author manages the repository | Specification, assignment prompt | Claude Code made no commits; the author had Antigravity make and push the assignment's commits ([prompt log](ai/prompt-log.md), B1, B2 and B6) |
| Customers' locations never reach farmers | Specification | Rounded matching locations and totals-only demand |
| Every schema change is an Alembic migration | Specification | No database rebuilds as an upgrade path |
| More than one AI model and tool, with every prompt captured | Course brief | A second model reviews at chosen points; screenshots throughout |

## Assumptions

- Farms are in the United States and enter their coordinates by hand; there is no geocoding.
- One marketplace time zone decides what "today" means (`America/New_York` by default).
- Customers and farmers use a desktop or mobile browser; no offline use.
- The data volume is that of a course project, so full daily snapshots are acceptable.
- The instructor evaluates the public repository; the application is not deployed.

## Milestones

Dates are when each phase was started, from the session transcript (UTC).

| Milestone | Started | Delivered |
| --------- | ------- | --------- |
| Phase 1: foundation | 2026-10-06 | Repository structure, Docker Compose with PostGIS, FastAPI and React shells |
| Phase 2: accounts and roles | 2026-10-08 | Registration, login, Argon2id, JWT, role checks |
| Phase 3: farms | 2026-10-08 | Farm profiles with ownership |
| Phase 4: products and search | 2026-10-10 | Products, stock history, PostGIS radius search |
| Phase 5: reservations and events | 2026-10-11 | Reservations and bookings under row locks |
| Phase 6: Grow-On-Demand | 2026-10-13 | Requests, private demand, offers, commitments |
| Phase 7: journey and notifications | 2026-10-13 | Crop updates, polls, notifications |
| Phase 8: security and testing | 2026-10-15 | Security review and fixes, browser tests |
| Phase 9: data engineering | 2026-10-15 | Application events, Airflow, dbt, DuckDB |
| Phase 10: release candidate | 2026-10-15 | Full-flow test, secrets review, documentation |
| Assignment audit | 2026-11-12 | [Assignment audit](assignment-audit.md), evidence scaffolding |
| Requirements and design | 2026-11-12 | This plan, [requirements](requirements.md), [UI design](ui-design.md), [security](security.md) |
| Improvement built and tested | 2026-11-12 | [Implementation log](implementation-log.md), [test results](testing.md) |
| Documentation and evidence | 2026-11-12 onward | README, screenshots, AI logs |
| Submission | Set by the author | Public GitHub repository |

## Risks

| Risk | Likelihood | Impact | Mitigation |
| ---- | ---------- | ------ | ---------- |
| AI writes code against an API version it remembers wrongly | High (it happened: Airflow 3, FastAPI 0.142) | Medium | Run everything; treat untested code as unfinished; pin versions |
| AI-written tests pass without proving anything | Medium (it happened once with a concurrency test) | High | Break the code on purpose and confirm the tests fail |
| Privacy leak of customer locations to farmers | Low | High | Design rule in the database; totals only; tests on responses |
| Race conditions in stock, capacity or confirmation | Medium | High | Row locks and two-connection tests |
| Local environment failures (Smart App Control, Docker crashes) | Happened twice | Medium | Containers; reversible fixes approved by the author |
| Relying on one model's judgment | High (one model built everything) | Medium | An independent second model reviews scope and code |
| Evidence lost: prompts not captured, AI history not recorded | Medium | High for the grade | Prompt log with timestamps; capture as the work happens |
| Secrets committed to the public repository | Low | High | `.env` ignored, placeholders refused, secrets scan |
| Documentation drifting from the code | Medium (three false claims were caught) | Medium | Check every claim against the code before publishing |

## Who decides what

| Decision | Made by |
| -------- | ------- |
| Scope, stack, constraints, phase order | The author (master specification) |
| Which improvement to build | The author (Option A, 2026-11-12) |
| Changes outside the project folder, such as repairing Docker | The author approves each one |
| Implementation, tests, documentation drafts | Claude Code, reviewed by the author |
| Independent review of scope and code | A second model chosen by the author |
| Personal reflection | The author, in their own words |
| Git, GitHub and submission | The author |

## Completion criteria

- Every item in the course brief is met by a file or screenshot in the repository; the
  [assignment audit](assignment-audit.md) is re-run before submission.
- All test suites pass: backend, frontend, browser and pipeline.
- The improvement meets AC-1 to AC-11 in the [requirements](requirements.md).
- The README has the six required sections, and every link resolves.
- Every prompt has a screenshot, recorded in the [evidence index](../screenshots/README.md).
- No real secret is in any tracked file.
