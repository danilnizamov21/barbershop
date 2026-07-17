"""add avatar

Revision ID: d6a37f56ce15
Revises: 86efed15e9a8
Create Date: 2026-07-15 18:54:30.981633

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd6a37f56ce15'
down_revision: Union[str, Sequence[str], None] = '86efed15e9a8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Добавляем колонку avatar в таблицу users
    op.add_column('photos', sa.Column('purpose', sa.String(), nullable=True))
    # или sa.Text() если храните большие данные
    # ### end Alembic commands ###



def downgrade() -> None:
    # Удаляем колонку avatar
    op.drop_column('photos', 'purpose')