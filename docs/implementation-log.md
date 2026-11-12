# Implementation Log

How the assignment improvement was built, one iteration at a time. The feature tells
customers when a farmer creates a grow offer that answers their crop request; the
requirements are FR-30 to FR-34 and AC-1 to AC-11 in [requirements.md](requirements.md).
All work was done on 2026-11-12 with Claude Code (Claude Opus 5.5) in
`C:\Users\laksh\agriculture`; no Git commands were run.

The ten phases that built the application before this are summarized in the
[prompt log](ai/prompt-log.md) and the [AI interaction log](ai/ai-interaction-log.md).

## Decision: which improvement

- **Options.** A: notify requesters when a matching offer is created. B: show matching
  offers on the customer's crop requests page. Both are described in the
  [assignment audit](assignment-audit.md).
- **AI recommendation.** A, because only a notification reaches customers who do not come
  back to check.
- **Author's decision.** Option A (prompt 19, 2026-11-12 00:24 UTC). The second-model
  review of the options had not been run when the decision was made.

## Iteration 0: baseline

| | |
| - | - |
| Intended | Confirm this folder works before changing anything |
| Commands | `docker compose up -d --build --wait`; `docker compose exec backend alembic upgrade head`; `docker compose exec backend pytest`; `npx vitest run`; `npx playwright test` |
| Observed | Migrations at head `e1a7c4b9d2f3`. 614 backend, 227 frontend and 4 browser tests passed |
| Problem on the way | Docker Desktop crashed on start (stale socket files, the same fault as on 2026-10-15). With the author's approval the socket folders were renamed aside, twice, because Docker recreated them during the first failed start |
| Next | Write the requirements and acceptance criteria before any code |

## Iteration 1a: one definition of local demand

| | |
| - | - |
| Intended | The new notifications must reach exactly the customers the farmer's demand count includes. Rather than copy the matching rule, extract it so both features use the same code |
| Files | `backend/app/services/crop_requests.py`: new `_restrict_to_unmet_demand_near`, used by `summarize_demand_near_farm` |
| Check | `docker compose exec backend pytest tests/test_demand.py tests/test_crop_requests.py` |
| Observed | 54 passed: the refactor did not change demand |
| Next | Build the notification on top of it |

## Iteration 1b: notify matching customers when an offer is created

| | |
| - | - |
| Intended | FR-30 to FR-33: a fifth notification type, saved in the offer's transaction, addressed to the customers counted in the farm's demand for the crop |
| Files | `backend/app/models/notification.py` (type `GROW_OFFER_AVAILABLE`); `backend/alembic/versions/2026_11_12_0035-f3b8d2a91c47_add_grow_offer_available_notification.py`; `backend/app/services/crop_requests.py` (`customers_waiting_for_crop`); `backend/app/services/notifications.py` (`notify_customers`, `offer_available_message`); `backend/app/services/grow_offers.py` (`create_grow_offer`); `backend/tests/test_grow_offer_available_notifications.py` (13 tests) |
| Check | `docker compose exec backend pytest tests/test_grow_offer_available_notifications.py` |
| Observed | 13 passed, with a SQLAlchemy warning: the recipient query used `distinct()` in a form SQLAlchemy discourages |
| Fix | Rewritten as `select(...).distinct()`; re-run with warnings treated as errors (`-W error::sqlalchemy.exc.SAWarning`): 13 passed, no warning |
| Full checks | `pytest`: 627 passed (614 + 13). `alembic upgrade head` applied `f3b8d2a91c47`; `alembic check`: no differences |
| Next | Make sure the tests can fail |

## Iteration 1c: proving the tests catch faults

| | |
| - | - |
| Intended | Tests written alongside the code can pass for the wrong reason. Break the code on purpose and confirm they fail |
| Fault 1 | Removed the notification call from `create_grow_offer`: **6 failed**, 7 passed. The 7 are the cases where nobody should be told, which a missing feature satisfies |
| Fault 2 | Removed the "same crop" condition: **2 failed** (the other-crop case and the demand-equivalence case) |
| Restored | 13 passed |
| Next | Check the migration in both directions |

## Iteration 1d: the migration both ways (AC-11)

| | |
| - | - |
| Intended | The migration must be reversible without leaving data the old rule forbids |
| Where | The throwaway `farm2local_e2e` database, never development data |
| Commands | `python -m scripts.reset_e2e_database && alembic upgrade head`, then SQL inserts through `psql`; `alembic downgrade -1`; `alembic upgrade head` |
| Observed | At head a `GROW_OFFER_AVAILABLE` notification was accepted. After downgrade it had been deleted and inserting one failed with `ck_notifications_type_allowed`. After upgrade it was accepted again |
| Next | Show the notification in the frontend |

## Iteration 2: the notification in the interface

| | |
| - | - |
| Intended | FR-34: the notification reads as an answer to the customer's request and leads to the grow-offer search. Other notification types are unchanged |
| Files | `frontend/src/api/notifications.ts` (the new type); `frontend/src/pages/NotificationsPage.tsx` (a "Browse grow offers" link on this type only; the empty state now mentions requested crops); `frontend/src/pages/NotificationsPage.test.tsx` (2 tests) |
| Check | `npx vitest run src/pages/NotificationsPage.test.tsx`; `npx tsc -b` |
| Observed | 14 passed (12 + 2); types check |
| Decision | Link to the grow-offer search rather than to the offer itself. The offer page shows the crop journey, not a way to join, and the notification stores no offer id; adding one would mean a second schema change for little gain |
| Next | Update the full-flow browser test |

## Iteration 3: the full flow in a browser

| | |
| - | - |
| Intended | AC-10: after the farmer creates the offer, the customer is notified, follows the link and joins. The unread counts later in the flow rise by one |
| Files | `frontend/e2e/release-flows.spec.ts` |
| Check | `npx playwright test` |
| Observed | 4 passed. The customer sees "Notifications, 1 unread", the new message, follows **Browse grow offers**, joins, then sees 2 and later 3 unread |
| Next | Full validation, documentation and screenshots |
