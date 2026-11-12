# Requirements

Requirements for Farm2Local. The marketplace requirements were first set out in the
[master specification](ai/master-specification.md) on 2026-10-06; this document organizes
them into personas, user stories and functional and non-functional requirements, and adds
the assignment's improvement (FR-30 to FR-34). Each requirement names how it is verified.

## Personas

### Maya Brooks, customer

- **Who:** 34, a nurse in a Charlotte suburb who cooks for a family of four. Shops on her
  phone or laptop between shifts.
- **Goals:** fresh food from farms she could drive to; ingredients for family recipes
  that supermarkets rarely carry, such as okra and bok choy; knowing what she reserved
  will be there.
- **Frustrations:** searching farm websites one by one; driving out to find something sold
  out; giving her home location to businesses she does not know.
- **What she needs from Farm2Local:** search by distance, a reservation that holds stock,
  a way to ask for crops nobody grows nearby, and to be told when a farmer responds.

### Daniel Ortiz, farmer

- **Who:** 52, runs a 30-acre mixed vegetable farm outside Charlotte with his daughter.
  Plans plantings months ahead, sells at two markets and from the farm.
- **Goals:** sell more from the farm itself; plant crops he knows will sell; fill
  pick-your-own days.
- **Frustrations:** planting on guesswork; leftover produce; little time for marketing.
- **What he needs from Farm2Local:** simple listings and stock updates, a clear picture of
  what nearby customers want before he commits land, and confidence that enough of them
  will buy before he plants.

### Priya Shah, marketplace operator (secondary)

- **Who:** runs Farm2Local and decides where to recruit farms.
- **Needs:** answers about demand and supply (which crops people search for and cannot
  find, which areas are underserved) without touching the live database.

## User stories

Each story is written as *As a [persona], I want [action] so that [outcome].*

### Customer

| ID | Story | Requirements |
| -- | ----- | ------------ |
| US-C1 | As Maya, I want to register and sign in as a customer so that my reservations and requests are mine alone | FR-01, FR-02 |
| US-C2 | As Maya, I want to search for products within a distance I choose so that I only see farms I would drive to | FR-08, FR-09 |
| US-C3 | As Maya, I want to filter and sort results by name, category, availability, distance, price and harvest date so that I find what I want quickly | FR-09 |
| US-C4 | As Maya, I want to reserve a quantity for pickup so that it is held for me | FR-10, FR-11 |
| US-C5 | As Maya, I want to see and cancel my reservations so that I can change my plans | FR-12, FR-13 |
| US-C6 | As Maya, I want to find and book farm experiences so that my family can pick strawberries | FR-15, FR-16 |
| US-C7 | As Maya, when a search finds nothing, I want to request that crop so that local farmers know someone wants it | FR-18, FR-19 |
| US-C8 | As Maya, I want my location to stay private so that farmers only learn that someone nearby wants a crop | FR-20, NFR-P1 |
| US-C9 | As Maya, I want to join a grow offer for part of the harvest so that the farmer knows to plant it | FR-23, FR-24 |
| US-C10 | As Maya, I want to follow the crop's progress and be notified of changes so that I know when to collect it | FR-26, FR-27 |
| US-C11 | As Maya, I want to be told when a farmer offers to grow a crop I asked for, so that I can join without having to check back | FR-30 to FR-34 |
| US-C12 | As Maya, I want to vote on what nearby farms grow next | FR-28 |

### Farmer

| ID | Story | Requirements |
| -- | ----- | ------------ |
| US-F1 | As Daniel, I want to register as a farmer and create one farm profile so that customers can find me | FR-01, FR-03, FR-04 |
| US-F2 | As Daniel, I want to list products with prices and stock so that customers can reserve them | FR-05, FR-06 |
| US-F3 | As Daniel, I want to update stock and see its history so that listings stay accurate | FR-06, FR-07 |
| US-F4 | As Daniel, I want to see reservations and confirm, complete or cancel them | FR-12, FR-13 |
| US-F5 | As Daniel, I want to create farm events with a capacity so that bookings never exceed it | FR-14, FR-16 |
| US-F6 | As Daniel, I want to see how many nearby customers want each crop, without seeing who they are | FR-20, FR-21 |
| US-F7 | As Daniel, I want to offer to grow a crop if enough customers commit, so that I only plant what will sell | FR-22, FR-25 |
| US-F8 | As Daniel, I want customers who asked for a crop to hear about my offer, so that it reaches its minimum sooner | FR-30 |
| US-F9 | As Daniel, I want to post crop updates so that committed customers stay informed | FR-26 |
| US-F10 | As Daniel, I want to poll nearby customers on what to grow next | FR-28 |

### Operator

| ID | Story | Requirements |
| -- | ----- | ------------ |
| US-O1 | As Priya, I want daily figures on searches, unmet demand, inventory turnover and grow-offer conversion so that I can decide where to recruit farms | FR-29 |

## Functional requirements

| ID | Requirement | Verified by |
| -- | ----------- | ----------- |
| FR-01 | Users register as a customer or a farmer and sign in with email and password; the API enforces each role | `test_auth.py`, `test_role_dependency.py` |
| FR-02 | Signed-in requests use an access token that expires; an invalid or expired token ends the session | `test_security.py`, `auth.test.tsx` |
| FR-03 | A farmer has at most one farm, with an address, coordinates and pickup or delivery options | `test_farms.py` |
| FR-04 | Only a farm's owner can edit it | `test_farms.py` |
| FR-05 | A farmer lists products with a category, unit, decimal price, availability window and visibility | `test_products.py` |
| FR-06 | Stock is a whole number that never goes negative; the farmer can set it | `test_inventory.py` |
| FR-07 | Every stock change is recorded with the previous and new quantity | `test_inventory.py` |
| FR-08 | Customers search products within 5 to 100 miles of a point (the API allows up to 500) | `test_product_search.py` |
| FR-09 | Search filters by name, category and availability today, and sorts by distance, price or harvest date | `test_product_search.py` |
| FR-10 | A reservation takes stock at once and can never take more than is left, even when made simultaneously | `test_product_reservations.py`, `test_reservation_concurrency.py` |
| FR-11 | Pickup dates cannot be in the past, judged in the marketplace's time zone | `test_product_reservations.py` |
| FR-12 | Reservations move PENDING → CONFIRMED → COMPLETED or to CANCELLED; the farm confirms and completes, either side cancels | `test_reservation_status.py` |
| FR-13 | Cancelling returns the stock exactly once | `test_reservation_status.py`, `test_reservation_concurrency.py` |
| FR-14 | Farmers create events with a date, times, price per person and capacity | `test_farm_events.py` |
| FR-15 | Customers search upcoming events near a point | `test_farm_events.py` |
| FR-16 | Bookings never exceed capacity, even when simultaneous | `test_event_reservations.py`, `test_reservation_concurrency.py` |
| FR-17 | Every list shows loading, empty and error states | Frontend tests in `src/pages` |
| FR-18 | An empty product search offers "Request this crop", which opens the request form already filled in | `CropRequestsPage.test.tsx`, `release-flows.spec.ts` |
| FR-19 | Customers request a crop with quantity, frequency, location and travel radius; one open request per crop | `test_crop_requests.py` |
| FR-20 | Farmers see local demand as totals per crop and unit for open, unmet requests whose radius reaches the farm; no customer data | `test_demand.py` |
| FR-21 | Demand matching uses each request's location rounded to two decimal places | `test_crop_requests.py`, `test_demand.py` |
| FR-22 | Farmers create grow offers with quantity, estimated price, dates and a minimum number of customers | `test_grow_offers.py` |
| FR-23 | Customers search joinable offers near a point and commit to part of the harvest, once per offer | `test_crop_commitments.py` |
| FR-24 | An offer is confirmed when its committed customers reach the minimum, even with simultaneous commitments | `test_crop_commitments.py`, `test_grow_offer_concurrency.py` |
| FR-25 | Farmers can cancel open or confirmed offers and complete ready ones | `test_grow_offers.py` |
| FR-26 | Farmers post crop updates in stage order; updates move the offer to GROWING or READY | `test_crop_updates.py` |
| FR-27 | Committed customers are notified when an offer is confirmed, updated, ready or cancelled | `test_notifications.py` |
| FR-28 | Farmers run crop polls; each customer votes once per poll | `test_crop_polls.py`, `test_crop_votes.py` |
| FR-29 | A daily pipeline answers six business questions from a read-only snapshot | `data-pipeline/tests` |

### The assignment improvement: telling requesters about new grow offers

| ID | Requirement |
| -- | ----------- |
| FR-30 | When a farmer creates a grow offer, each customer counted in that farm's local demand for the crop receives one in-app notification of type `GROW_OFFER_AVAILABLE` |
| FR-31 | Those are exactly the customers with an open request for the crop, whose travel radius reaches the farm (rounded location, as in FR-21) and who have not joined an active offer for that crop |
| FR-32 | The notifications are saved in the same transaction as the offer: both or neither |
| FR-33 | The farmer learns nothing about who was notified |
| FR-34 | The notification names the farm and the crop, says it answers the customer's request, and links to the grow-offer search |

## Acceptance criteria for FR-30 to FR-34

| ID | Given | When | Then |
| -- | ----- | ---- | ---- |
| AC-1 | A customer has an open request for Bok Choy whose radius reaches the farm | The farmer creates a Bok Choy offer | The customer has exactly one new unread `GROW_OFFER_AVAILABLE` notification naming the farm and Bok Choy |
| AC-2 | A customer's Bok Choy request does not reach the farm | The offer is created | That customer receives nothing |
| AC-3 | A customer requested a different crop | The offer is created | That customer receives nothing |
| AC-4 | A customer cancelled their Bok Choy request | The offer is created | That customer receives nothing |
| AC-5 | A customer has already joined an active Bok Choy offer elsewhere | The offer is created | That customer receives nothing; had that offer been cancelled, they would be notified |
| AC-6 | Several customers requested several crops, near and far | The offer is created | The notified customers are exactly those counted in the farm's demand for that crop just before |
| AC-7 | Saving the offer fails after the notifications are queued | The farmer submits it | Neither the offer nor any notification is saved |
| AC-8 | Customers have been notified | The farmer views the offer and the demand | Nothing reveals who was notified; nobody but the recipient can read a notification |
| AC-9 | A customer has a `GROW_OFFER_AVAILABLE` notification | They open Notifications | It shows the message and a "Browse grow offers" link to the grow-offer search; other types show no such link |
| AC-10 | The full browser flow | A farmer answers a customer's request with an offer | The customer sees one unread notification, follows the link and joins the offer |
| AC-11 | The database is at the previous revision | The migration is applied and reversed | The new type is allowed after upgrade; downgrade removes those notifications and restores the old rule; `alembic check` is clean |

## Non-functional requirements

| ID | Category | Requirement | Measure | Verified by |
| -- | -------- | ----------- | ------- | ----------- |
| NFR-S1 | Security | Passwords stored only as Argon2id hashes, never returned | No endpoint returns a hash | `test_auth.py` |
| NFR-S2 | Security | Repeated failed logins are throttled | 6th failure for an email within 15 minutes gets `429` | `test_login_throttle.py`, `test_security_hardening.py` |
| NFR-S3 | Security | Errors reveal no submitted values or internals | `422` bodies contain only type, location and message; `500` bodies are fixed text | `test_security_hardening.py` |
| NFR-S4 | Security | Oversized requests are refused before parsing | Bodies over 1 MiB get `413` | `test_body_size_limit.py` |
| NFR-S5 | Security | No real secret in the repository | Secrets scan finds none; the server refuses the example key | Scan (2026-10-15); `test_security_hardening.py` |
| NFR-P1 | Privacy | Farmers never receive a customer's coordinates or identity from demand features | Demand responses hold totals only; matching on locations rounded to 2 decimals | `test_demand.py`; AC-8 |
| NFR-P2 | Privacy | Customer coordinates do not reach logs or analytics | Access log query strings replaced; analytics keep a 1-decimal region only | `test_security_hardening.py`, pipeline end-to-end test |
| NFR-I1 | Integrity | Stock, capacity and offer confirmation stay correct under simultaneous requests | Two-connection tests pass and fail without the locks | Concurrency tests |
| NFR-I2 | Integrity | Side effects are saved with their cause | Notifications, stock history and analytics events in the same transaction as the change | Tests per feature; AC-7 |
| NFR-R1 | Reliability | The analytics run is idempotent | Re-extracting a date gives identical files | Pipeline end-to-end test |
| NFR-E1 | Efficiency | Distance filtering happens in the database with an index | Radius queries use `ST_DWithin` on GiST-indexed columns; FR-30 finds recipients with one query, not one per customer | Code review; query plans not measured |
| NFR-U1 | Usability | Every page has loading, empty and error states; empty search leads to a request | Covered by component tests | Frontend tests |
| NFR-U2 | Accessibility | Controls have accessible names; forms have labels | Browser tests locate every control by role and name | Playwright tests |
| NFR-M1 | Maintainability | Every schema change is a migration; models and migrations agree | `alembic check` clean | Run each phase |
| NFR-M2 | Maintainability | Business rules are tested automatically | 614 backend, 227 frontend, 4 browser and 40 pipeline tests pass (baseline 2026-11-12) | Test runs |
| NFR-O1 | Portability | Runs locally with Docker and Node.js only, no cloud account | Documented setup completes | Setup check (2026-10-15) |
