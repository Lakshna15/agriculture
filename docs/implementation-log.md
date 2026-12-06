# Implementation Log

How the assignment improvement was built, one iteration at a time. The feature tells
customers when a farmer creates a grow offer that answers their crop request; the
requirements are FR-30 to FR-34 and AC-1 to AC-11 in [requirements.md](requirements.md).
Iterations 0 to 3 were done on 2026-11-12, and iteration 4, after the second-model review,
on 2026-12-03 and 2026-12-04 (UTC). All of it was done with Claude Code (Claude Opus 5.5) in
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

## Iteration 4: follow-ups from the second-model review

Prompt 23 in the [prompt log](ai/prompt-log.md), sent 2026-12-03 23:52 UTC. It asked for a
verification pass, a scan for artificial data, and only the safe follow-ups from the
[Antigravity code review](ai/second-model-code-review-response.md).

### Baseline

| | |
| - | - |
| Problem on the way | Docker Desktop crashed on start with the same stale-socket fault: it could not rename `sailor-ingest.sock` in `%LOCALAPPDATA%\Docker\run`. The agent asked first, because the fix is outside the project. With the author's approval, `run` and `docker-secrets-engine` were renamed to `…-stale-2026-12-03`, with nothing deleted, and Docker started on the first attempt |
| Observed | Everything passed except `npm audit`: 627 backend, 229 frontend, 4 browser and 40 pipeline tests; `alembic check` clean; pyflakes clean; pip-audit found nothing. `pyflakes` and `pip-audit` are not installed in the backend image (exit 127), so they ran in a throwaway container, as on 2026-11-12 (command below) |
| Baseline failure | `npm audit`: 1 high-severity package, `react-router` 8.4.0, with two advisories published since 2026-11-12 (GHSA-2rq8-3rm6-2w8f, GHSA-qhgm-jj2j-75wj), both fixed in 8.5.1 |
| Fix | `npm install react-router@8.5.1 --save`. 8.5.1 was published on 2026-10-27; it was chosen over the newest, 8.5.3 (2026-11-24), by the same rule as the `undici` pin. `package.json` and `package-lock.json` changed, and only for `react-router` and its optional type peers. Then `npm audit` found 0 vulnerabilities; vitest 229 passed; the build succeeded |

The throwaway-container command for the static and supply-chain checks:

```bash
docker compose run --rm -T --no-deps backend sh -c 'pip install --quiet --disable-pip-version-check pyflakes==3.4.0 pip-audit==2.9.0 >/dev/null 2>&1; python -m pyflakes app tests scripts alembic; echo "pyflakes EXIT=$?"; pip-audit -r requirements-dev.txt --progress-spinner off 2>&1; echo "pip-audit EXIT=$?"'
```

### Artificial-data scan

| | |
| - | - |
| Where | `backend/app`, `frontend/src` (excluding `*.test.*` and `src/test/`), `data-pipeline` (excluding `tests/`) |
| How | Searches for demo, mock, fake, dummy, sample, seed, lorem, placeholder and fixture; hard-coded e-mail addresses, prices, coordinates and the names used by the tests; `INSERT` statements; and data files (CSV, Parquet, DuckDB) |
| Found | No demo or sample records in the running application, and no seed scripts. The matches are: input placeholders such as `Select a unit` and `Tomatoes, eggs, honey…`; option labels in `frontend/src/data/` (US states, units, categories, seasons, statuses, crop stages; `DEFAULT_SEARCH_RADIUS_MILES = 25`); the hash `services/auth.py` checks a login for an unregistered e-mail against, so the response time does not reveal which e-mails are registered; and two dbt unit tests in `data-pipeline/dbt/models/marts/_marts.yml` with input rows (one names `Green Acres`), which dbt substitutes only while testing and never writes to the warehouse. `data-pipeline/data/raw` and `warehouse` hold only `.gitkeep` and are git-ignored |
| Configuration | Compose, the backend (`pydantic-settings` reading `.env`) and the pipeline (environment variables) take every setting from `.env`; nothing in the code holds a secret. The real signing key appears only in `.env`. The local database password in `.env` is the example's `change_me_local_only`, which `.env.example` and the README also show |
| Personal paths | No personal path in code. The documents name `C:\Users\laksh\agriculture` (the assignment audit, this log, the interaction log, the prompt log, the evidence index and the two stored prompts from 2026-12-03 and 2026-12-04), and the verbatim master specification names `C:\Projects\farm2local`. The Antigravity screenshots captured on 2026-12-04 show both paths as well. Left for the author to decide |

### The COMPLETED-offer test

| | |
| - | - |
| Intended | The review's missing case: a customer whose earlier commitment was to an offer that has since been harvested (`COMPLETED`) is no longer covered, so their new open request for the crop is answered |
| Files | `backend/tests/test_grow_offer_available_notifications.py`: `test_ac5_a_customer_whose_earlier_offer_was_completed_is_told_about_their_new_request`. Their first request is cancelled, their commitment is to another farm's completed offer, and their new request is open |
| Check | `docker compose exec backend pytest -W error::sqlalchemy.exc.SAWarning tests/test_grow_offer_available_notifications.py` |
| Observed | 14 passed (13 + 1). No application code changed: `COMPLETED` was already outside `ACTIVE_GROW_OFFER_STATUSES` |
| Fault | Added `GrowOfferStatus.COMPLETED` to `ACTIVE_GROW_OFFER_STATUSES`: **1 failed** (the new test), 13 passed. File restored byte-for-byte; 14 passed |

### Decision: no query parameters on the "Browse grow offers" link

| | |
| - | - |
| Review point | After the notification, the grow-offer search opens with an empty crop and a 25-mile radius, which can hide an offer from a customer who asked within 50 or 100 miles |
| Finding | A notification stores only its type, message, read flag and time (`NotificationRead`). The link has no crop or radius to pass on |
| Options | Reading the crop back out of the message would silently break if the wording changed. Storing the offer or crop on the notification is a schema change: a migration, a change to the API's response, and a new frontend type. Reading parameters in `GrowOffersPage` alone would be unused code |
| Decision | Not done: no clean, non-breaking version exists within this pass. The limitation stands as the review describes it. A follow-up would add a nullable `grow_offer_id` to notifications and link with `?crop=` and the customer's own radius, never their coordinates |

### Decision: no partial index on open crop requests

| | |
| - | - |
| Review point | A partial index on `crop_requests(crop_name) WHERE status = 'OPEN'`, checked with `EXPLAIN ANALYZE` |
| Measured | On `farm2local_e2e`, inside one transaction that was rolled back: 50,000 generated customers and 200,000 crop requests, of which 60,003 were open and 1,000 were open for Bok Choy. 94 of those requests could reach the farm. Then `EXPLAIN (ANALYZE, BUFFERS)` of the exact recipient query SQLAlchemy generates, run once after a warm-up, without and then with the index. After the rollback there were 3 requests, no generated customers and no benchmark index |
| Observed | **Without the index:** 4.7 ms. The existing partial unique index `uq_crop_requests_open_customer_crop` (`customer_id, crop_name` where open) already restricts the search to open requests. **With it:** 3.5 ms, and 448 kB beside the 2,760 kB `crop_name` index. Both plans apply the distance check as a filter. The GiST index is not used, because each request has its own radius |
| Decision | Not added. About 1 ms when a farmer creates an offer does not justify a migration and an index updated on every crop-request write. Revisit with `EXPLAIN ANALYZE` on real data |
| Correction | The same measurement showed that a "Not verified" note in [testing.md](testing.md) was wrong: it said the recipient query uses the GiST index. Corrected |
| Mistake on the way | In the first benchmark run, every Bok Choy request got a 5-mile radius and requests were dropped by the uniqueness rule, so the query found no one. That was caught by reading the output; the data was regenerated and the run repeated |

### Final checks

| | |
| - | - |
| When | Started 2026-12-04 00:09 UTC, after the last code and dependency change |
| Observed | `alembic upgrade head` at `f3b8d2a91c47 (head)`; `alembic check`: no new upgrade operations; `pytest -W error::sqlalchemy.exc.SAWarning`: **628 passed**; pyflakes clean; pip-audit: no known vulnerabilities; vitest: **229 passed** in 19 files; build succeeded; `npm audit`: **0 vulnerabilities**; Playwright: **4 passed**; pipeline on `farm2local_e2e`: **40 passed** |
| Screenshots | Not retaken: no UI code changed, and the browser tests ran every flow with `react-router` 8.5.1 |

## Rerun of the fault-injection checks, 2026-12-06

Prompt 41 in the [prompt log](ai/prompt-log.md), sent 2026-12-06 03:31 UTC. Three faults were
injected again, one at a time, so the author could screenshot each test run failing and then
passing. Each file was copied to `/tmp` in the backend container, changed with `sed`, and
copied back; no application code was left changed.

| | |
| - | - |
| Problem on the way | Docker Desktop crashed on start with the same stale-socket fault (`sailor-ingest.sock`). With the author's approval, `run` and `docker-secrets-engine` in `%LOCALAPPDATA%` were renamed to `…-stale-2026-12-06`, with nothing deleted, and Docker started on the first attempt |
| Baseline | `test_grow_offer_available_notifications.py` and `test_reservation_concurrency.py`: 17 passed |
| Fault A | Removed `.with_for_update()` from `lock_product`: **1 failed**, 2 passed. Both customers reserved the last units (`['reserved', 'reserved']`) |
| Fault B | Commented out the `notify_customers` call in `create_grow_offer`: **7 failed**, 7 passed. On 2026-11-12 the same fault failed 6; the seventh is the `COMPLETED`-offer test added since |
| Fault C | Added `GrowOfferStatus.COMPLETED` to `ACTIVE_GROW_OFFER_STATUSES`: **1 failed** (the `COMPLETED`-offer test), 13 passed |
| Restored | After each fault the file's SHA-256 matched its value before the change, checked in the container and again from Windows; the tests passed (3, 14, 14) |
| Final | `pytest`: **628 passed**; `alembic check`: no new upgrade operations |

The commands, run from PowerShell with the containers up. Each line backs up the file, injects the
fault, shows the changed code, runs the tests, restores the file, prints its hash and runs the
tests again:

Fault B, the notification call (screenshot 01):

```powershell
Set-Location C:\Users\laksh\agriculture; docker compose exec -T backend cp app/services/grow_offers.py /tmp/grow_offers.py.bak; docker compose exec -T backend sed -i '/^    notify_customers($/,/^    )$/s/^/#/' app/services/grow_offers.py; docker compose exec -T backend grep -n -A5 '^#    notify_customers(' app/services/grow_offers.py; docker compose exec -T backend pytest tests/test_grow_offer_available_notifications.py -q --tb=line --color=yes; docker compose exec -T backend cp /tmp/grow_offers.py.bak app/services/grow_offers.py; docker compose exec -T backend sha256sum app/services/grow_offers.py; docker compose exec -T backend pytest tests/test_grow_offer_available_notifications.py -q --tb=line --color=yes
```

Fault C, `COMPLETED` counted as active (screenshot 03):

```powershell
Set-Location C:\Users\laksh\agriculture; docker compose exec -T backend cp app/services/crop_requests.py /tmp/crop_requests.py.bak; docker compose exec -T backend sed -i '/^ACTIVE_GROW_OFFER_STATUSES/,/^)/s/^    GrowOfferStatus.READY,$/&\n    GrowOfferStatus.COMPLETED,/' app/services/crop_requests.py; docker compose exec -T backend sed -n '/^ACTIVE_GROW_OFFER_STATUSES/,/^)/p' app/services/crop_requests.py; docker compose exec -T backend pytest tests/test_grow_offer_available_notifications.py -q --tb=line --color=yes; docker compose exec -T backend cp /tmp/crop_requests.py.bak app/services/crop_requests.py; docker compose exec -T backend sha256sum app/services/crop_requests.py; docker compose exec -T backend pytest tests/test_grow_offer_available_notifications.py -q --tb=line --color=yes
```

Fault A, the row lock (screenshot 04):

```powershell
Set-Location C:\Users\laksh\agriculture; docker compose exec -T backend cp app/services/products.py /tmp/products.py.bak; docker compose exec -T backend sed -i '/^def lock_product/,/return db.scalar/{/with_for_update/d}' app/services/products.py; docker compose exec -T backend sed -n '/^def lock_product/,/return db.scalar/p' app/services/products.py; docker compose exec -T backend pytest tests/test_reservation_concurrency.py -q --tb=line --color=yes; docker compose exec -T backend cp /tmp/products.py.bak app/services/products.py; docker compose exec -T backend sha256sum app/services/products.py; docker compose exec -T backend pytest tests/test_reservation_concurrency.py -q --tb=line --color=yes
```
