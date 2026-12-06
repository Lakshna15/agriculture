# Second-model review follow-up prompt

Sent at 2026-12-03 23:52:05 UTC to Claude Code, after the Antigravity code review. Antigravity
drafted it at the author's request (B3 in the [prompt log](../prompt-log.md)). Reproduced
exactly as sent.

---

Work strictly inside C:\Users\laksh\agriculture (never C:\Projects\farm2local) and follow every rule in CLAUDE.md.

Your goal is to run a final verification and wrap-up pass on Farm2Local so that the application, tests, and documentation satisfy the course submission brief with zero errors, zero fabricated or artificial data, and zero regressions.

CRITICAL SAFETY & INTEGRITY RULES (DO NOT BRICK THE APP):
1. Inspect before editing. Do not refactor working architecture, remove existing features, or rewrite unrelated files.
2. Never run destructive commands, never run Git/GitHub commands, and never modify the development database with test data (browser and pipeline tests must use farm2local_e2e / farm2local_test only).
3. If Docker Desktop fails to start or anything outside C:\Users\laksh\agriculture needs to be touched, STOP and ask me first.
4. ZERO FABRICATED OR ARTIFICIAL DATA:
   - The live application (backend/app, frontend/src excluding test harnesses, and data-pipeline) must contain NO hardcoded demo users, fake farms, mock products, seed scripts, dummy fallback lists, or artificial sample data. All user-visible data must come from real user actions in PostgreSQL/PostGIS and real snapshots in DuckDB.
   - Documentation must contain NO invented test outputs, fake timestamps, fabricated prompt entries, or unverified claims.
   - Do NOT write or overwrite Section 5 ("Engineering Reflection") in README.md—that section must stay untouched for me to write in my own words.
   - Do NOT create fake or placeholder images in screenshots/planning/ or screenshots/ai-interactions/.

EXECUTE IN THIS ORDER:

Phase 1 — Baseline Verification (before making any edits)
Run the full existing stack and test suites from C:\Users\laksh\agriculture and record exact counts and any failures/warnings:
- docker compose up -d --build --wait
- docker compose exec backend alembic upgrade head
- docker compose exec backend alembic check
- docker compose exec backend pytest -W error::sqlalchemy.exc.SAWarning
- docker compose exec backend pyflakes app tests scripts alembic
- docker compose exec backend pip-audit -r requirements-dev.txt
- cd frontend && npx vitest run && npm run build && npm audit
- cd frontend && npx playwright test
- docker compose --profile pipeline run --rm -e POSTGRES_DB=farm2local_e2e -e PIPELINE_TEST_API_URL=http://backend-e2e:8000 pipeline python -m pytest (after starting backend-e2e)
If anything fails in the baseline, diagnose and fix it first before proceeding.

Phase 2 — Audit for Artificial/Dummy Data & Code Quality
1. Scan backend/app, frontend/src (outside *.test.* and src/test/), and data-pipeline/ (outside tests/) to verify there are no hardcoded demo records, seed scripts, mock API responses, or fallback artificial data in the running app. Report every match you inspect (e.g., static UI option labels like US states/units are fine, real/fake domain records are not).
2. Verify all environment/config handling uses .env cleanly and no real secrets or personal paths leak in tracked files.

Phase 3 — Address the Second-Model Code Review Follow-Ups (Minimal, Surgical Edits Only)
Review docs/ai/second-model-code-review-response.md and handle only the safe, high-value follow-ups:
1. Missing backend regression test: In backend/tests/test_grow_offer_available_notifications.py, add a test verifying that a customer whose earlier commitment was on a COMPLETED grow offer is treated as uncovered and IS notified if they have a new OPEN crop request.
2. UX polish on NotificationsPage -> GrowOffersPage (only if clean and non-breaking): Check NotificationsPage.tsx and GrowOffersPage.tsx. Currently "Browse grow offers" links to /customer/grow-offers without pre-filling the crop or widening the 25-mile default radius, which can hide matches for customers who requested a crop at 50 or 100 miles. If you can support optional query params (e.g., ?crop=...&radius_miles=...) cleanly while keeping default /customer/grow-offers behavior and all existing Vitest + Playwright tests passing, implement it and add unit/E2E assertions. If any change risks existing flows, explain why before touching it.
3. Check whether a partial index on crop_requests(crop_name) WHERE status = 'OPEN' is clean and helpful; if you add one, create a proper reversible Alembic migration and test upgrade + downgrade -1 + upgrade on farm2local_e2e plus alembic check. (Skip if unnecessary, and state why.)

Phase 4 — Final Full-Suite Verification & Documentation Sync
1. Re-run EVERY command from Phase 1 after your final edit. If UI/screenshots were affected by Phase 3, also re-run `cd frontend && npm run screenshots` and visually inspect the updated screenshots to confirm they match their descriptions.
2. Check every requirement in the course brief against README.md, CLAUDE.md, docs/, and screenshots/README.md:
   - Verify all 6 required README sections exist and every markdown link across README.md, CLAUDE.md, docs/, and screenshots/README.md resolves to a real file.
   - Update docs/testing.md, docs/implementation-log.md, docs/assignment-audit.md, and docs/ai/ai-interaction-log.md ONLY with the real commands, counts, defects, and observations from this run.
   - Update docs/ai/prompt-log.md with this prompt and its actual UTC timestamp.
   - Leave Section 5 ("Engineering Reflection") in README.md for me.

Phase 5 — Report Back
Give me a concise report containing:
1. Exact commands run after your final edit and their exact observed pass/fail outputs.
2. Confirmation of the artificial/demo data scan results.
3. Summary of every file modified or added (and confirmation that no Git commands were run).
4. An explicit checklist of the remaining human-only tasks I still need to do myself (e.g., capturing conversation prompt screenshots into screenshots/planning/ and screenshots/ai-interactions/, writing Section 5 Engineering Reflection in README.md, committing/pushing via Antigravity or Git, and confirming the GitHub repository is public).
