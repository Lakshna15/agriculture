"""Telling customers that a new grow offer answers their crop request (FR-30 to FR-34).

The acceptance criteria are in docs/requirements.md; each test names the one it checks.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.crop_request import CropRequestStatus
from app.models.farm import Farm
from app.models.grow_offer import GrowOffer, GrowOfferStatus
from app.models.notification import Notification, NotificationType
from app.models.user import User, UserRole
from tests.helpers import (
    auth_headers,
    create_commitment,
    create_crop_request,
    create_farmer_with_farm,
    create_grow_offer,
    create_user,
    grow_offer_payload,
)

GROW_OFFERS_URL = "/api/grow-offers"
# Asheville: about 105 miles from the farm in uptown Charlotte the helpers create.
FAR_AWAY = {"latitude": 35.5951, "longitude": -82.5515}


def customer(db_session: Session, name: str) -> User:
    return create_user(
        db_session, role=UserRole.CUSTOMER, email=f"{name.lower()}@example.com", name=name
    )


def offer_available_notifications(db_session: Session) -> list[Notification]:
    statement = (
        select(Notification)
        .where(Notification.type == NotificationType.GROW_OFFER_AVAILABLE)
        .order_by(Notification.user_id)
    )
    return list(db_session.scalars(statement))


def recipients(db_session: Session) -> set[int]:
    return {notification.user_id for notification in offer_available_notifications(db_session)}


@pytest.fixture
def farm(db_session: Session) -> Farm:
    return create_farmer_with_farm(db_session, "farmer@example.com", farm_name="Green Acres")


@pytest.fixture
def farmer(db_session: Session, farm: Farm) -> User:
    return db_session.get(User, farm.owner_id)


def offer_to_grow(client: TestClient, farmer: User, crop_name: str = "Bok Choy"):
    return client.post(
        GROW_OFFERS_URL,
        json=grow_offer_payload(crop_name=crop_name),
        headers=auth_headers(farmer),
    )


def test_ac1_a_customer_whose_request_the_offer_answers_is_told_once(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    maya = customer(db_session, "Maya")
    create_crop_request(db_session, maya, crop_name="Bok Choy")

    response = offer_to_grow(client, farmer)

    assert response.status_code == 201
    [notification] = offer_available_notifications(db_session)
    assert notification.user_id == maya.id
    assert notification.read is False
    assert notification.message == (
        "Green Acres is offering to grow Bok Choy, which you asked for. "
        "Join the offer under Grow offers."
    )


def test_ac2_a_customer_whose_travel_radius_does_not_reach_the_farm_is_not_told(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    create_crop_request(db_session, customer(db_session, "Far"), crop_name="Bok Choy", **FAR_AWAY)

    offer_to_grow(client, farmer)

    assert offer_available_notifications(db_session) == []


def test_ac2_a_wide_enough_radius_does_reach_the_farm(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    traveller = customer(db_session, "Traveller")
    create_crop_request(
        db_session, traveller, crop_name="Bok Choy", radius_miles=150, **FAR_AWAY
    )

    offer_to_grow(client, farmer)

    assert recipients(db_session) == {traveller.id}


def test_ac3_a_request_for_another_crop_is_not_answered(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    create_crop_request(db_session, customer(db_session, "Okra"), crop_name="Okra")

    offer_to_grow(client, farmer, crop_name="Bok Choy")

    assert offer_available_notifications(db_session) == []


def test_ac4_a_cancelled_request_is_not_answered(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    create_crop_request(
        db_session,
        customer(db_session, "Cancelled"),
        crop_name="Bok Choy",
        status=CropRequestStatus.CANCELLED,
    )

    offer_to_grow(client, farmer)

    assert offer_available_notifications(db_session) == []


def test_ac5_a_customer_already_in_an_active_offer_for_the_crop_is_not_told_again(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    other_farm = create_farmer_with_farm(db_session, "other@example.com", farm_name="Hill Farm")
    joined = customer(db_session, "Joined")
    create_crop_request(db_session, joined, crop_name="Bok Choy")
    create_commitment(db_session, joined, create_grow_offer(db_session, other_farm, crop_name="Bok Choy"))

    offer_to_grow(client, farmer)

    assert offer_available_notifications(db_session) == []


def test_ac5_a_customer_whose_only_offer_was_cancelled_is_told(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    other_farm = create_farmer_with_farm(db_session, "other@example.com", farm_name="Hill Farm")
    let_down = customer(db_session, "LetDown")
    create_crop_request(db_session, let_down, crop_name="Bok Choy")
    cancelled_offer = create_grow_offer(
        db_session, other_farm, crop_name="Bok Choy", status=GrowOfferStatus.CANCELLED
    )
    create_commitment(db_session, let_down, cancelled_offer)

    offer_to_grow(client, farmer)

    assert recipients(db_session) == {let_down.id}


def test_ac5_a_customer_whose_earlier_offer_was_completed_is_told_about_their_new_request(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    """A harvest already received does not cover the customer's next request."""
    other_farm = create_farmer_with_farm(db_session, "other@example.com", farm_name="Hill Farm")
    returning = customer(db_session, "Returning")
    create_crop_request(
        db_session, returning, crop_name="Bok Choy", status=CropRequestStatus.CANCELLED
    )
    harvested_offer = create_grow_offer(
        db_session, other_farm, crop_name="Bok Choy", status=GrowOfferStatus.COMPLETED
    )
    create_commitment(db_session, returning, harvested_offer)
    create_crop_request(db_session, returning, crop_name="Bok Choy")

    offer_to_grow(client, farmer)

    assert recipients(db_session) == {returning.id}


def test_ac6_exactly_the_customers_counted_in_local_demand_are_told(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    near = [customer(db_session, name) for name in ("Ana", "Ben", "Cara")]
    for person in near:
        create_crop_request(db_session, person, crop_name="Bok Choy")
    create_crop_request(db_session, customer(db_session, "Distant"), crop_name="Bok Choy", **FAR_AWAY)
    create_crop_request(db_session, customer(db_session, "Kale"), crop_name="Kale")
    create_crop_request(
        db_session,
        customer(db_session, "Gone"),
        crop_name="Bok Choy",
        status=CropRequestStatus.CANCELLED,
    )
    demand = client.get("/api/demand", headers=auth_headers(farmer)).json()
    [bok_choy] = [row for row in demand if row["crop_name"] == "Bok Choy"]

    offer_to_grow(client, farmer)

    told = recipients(db_session)
    assert told == {person.id for person in near}
    assert len(told) == bok_choy["customers_interested"]


def test_ac7_if_the_offer_is_not_saved_no_notification_is_either(
    client: TestClient, db_session: Session, farmer: User, monkeypatch: pytest.MonkeyPatch
) -> None:
    create_crop_request(db_session, customer(db_session, "Maya"), crop_name="Bok Choy")

    def failure_after_the_notifications_are_queued(*args: object, **kwargs: object) -> None:
        raise RuntimeError("the database went away")

    monkeypatch.setattr(
        "app.services.grow_offers.record_event", failure_after_the_notifications_are_queued
    )

    with pytest.raises(RuntimeError, match="the database went away"):
        offer_to_grow(client, farmer)
    db_session.rollback()

    assert offer_available_notifications(db_session) == []
    assert db_session.scalars(select(GrowOffer)).all() == []


def test_ac8_the_farmer_learns_nothing_about_who_was_told(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    maya = customer(db_session, "Maya")
    create_crop_request(db_session, maya, crop_name="Bok Choy")

    created = offer_to_grow(client, farmer)
    listed = client.get(f"{GROW_OFFERS_URL}/mine", headers=auth_headers(farmer))
    farmer_notifications = client.get("/api/notifications", headers=auth_headers(farmer))

    for response in (created, listed):
        assert "Maya" not in response.text
        assert maya.email not in response.text
        assert "notif" not in response.text.lower()
    assert farmer_notifications.json() == []


def test_ac8_a_notification_can_be_read_only_by_its_recipient(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    maya = customer(db_session, "Maya")
    create_crop_request(db_session, maya, crop_name="Bok Choy")
    offer_to_grow(client, farmer)
    [notification] = offer_available_notifications(db_session)
    someone_else = customer(db_session, "Nosy")

    own = client.get("/api/notifications", headers=auth_headers(maya))
    other = client.post(
        f"/api/notifications/{notification.id}/read", headers=auth_headers(someone_else)
    )

    assert [item["type"] for item in own.json()] == ["GROW_OFFER_AVAILABLE"]
    assert other.status_code == 404


def test_every_matching_customer_is_told_once_about_each_new_offer(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    ana, ben = customer(db_session, "Ana"), customer(db_session, "Ben")
    for person in (ana, ben):
        create_crop_request(db_session, person, crop_name="Bok Choy")

    offer_to_grow(client, farmer)
    offer_to_grow(client, farmer)

    notified = [notification.user_id for notification in offer_available_notifications(db_session)]
    assert sorted(notified) == sorted([ana.id, ana.id, ben.id, ben.id])


def test_an_offer_nobody_asked_for_notifies_nobody(
    client: TestClient, db_session: Session, farmer: User
) -> None:
    response = offer_to_grow(client, farmer, crop_name="Celeriac")

    assert response.status_code == 201
    assert offer_available_notifications(db_session) == []
