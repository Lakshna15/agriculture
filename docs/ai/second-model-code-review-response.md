# Second-Model Code Review Response: Implemented Improvement

- **Reviewer:** Antigravity (`Gemini 4 Hydrogen`)
- **Date:** 2026-12-03
- **Prompt used:** [second-model-code-review-prompt.md](second-model-code-review-prompt.md)
- **Files inspected:**
  - `backend/app/services/crop_requests.py`
  - `backend/app/services/grow_offers.py`
  - `backend/app/services/notifications.py`
  - `backend/app/models/crop_request.py`
  - `backend/alembic/versions/2026_11_12_0035-f3b8d2a91c47_add_grow_offer_available_notification.py`
  - `backend/tests/test_grow_offer_available_notifications.py`
  - `frontend/src/pages/NotificationsPage.tsx`
  - `frontend/src/pages/customer/GrowOffersPage.tsx`

---

## 1. Correctness

No customer can receive duplicate notifications for the same grow offer: `uq_crop_requests_open_customer_crop` enforces at most one `OPEN` request per `(customer_id, crop_name)`, and `customers_waiting_for_crop` also applies `.distinct()` on `CropRequest.customer_id`.

Two intentional behaviors to keep in mind:
- `summarize_demand_near_farm` groups by `(crop_name, unit)`, whereas `customers_waiting_for_crop` matches on `crop_name` alone. A customer requesting `LB` will still be notified about an offer in `BUNCH`, which is desirable, though the notification message does not state the offer's unit.
- `CropRequest.crop_name == crop_name` uses exact normalized equality, so singular/plural variants (e.g., `"Tomato"` vs `"Tomatoes"`) do not match.
- Creating multiple offers for the same crop sends one notification per offer (`test_every_matching_customer_is_told_once_about_each_new_offer`).

## 2. Privacy

There is no direct privacy leak in `create_grow_offer`: the response schema `GrowOfferRead` returns no recipient count or customer identifiers, and `test_ac8_*` verifies that farmer-facing responses and notifications contain nothing about notified customers.

For inference: creating the offer does not expose new location information beyond what `GET /api/demand` already aggregates using the ~0.7-mile rounded `approximate_location`. Once a notified customer joins the offer, `_is_covered_by_commitment()` removes them from `GET /api/demand` while `committed_customers` on the offer increases by 1 — confirming a local requester joined, without revealing who they are or their coordinates.

## 3. Concurrency and Transactions

Running `notify_customers` inside `create_grow_offer`'s transaction ensures atomicity (`AC-7`: if offer creation fails, no notifications are persisted). Under PostgreSQL `READ COMMITTED`, a `create_crop_request` that commits after `customers_waiting_for_crop` runs will not receive a retroactive notification; this race is documented and acceptable because the offer remains discoverable via search. Similarly, if a customer commits to a different active offer concurrently while `create_grow_offer` executes, they may receive one extra notification for the newly created offer, which is benign.

## 4. Performance

`CropRequest` has a B-tree index on `crop_name` and a GiST index on `approximate_location`. However, `_restrict_to_unmet_demand_near` calls `ST_DWithin(CropRequest.approximate_location, Farm.location, CropRequest.radius_miles * METERS_PER_MILE)`, where the distance threshold varies per `crop_requests` row rather than being a constant. At higher request volumes, PostgreSQL may rely more on filtering by `crop_name` than on the GiST index; a partial index on `crop_requests(crop_name) WHERE status = 'OPEN'` and checking `EXPLAIN ANALYZE` would verify scaling. In `notify_customers`, `db.add_all(...)` is fine for local-marketplace fan-out, though very large recipient counts would eventually benefit from a core bulk `INSERT`.

## 5. Tests

`backend/tests/test_grow_offer_available_notifications.py` thoroughly exercises AC-1 through AC-8, transaction rollback, privacy, and repeated offers. Two minor gaps remain:
- A regression test verifying that a customer whose earlier commitment was on a `COMPLETED` (not just `CANCELLED`) offer is treated as uncovered if they have a new `OPEN` request.
- Coverage of the UX radius mismatch below: `test_ac2_a_wide_enough_radius_does_reach_the_farm` verifies notifications at `radius_miles = 150`, whereas `GrowOffersPage.tsx` initializes `radiusMiles` to `DEFAULT_SEARCH_RADIUS_MILES` (`25`).

## 6. User Experience

Linking to `/customer/grow-offers` rather than `/customer/grow-offers/:offerId` is the right design decision: `CropJourneyPage` shows progress updates and has no join form, and `notifications` stores no `grow_offer_id`.

One small UX gap observed: `NotificationsPage.tsx` links to `/customer/grow-offers` with no query parameters, and `GrowOffersPage.tsx` starts with an empty `crop` filter and `DEFAULT_SEARCH_RADIUS_MILES = 25`. Customers who requested a crop with a wider radius (50 or 100 miles) must remember to widen the search radius manually after clicking **Browse grow offers**.

## 7. Verdict

**Ship as is** (verified by the existing backend, frontend, and Playwright suites). As optional post-submission polish, consider passing `?crop=` (and/or a wider default radius) in the `Browse grow offers` link and verifying `EXPLAIN ANALYZE` for `_restrict_to_unmet_demand_near` under larger `crop_requests` volumes.
