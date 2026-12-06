# Testing

How Farm2Local is tested, the results of the final runs on 2026-11-12, after the
second-model review on 2026-12-04, and for the final check on 2026-12-06, the defects testing
found, and steps for checking the assignment improvement by hand.

## Strategy

| Level | Tool | What it proves | Where it runs |
| ----- | ---- | -------------- | ------------- |
| Backend | Pytest with FastAPI's test client | Every endpoint's rules, authorization, validation, privacy and database constraints | A `<POSTGRES_DB>_test` database built from the real migrations; each test rolled back |
| Concurrency | Pytest, two threads on two connections | Stock, capacity and offer confirmation stay correct when requests collide | The same test database, committing for real |
| Frontend | Vitest and React Testing Library | Every page's loading, empty, error and success states, against an in-memory fake API | jsdom |
| Browser | Playwright with Microsoft Edge | The complete farmer and customer flows through the real frontend and backend | The `backend-e2e` container and its own empty database |
| Pipeline | Pytest, dbt tests, `airflow dags test` | Extract, validation, transformations and the business answers on real activity | Temporary storage and the e2e database |
| Static | pyflakes, TypeScript, `alembic check` | No unused code or imports, type errors or model and migration drift | Containers and the frontend build |
| Supply chain | `pip-audit`, `npm audit` | No known vulnerable dependency versions | Containers and the frontend |

Principles:

- **Real database, no mocks of it.** PostGIS distance, constraints and locks are what the
  rules depend on, so backend tests run against PostgreSQL.
- **Tests must be able to fail.** New tests are checked by breaking the code on purpose.
  For the assignment improvement: removing the notification failed 6 tests; ignoring the
  crop failed 2. For the COMPLETED-offer test added after the review: counting `COMPLETED`
  as an active offer failed it, and only it (1 failed, 13 passed).
- **Acceptance criteria become tests.** AC-1 to AC-11 in [requirements.md](requirements.md)
  map to the tests below.
- **Development data is never touched.** Each suite has its own database.

## Final results (2026-11-12)

All commands run from the repository root unless stated otherwise.

| Command | Expected | Actual |
| ------- | -------- | ------ |
| `docker compose exec backend pytest` | All pass | **627 passed** (614 before the improvement) |
| `docker compose exec backend alembic check` | No differences | No new upgrade operations detected |
| `docker compose exec backend alembic current` | Newest revision | `f3b8d2a91c47 (head)` |
| `pyflakes app tests scripts alembic` (backend container) | No output | Clean |
| `pip-audit -r requirements-dev.txt` (backend container) | No known vulnerabilities | None found |
| `cd frontend && npx vitest run` | All pass | **229 passed** in 19 files (227 before) |
| `cd frontend && npm run build` | Type check and build succeed | Built |
| `cd frontend && npm audit` | 0 vulnerabilities | **1 high at first** (in `undici`, see defects); 0 after the fix |
| `cd frontend && npx playwright test` | All pass | **4 passed** |
| `docker compose --profile pipeline run --rm -e POSTGRES_DB=farm2local_e2e -e PIPELINE_TEST_API_URL=http://backend-e2e:8000 pipeline python -m pytest` (after starting `backend-e2e`) | All pass, none skipped | **40 passed** |

## Results after the second-model review (2026-12-03 and 2026-12-04 UTC)

Run with Claude Code for [prompt 23](ai/prompt-log.md). The baseline ran before any edit;
the final run started at 2026-12-04 00:09 UTC, after the last code and dependency change.

| Command | Baseline | Final |
| ------- | -------- | ----- |
| `docker compose up -d --build --wait` | Healthy (after Docker Desktop was repaired, see the [implementation log](implementation-log.md#iteration-4-follow-ups-from-the-second-model-review)) | Healthy |
| `docker compose exec backend alembic upgrade head` | At `f3b8d2a91c47 (head)` | At `f3b8d2a91c47 (head)` |
| `docker compose exec backend alembic check` | No new upgrade operations detected | No new upgrade operations detected |
| `docker compose exec backend pytest -W error::sqlalchemy.exc.SAWarning` | **627 passed** | **628 passed** |
| `docker compose exec backend pyflakes app tests scripts alembic` | Not installed in the image: `exec: "pyflakes": executable file not found in $PATH` (exit 127); run as below instead | As below |
| `docker compose exec backend pip-audit -r requirements-dev.txt` | Not installed in the image (exit 127); run as below instead | As below |
| pyflakes 3.4.0 and pip-audit 2.9.0 in a throwaway container: `docker compose run --rm -T --no-deps backend sh -c '…'` (full command in the [implementation log](implementation-log.md#iteration-4-follow-ups-from-the-second-model-review)) | pyflakes clean; no known vulnerabilities found | pyflakes clean; no known vulnerabilities found |
| `cd frontend && npx vitest run` | **229 passed** in 19 files | **229 passed** in 19 files |
| `cd frontend && npm run build` | Built | Built |
| `cd frontend && npm audit` | **1 high** (`react-router` 8.4.0, see defects) | **0 vulnerabilities** |
| `cd frontend && npx playwright test` | **4 passed** | **4 passed** |
| Pipeline pytest on `farm2local_e2e`, as above | **40 passed** | **40 passed** |

The added backend test is the COMPLETED-offer case below; nothing else changed in the suites.
The UI code did not change, so the screenshots were not retaken.

## Re-run for the final check (2026-12-06 UTC)

Run with Claude Code for prompt 42 in the [prompt log](ai/prompt-log.md). No application code
or dependency had changed since 2026-12-04; earlier the same day the three fault-injection
checks were run again and reverted ([implementation log](implementation-log.md#rerun-of-the-fault-injection-checks-2026-12-06)).

| Command | Result |
| ------- | ------ |
| `docker compose exec backend pytest` | **628 passed** |
| `docker compose exec backend alembic check` | No new upgrade operations detected |
| `cd frontend && npx vitest run` | **229 passed** in 19 files |
| `cd frontend && npm run build` | Built |
| `cd frontend && npx playwright test` | **4 passed** |
| `cd frontend && npm audit` | **0 vulnerabilities** |

Not re-run: the pipeline tests (40 passed on 2026-12-04), pyflakes and pip-audit.

## Tests for the assignment improvement

| Acceptance criterion | Test |
| -------------------- | ---- |
| AC-1 a matching customer is told once | `test_ac1_a_customer_whose_request_the_offer_answers_is_told_once` |
| AC-2 out of reach | `test_ac2_a_customer_whose_travel_radius_does_not_reach_the_farm_is_not_told`, `test_ac2_a_wide_enough_radius_does_reach_the_farm` |
| AC-3 another crop | `test_ac3_a_request_for_another_crop_is_not_answered` |
| AC-4 cancelled request | `test_ac4_a_cancelled_request_is_not_answered` |
| AC-5 already in an active offer | `test_ac5_a_customer_already_in_an_active_offer_for_the_crop_is_not_told_again`, `test_ac5_a_customer_whose_only_offer_was_cancelled_is_told`, `test_ac5_a_customer_whose_earlier_offer_was_completed_is_told_about_their_new_request` (added after the review) |
| AC-6 exactly the demand | `test_ac6_exactly_the_customers_counted_in_local_demand_are_told` |
| AC-7 all or nothing (failure case) | `test_ac7_if_the_offer_is_not_saved_no_notification_is_either` |
| AC-8 privacy | `test_ac8_the_farmer_learns_nothing_about_who_was_told`, `test_ac8_a_notification_can_be_read_only_by_its_recipient` |
| AC-9 the link | `NotificationsPage.test.tsx`: the link test and the no-link test |
| AC-10 the full flow | `release-flows.spec.ts`, step "Customer: is told the farmer answered the request" |
| AC-11 the migration | Run by hand on the e2e database; see the [implementation log](implementation-log.md#iteration-1d-the-migration-both-ways-ac-11) |

The backend tests are in `backend/tests/test_grow_offer_available_notifications.py`.

## Defects found during the assignment

| Found by | Defect | Fix |
| -------- | ------ | --- |
| A test warning | The recipient query used `distinct()` in a form SQLAlchemy warns against | Rewritten; tests re-run with warnings treated as errors |
| Reviewing the screenshots | The notifications page still said "News about the crops you committed to", now false for the new notification | Subtitle rewritten; screenshots retaken |
| `npm audit` | A high-severity advisory in `undici` 7.30.0, used only by the test environment `jsdom` | Pinned to 7.30.1, four weeks old and outside the vulnerable range, with an npm override; 0 vulnerabilities, tests unchanged |
| `npm audit`, 2026-12-03 baseline | Two high-severity advisories published since 2026-11-12 for `react-router` 8.0.0 to 8.5.0, which covers the installed 8.4.0: GHSA-2rq8-3rm6-2w8f (denial of service during server rendering) and GHSA-qhgm-jj2j-75wj (prototype pollution in the vendored `turbo-stream` deserializer). This single-page app does no server rendering, but the audit is a release gate | Upgraded to 8.5.1, the first fixed release, published 2026-10-27, rather than the newest, 8.5.3, published 2026-11-24. Lock file changes are limited to `react-router` and its optional peer flags; `undici` stays pinned at 7.30.1. 0 vulnerabilities, all frontend and browser tests pass |
| Measuring the recipient query, 2026-12-04 | The "Not verified" note below had said the recipient query uses the GiST index on the request location. The measured plan shows it does not: the radius differs for each request, so the distance check runs as a filter after the crop lookup | Note corrected with the measurement |

## Checking the improvement by hand

With the stack running (`docker compose up -d --wait`, migrations applied) and the frontend
started (`cd frontend && npm run dev`):

1. Open `http://localhost:5173` in one browser and register a **farmer**. Create a farm,
   for example at latitude `35.994`, longitude `-78.899`.
2. In a private window, register a **customer**. Under Products, search for `bok choy` at
   latitude `35.995`, longitude `-78.902`. Expect *No nearby farms currently have this crop*.
3. Choose **Request this crop**, enter a quantity and unit, and send it. The request shows
   as Open.
4. As the farmer, open **Grow-On-Demand**. Expect *Bok Choy, 1 customer interested*. Choose
   **Create Grow Offer**, fill in the form with a minimum of 1 customer, and create it.
5. As the customer, reload. Expect the header to show **Notifications 1**. Open it: *[farm] is
   offering to grow Bok Choy, which you asked for.* with **Browse grow offers**.
6. Follow the link, search with the same location, and join the offer. Expect *Confirmed*,
   and a second notification about the confirmation.
7. **Cases where nobody is told:** register another customer and request bok choy from far
   away (latitude `35.595`, longitude `-82.551`, 25 miles). Have the farmer create another
   bok choy offer. The distant customer receives nothing, because their radius does not
   reach the farm (AC-2). The first customer receives nothing either, because they already
   joined an active bok choy offer (AC-5).

## Not verified

- **Query performance at real volume.** On 2026-12-04 the recipient query was measured
  once. The data was 200,000 generated crop requests in `farm2local_e2e`: 60,003 open, 1,000
  of them open for one crop, and 94 within reach of the farm. The data was loaded inside a
  transaction and rolled back.
  - **The plan.** PostgreSQL found the crop's open requests through the existing partial
    unique index `uq_crop_requests_open_customer_crop`, then checked each one's distance. The
    GiST index on the location is not used, because each request has its own radius.
  - **The timing.** 4.7 ms per offer created, in one measured run after a warm-up.
  - **Not measured.** Production-sized data, other crops' distributions, and the farmer's
    demand summary, which reads every open request.
- **A request made at the same moment as an offer.** It may or may not be notified,
  depending on which transaction commits first. This is accepted, because the offer is still
  found by searching, but it is not tested.
- **Small screens.** The browser tests and screenshots use a desktop viewport.
- **Other browsers.** Playwright runs Microsoft Edge only.
- **The public repository and a clean clone.** These are the author's steps after upload.
