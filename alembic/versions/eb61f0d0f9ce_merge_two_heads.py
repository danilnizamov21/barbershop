"""merge two heads

Revision ID: eb61f0d0f9ce
Revises: 403c155fd820
Create Date: 2026-07-15 19:12:13.395842

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'eb61f0d0f9ce'
down_revision: Union[str, Sequence[str], None] = '403c155fd820'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
