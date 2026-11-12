# Second-Model Review Prompt: The Implemented Improvement

**Purpose.** An independent review, by a different model from the one that wrote the code,
of the change that notifies customers when a grow offer answers their crop request. A
second model is used because a reviewer that did not write the code is less likely to
share its blind spots.

**How to use it.** Paste everything between the lines into the second model, for example
Gemini in Antigravity or ChatGPT. Screenshot the prompt and the full response into
`screenshots/ai-interactions/`, then bring the response back to Claude Code. Every point is
checked against the code and tests, then accepted, rejected or deferred, and the outcome is
recorded in `docs/ai/ai-interaction-log.md`.

(The earlier [scope review prompt](second-model-review-prompt.md) was written before the
decision; it was not run before Option A was chosen.)

---

You are reviewing a small change to an existing web application. Be specific and critical.
Point to the line or behavior you mean. If you are unsure, say so instead of guessing. Do
not rewrite the code; describe problems and suggested fixes.

**Context.** Farm2Local is a farm marketplace: FastAPI and SQLAlchemy 2 on PostgreSQL with
PostGIS, React frontend. Customers who cannot find a crop submit a crop request with their
location and how far they will travel. Farmers see "local demand": totals per crop of open
requests whose travel radius reaches their farm, matched using a location rounded to two
decimal places, never individual customers. A farmer can then create a "grow offer", which
customers join. A hard rule: farmers must never learn a customer's identity or location.

**The change.** When a farmer creates a grow offer, every customer counted in that farm's
local demand for the crop gets an in-app notification of a new type,
`GROW_OFFER_AVAILABLE`, in the same database transaction. A migration adds the type to a
CHECK constraint. The frontend shows those notifications with a link to the grow-offer
search page.

```python
# services/crop_requests.py: the shared rule, also used by the farmer's demand totals
def _restrict_to_unmet_demand_near(statement: Select, farm: Farm) -> Select:
    return (
        statement.join(Farm, Farm.id == farm.id)
        .where(CropRequest.status == CropRequestStatus.OPEN)
        .where(func.ST_DWithin(CropRequest.approximate_location, Farm.location,
                               CropRequest.radius_miles * METERS_PER_MILE))
        .where(~_is_covered_by_commitment())  # customer already joined an active offer for this crop
    )

def customers_waiting_for_crop(db: Session, farm: Farm, crop_name: str) -> list[int]:
    statement = (
        _restrict_to_unmet_demand_near(select(CropRequest.customer_id), farm)
        .where(CropRequest.crop_name == crop_name)
        .distinct()
    )
    return list(db.scalars(statement))

# services/grow_offers.py
def create_grow_offer(db: Session, farm: Farm, details: GrowOfferCreate) -> GrowOfferRead:
    if details.expected_harvest_date < marketplace_today():
        raise HarvestDateInPastError
    offer = GrowOffer(farm_id=farm.id, status=GrowOfferStatus.OPEN, **details.model_dump())
    db.add(offer)
    db.flush()
    notify_customers(db, customers_waiting_for_crop(db, farm, offer.crop_name),
                     NotificationType.GROW_OFFER_AVAILABLE, offer_available_message(offer))
    record_event(...)  # analytics event, same transaction
    db.commit()
    return GrowOfferRead.from_offer(offer, committed_customers=0, committed_quantity=0)

# services/notifications.py
def offer_available_message(offer: GrowOffer) -> str:
    return (f"{offer.farm.farm_name} is offering to grow {offer.crop_name}, which you asked for. "
            "Join the offer under Grow offers.")

def notify_customers(db, customer_ids, notification_type, message) -> None:
    db.add_all(Notification(user_id=customer_id, type=notification_type, message=message)
               for customer_id in customer_ids)
```

```python
# Migration: upgrade drops and recreates the CHECK constraint with the fifth type.
# Downgrade first runs DELETE FROM notifications WHERE type = 'GROW_OFFER_AVAILABLE',
# then restores the four-type constraint.
```

**Tests already written:** a matching customer is told exactly once; customers out of
range, requesting another crop, with a cancelled request or already in an active offer for
the crop are not told; a customer whose only offer was cancelled is told; the people told
are exactly those counted in the demand totals; nothing is saved if the request fails after
the notifications are queued; nothing in the farmer's responses names the customer; one
user cannot read another's notification; a browser test of the whole flow. Breaking the
code on purpose made the tests fail.

**Please answer, with a heading for each:**

1. **Correctness:** any case where the wrong customers are told, or someone is told twice?
2. **Privacy:** could a farmer learn anything about who was told, directly or by
   inference, for example by creating offers and watching something change?
3. **Concurrency and transactions:** anything wrong with doing this inside the offer's
   transaction? What happens with a request created at the same moment as the offer?
4. **Performance:** any concern with the query as the number of requests grows?
5. **Tests:** the most important missing test, if any.
6. **User experience:** is the message and the link to the search (not to the offer
   itself) the right choice?
7. **Verdict:** ship as is, ship with small changes (list them), or rework.

Keep the answer under about 700 words.
