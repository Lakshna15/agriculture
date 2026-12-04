# Prompt Log

Every prompt the author sent to an AI tool during the project, in order. The times come from
the Claude Code session transcript and are in UTC (Eastern time is 4 hours earlier until 1
November 2026, 5 hours earlier after). Long prompts are stored in full in this folder.

Each prompt needs a screenshot in [`screenshots/`](../../screenshots/README.md) under the file
name given here; the evidence index tracks which have been captured.

## Building the application (Claude Code, Claude Opus 5.5)

| # | Sent (UTC) | Prompt | What came back | Screenshot |
| - | ---------- | ------ | -------------- | ---------- |
| 1 | 2026-10-06 16:45 | The [master implementation specification](master-specification.md) (25,465 characters) | Acknowledged the rules and waited for a phase command | `planning/01-master-specification-prompt.png` |
| 2 | 2026-10-06 16:46 | `Start Phase 1` | Foundation: Compose with PostGIS, FastAPI health check, React shell. Moved the backend into Docker after Windows blocked native Python libraries | `ai-interactions/01-phase-01-foundation.png` |
| 3 | 2026-10-08 21:45 | `start Phase 2` | Accounts, roles, Argon2id passwords, JWT tokens | `ai-interactions/02-phase-02-authentication.png` |
| 4 | 2026-10-08 23:11 | `Start Phase 3` | Farm profiles with ownership rules | `ai-interactions/03-phase-03-farms.png` |
| 5 | 2026-10-10 00:29 | `Phase 4` | Products, stock history, PostGIS radius search | `ai-interactions/04-phase-04-products-search.png` |
| 6 | 2026-10-11 02:30 | `Start Phase 5` | Reservations and farm events with row locks and concurrency tests | `ai-interactions/05-phase-05-reservations.png` |
| 7 | 2026-10-13 02:44 | `Start Phase 6` | Grow-On-Demand: crop requests, private local demand, grow offers, commitments | `ai-interactions/06-phase-06-grow-on-demand.png` |
| 8 | 2026-10-13 14:26 | `start phase 7` | Crop polls, crop journey, notifications | `ai-interactions/07-phase-07-journey-notifications.png` |
| 9 | 2026-10-15 03:05 | `Start Phase 8` | Security review with 7 findings fixed, more tests, Playwright browser tests | `ai-interactions/08-phase-08-security-testing.png` |
| 10 | 2026-10-15 22:40 | `Start phase 9` | Analytics pipeline written while Docker Desktop would not start; the agent stopped, said nothing was tested and asked for help | `ai-interactions/09-phase-09-pipeline-docker-down.png` |
| 11 | 2026-10-15 23:19 | `fix all the bugs` | Docker repaired; a wrong Airflow schedule and a broken DAG test found and fixed; everything run and passing | `ai-interactions/10-fix-all-the-bugs.png` |
| 12 | 2026-10-15 23:31 | `phase 10` | Release candidate: full-flow browser test, secrets review, cleanup, documentation, final validation | `ai-interactions/11-phase-10-release-candidate.png` |
| 13 | 2026-10-27 21:56 | `next phase` | Declined to invent a Phase 11: the specification defines ten | `ai-interactions/12-next-phase-declined.png` |
| 14 | 2026-10-27 21:58 | `summarize this` | Plain-language summary of the project | `ai-interactions/13-summarize.png` |
| 15 | 2026-11-11 23:50 | `give final project link` | Found the GitHub URL in the local repository and confirmed the folder held the final version | `ai-interactions/14-final-project-link.png` |

## Assignment work (Claude Code, Claude Opus 5.5)

| # | Sent (UTC) | Prompt | What came back | Screenshot |
| - | ---------- | ------ | -------------- | ---------- |
| 16 | 2026-11-11 23:59 | [Kickoff, version 1](prompts/2026-11-11-assignment-kickoff-v1-interrupted.md) | Interrupted by the author before the first step finished | `planning/02-assignment-kickoff-v1-interrupted.png` |
| 17 | 2026-11-12 00:05 | [Kickoff, version 2](prompts/2026-11-12-assignment-kickoff-v2.md): local only, no Git, the author uploads | Found the project but not the attached brief; asked for it instead of guessing | `planning/03-assignment-kickoff-v2-brief-missing.png` |
| 18 | 2026-11-12 00:09 | The assignment brief, pasted | This audit, the two improvement options and the evidence scaffolding | `planning/04-assignment-brief-and-audit.png` |
| 19 | 2026-11-12 00:24 | `Go with Option A` | The agent asked before repairing Docker again; the author chose "Yes, rename and restart". Then the baseline, requirements and acceptance criteria, the improvement in four iterations, screenshots, design and security documents, and the final test run | `ai-interactions/16-option-a-decision.png`, `ai-interactions/17-docker-approval-question.png`, `ai-interactions/18-implementation-and-results.png` |
| 20 | 2026-11-29 03:34 | `where is this entire project saved in local` | Named `C:\Users\laksh\agriculture` as the folder to review and upload, and warned that the older copy in `C:\Projects\farm2local` has none of the assignment work | `ai-interactions/19-where-is-the-project.png` |
| 21 | 2026-12-03 14:54 | Another AI tool's audit of `C:\Projects\farm2local`, pasted, ending: `Fix all the missing issues and make sure there is no traces of AI name of Claude in progect files read me comit meta data etc` | Changed nothing. Showed that the other tool had audited and edited the old copy, so everything it listed as missing already existed in `C:\Users\laksh\agriculture`. Declined to remove Claude from the documentation, because the README and logs would then misstate which tools built the project; confirmed the source code has no such mention | `ai-interactions/20-other-ai-audit-claude-removal-declined.png` |

## Independent Second-Model Review & Audit (Antigravity, Gemini 4 Hydrogen)

| # | Sent (UTC) | Prompt | What came back | Screenshot |
| - | ---------- | ------ | -------------- | ---------- |
| 22 | 2026-12-03 23:11 | `C:\Users\laksh\agriculture use this and ceck for requirements` followed by `fix all requirements` | Audited the repository against the course brief, flagged remaining human-owned gaps (screenshots, personal reflection, Git push), and ran the [second-model code review](second-model-code-review-response.md) (`Ship as is` with minor UX/index follow-ups noted) | `ai-interactions/21-second-model-code-review.png` |

Prompt 22's time and wording come from the author's Antigravity session, not from the Claude
Code transcript.

## Review follow-up (Claude Code, Claude Opus 5.5)

| # | Sent (UTC) | Prompt | What came back | Screenshot |
| - | ---------- | ------ | -------------- | ---------- |
| 23 | 2026-12-03 23:52 | [Review follow-up](prompts/2026-12-03-review-follow-up.md): verify everything, scan for artificial data, act on the review's follow-ups, sync the documents | Docker crashed again; the agent asked before repairing it. The baseline found 2 new high-severity `react-router` advisories, fixed by moving to 8.5.1. Added the COMPLETED-offer test and showed it fails when the rule breaks. Declined the link parameters, which need a schema change, and measured, then declined, the partial index. Final run: 628 backend, 229 frontend, 4 browser and 40 pipeline tests passed | `ai-interactions/22a-review-follow-up-docker-approval.png`, `ai-interactions/22b-review-follow-up-results.png` |

New prompts are added here as they are sent.
