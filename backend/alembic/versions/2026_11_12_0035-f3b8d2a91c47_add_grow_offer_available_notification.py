"""add grow offer available notification

Revision ID: f3b8d2a91c47
Revises: e1a7c4b9d2f3
Create Date: 2026-11-12 00:35:00.000000

"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'f3b8d2a91c47'
down_revision: Union[str, Sequence[str], None] = 'e1a7c4b9d2f3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

PREVIOUS_TYPES = "'GROW_OFFER_CONFIRMED', 'CROP_UPDATE_POSTED', 'CROP_READY', 'GROW_OFFER_CANCELLED'"


def upgrade() -> None:
    op.drop_constraint(op.f('ck_notifications_type_allowed'), 'notifications', type_='check')
    op.create_check_constraint(
        op.f('ck_notifications_type_allowed'),
        'notifications',
        f"type IN ({PREVIOUS_TYPES}, 'GROW_OFFER_AVAILABLE')",
    )


def downgrade() -> None:
    # The earlier rule does not allow the new type, so those notifications go first.
    op.execute("DELETE FROM notifications WHERE type = 'GROW_OFFER_AVAILABLE'")
    op.drop_constraint(op.f('ck_notifications_type_allowed'), 'notifications', type_='check')
    op.create_check_constraint(
        op.f('ck_notifications_type_allowed'),
        'notifications',
        f"type IN ({PREVIOUS_TYPES})",
    )
