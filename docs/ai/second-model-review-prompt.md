# Second-Model Review Prompt: Improvement Scope

**Purpose.** An independent review, by a different model from the one that wrote the audit,
of the two proposed Grow-On-Demand improvements before the author chooses one. A second
model is used here because a reviewer that did not write the proposal is less likely to
share its blind spots.

**How to use it.** Paste everything between the lines into the second model (for example
Gemini in Antigravity, or ChatGPT). Screenshot the prompt and the full response into
`screenshots/ai-interactions/`, then bring the response back to Claude Code to be weighed
against the code.

---

You are reviewing a design proposal for an existing web application. Be critical and
specific. If something depends on facts not given here, say what you would need to know
instead of assuming. Do not write code.

**The application.** Farm2Local is a local farm marketplace: React and TypeScript frontend,
FastAPI backend, PostgreSQL with PostGIS. Customers search for products within a radius of
their location and reserve them. Its distinguishing feature is Grow-On-Demand:

1. A customer's product search finds nothing; the empty result offers "Request this crop".
2. The customer submits a crop request: crop name, quantity, unit, how often (one time,
   weekly, monthly), their location and how far they would travel.
3. A farmer sees "local demand": per crop, how many customers want it and how much per
   week, counting open requests whose travel radius reaches the farm. Matching uses each
   request's location rounded to two decimal places (about 0.7 miles). Farmers never see
   individual customers or coordinates; that privacy rule is a hard requirement.
4. The farmer creates a grow offer: crop, expected quantity, estimated price, planting and
   harvest dates, and a minimum number of customers. Customers find offers by searching
   near a location and commit to part of the harvest. When enough commit, the offer is
   confirmed automatically, inside a database transaction that locks the offer row.
5. Committed customers get in-app notifications when the offer is confirmed, the farmer
   posts crop updates, the crop is ready, or the offer is cancelled. The notifications
   table allows exactly four types, enforced by a CHECK constraint.

**The problem found.** When the farmer creates the offer (step 4), nobody is told. The
customer whose request it answers still sees the request as "Open", with no link to any
offer, and notifications go only to customers who have *already* committed. The customer
only finds the offer by thinking to search for it.

**Option A, push.** When a grow offer is created, in the same transaction, notify every
customer who has an open request for that crop, whose travel radius reaches the farm (the
local-demand rule), and who has not already joined an active offer for that crop. Adds a
fifth notification type, so a database migration changes the CHECK constraint. The
notification names the farm and crop and links to the grow-offer search.

**Option B, pull.** On the customer's "My crop requests" page, each open request shows how
many joinable offers for that crop are within the customer's travel radius, with a "View
offers" link that opens the offer search with the crop and the request's location filled
in. Read-only; no schema change, no new notifications.

**Constraints.** A course project, so the change must be small enough to build and test in
a few iterations. Existing features must keep working. Customer locations must never reach
farmers. Changes to the schema go through Alembic migrations.

**Please answer:**

1. Is the problem real and worth fixing, or is anything in the description inconsistent?
2. For each option: who benefits, what could go wrong (privacy, notification volume,
   correctness, concurrency, performance, user confusion), and anything the proposal has
   missed.
3. Could Option A reveal anything about customers to farmers, directly or by inference?
   What about Option B?
4. What are the most important test cases for the option you prefer, including at least
   one failure case?
5. Which option would you choose for this project, and why? Is there a smaller or better
   alternative?

Keep the answer under about 600 words, with a heading for each question.
