# AI Interaction Log

What happened when working with AI on Farm2Local: where it helped, where it was wrong, and
where the author steered it. Entries come from the Claude Code session transcript; prompt
numbers refer to the [prompt log](prompt-log.md). Entries are added as the work continues.

## Where AI produced useful results

| When | What happened | Why it mattered |
| ---- | ------------- | --------------- |
| Phase 5–6 (prompts 6–7) | Proposed row locks for stock, event capacity and grow-offer confirmation, and wrote tests that run two transactions at once on separate connections | Overselling and a confirmed offer left open are real race conditions; the tests fail when the locks are removed |
| Phase 6 (prompt 7) | Designed local demand so farmers see only totals, matched on a location rounded to about 0.7 miles that PostgreSQL generates | Met the specification's privacy rule in the database rather than by convention |
| Phase 8 (prompt 9) | Security review confirmed 7 problems against the running application, each fixed with tests: rejected passwords echoed in errors, 5 MB request bodies parsed, unlimited login attempts, customer coordinates in the access log, the example signing key accepted, no security headers, plain-text 500 errors | Found weaknesses the earlier phases had built in |
| Phase 8 (prompt 9) | Chose Playwright 1.63.0 over 1.64.1 because 1.64.1 had been published hours earlier | Supply-chain caution the author had not asked for |
| After prompt 11 | Deliberately broke the inventory-turnover calculation to check that the tests would catch it, then restored it | Showed the tests can fail, not only pass |
| Prompt 13 | Asked for a "next phase", the agent pointed out the specification defines ten phases and asked what Phase 11 should be instead of inventing one | Kept to the agreed scope |
| Prompt 17 | The assignment brief was mentioned as attached but missing; the agent asked for it instead of guessing the requirements | The audit was built on the real brief |
| Prompt 18 | Traced the Grow-On-Demand journey through the code and found the break: farmers' offers were never announced to the customers who asked | Gave the assignment a concrete, evidence-based improvement |
| 2026-11-12 | Extracted the shared demand rule before building on it, so the notified customers and the farmer's demand totals come from one query | Removed a way for two features to disagree; 54 existing tests confirmed nothing changed |
| 2026-11-12 | Broke the new code on purpose: without the notification 6 tests failed; without the crop match 2 failed | Showed the new tests test something |
| 2026-11-12 | `npm audit` found a high-severity advisory in `undici`; the agent traced it to the test-only `jsdom` and pinned 7.30.1 rather than the week-old 7.30.2 | Fixed a supply-chain finding without taking an untested release |
| 2026-12-03 (prompt 20) | Antigravity (`Gemini 4 Hydrogen`) audited `C:\Users\laksh\agriculture` against the course brief and executed the [second-model code review](second-model-code-review-response.md) | Verified readiness gaps (missing prompt screenshots, unwritten reflection, uncommitted changes, unrun second-model review) and identified two subtle follow-ups: `GrowOffersPage` defaulting to a 25-mile radius after a wider-radius request notification, and `ST_DWithin` using a per-row radius expression |

## Where AI made mistakes, failed or misled

| When | Mistake | How it was caught | Fix |
| ---- | ------- | ----------------- | --- |
| Phases 5–6 | A concurrency test passed even with the lock removed, so it proved nothing | Removing the lock on purpose and re-running | The test now waits until both transactions are connected before either starts |
| Phases 5–7 | Locked rows through a query that also loaded related rows; PostgreSQL refused: "FOR UPDATE cannot be applied to the nullable side of an outer join" | Test failure | A separate, plain locking query |
| Phases 1–4 | Alembic's autogenerate proposed dropping PostGIS's built-in geocoder tables | Reading the generated migration before applying it | Search path pinned to `public`; PostGIS tables excluded |
| Phases 2–4 | Enum columns produced duplicate CHECK constraints in migrations | Reading the generated migration | One helper creates each named CHECK once |
| Phases 4–5 | A price of zero came back as `"0"` instead of `"0.00"` | Test failure | Prices normalized to two decimals |
| Phase 8 | The middleware was added in the opposite order to the one its own comment described | Its own review before reporting | Reordered |
| Phase 8 | 500 errors were sent from a layer outside the security-headers middleware, so they had no headers | Its own review | The error handler adds the headers itself |
| Phase 9 (prompt 10) | Wrote the entire analytics pipeline, dozens of files, while Docker was down and nothing could run | The agent reported it as untested and stopped | Run and fixed after prompt 11 |
| Phase 9 (prompt 11) | Assumed Airflow 2's meaning of `@daily`. In Airflow 3 it would have stamped each nightly run with the day just starting, so the snapshot would have been incomplete and reruns would have selected different rows | Running the DAG tests | An explicit data-interval timetable, and a test that the midnight run works on the previous day |
| Phase 9 (prompt 11) | The DAG test used a `DagBag` argument Airflow 3.3 has removed, and hid Airflow's error output | Test failure | Current API; errors shown |
| Phase 10 (prompt 12) | The first secrets scan was accidentally case-sensitive (`-I` instead of `-i`) | Its own check of the command | Re-run case-insensitively before any conclusion |
| Phase 10 (prompt 12) | Documentation drafts stated three false things: that the API returns 400 (it never does), that every table has `created_at` (one does not), and which farm columns leave the database (ZIP codes were missed) | Checking each claim against the code and database before finishing | Corrected |
| Phase 10 (prompt 12) | Startup errors printed a rejected signing key in plain text, a leak the earlier security review had missed | Verifying the documented setup step by step | Settings errors no longer show values; a test covers it |
| Phase 10 (prompt 12) | A script listing the API routes printed nothing, because the installed FastAPI version includes routers lazily | Checking why the output was empty | Read the routes from the OpenAPI schema |
| 2026-11-12 (prompt 18) | The prompt log said daylight saving time ended on 2 November 2026 (it was 1 November) and the audit counted 17 prompts instead of 18 | Rereading before finishing | Corrected |
| 2026-11-12 (prompt 19) | The requirements credited two features to the wrong test files | Checking each cited test exists and covers the claim | Corrected to `CropRequestsPage.test.tsx` and `test_crop_requests.py` |
| 2026-11-12 (prompt 19) | The new recipient query used `distinct()` in a form SQLAlchemy warns against | A warning in the test output | Rewritten; tests re-run with warnings as errors |
| 2026-11-12 (prompt 19) | Changing the notifications page, the agent left its subtitle saying "News about the crops you committed to", which became false | Looking at the captured screenshots, not the tests | Subtitle rewritten; screenshots retaken |
| 2026-11-12 (prompt 19) | A manual test step in the testing document said a customer would get a second notice; under the agent's own rule AC-5 they would not | Rereading the step against the requirements | Corrected |

## Environment problems AI had to work around

| When | Problem | Resolution |
| ---- | ------- | ---------- |
| Phase 1 (prompt 2) | Windows Smart App Control blocked native Python libraries on the host | The backend, and later the pipeline, run in Docker |
| Phase 1 (prompt 2) | Port 5432 was taken by another project's database | PostgreSQL published on 5433 |
| Phase 9 (prompts 10–11) | Docker Desktop crashed on start because of stale socket files | Moved the folders aside without deleting anything; the agent refused Docker's "Reset to factory defaults" because it would delete the development database |
| 2026-11-12 (prompt 19) | The same Docker crash again | The agent asked before touching anything outside the project; the author approved the same fix. It took two attempts, because Docker recreated the folders during the first failed start |

## Where the author directed, questioned or corrected AI

| When | Decision |
| ---- | -------- |
| 2026-10-06 (prompt 1) | Wrote the master specification with hard constraints for the agent: one phase at a time, no Git operations, no AI-attribution comments, never claim completion when tests fail, customer locations never shown to farmers, a fixed list of excluded features and an order of priorities |
| 2026-10-15 (prompt 11) | Did not accept Phase 9 delivered untested: "fix all the bugs" sent the agent back to make it run and pass |
| 2026-10-15 (prompt 11) | The permission system blocked the agent from renaming a Docker folder it judged sensitive; the agent stopped and explained, and treated the author's next instruction as the go-ahead |
| 2026-11-11 (prompts 16–17) | Interrupted the first assignment prompt and rewrote it: all work local, no Git commands, the author uploads with Antigravity, and the author chooses the scope |
| 2026-11-12 (prompt 19) | Chose Option A, notifying requesters, from the two improvements in the [assignment audit](../assignment-audit.md). The second-model review of the options had not been run yet |
| 2026-11-12 | Approved repairing Docker again, when asked, instead of the agent proceeding on its own |

*The author's own account of decisions not visible in the transcript belongs here too.*
