"""add_avatar_to_masters

Revision ID: 327b86074476
Revises: d6a37f56ce15
Create Date: 2026-07-15 19:07:25.717224

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '327b86074476'
down_revision: Union[str, Sequence[str], None] = 'd6a37f56ce15'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('masters', sa.Column('avatar', sa.Integer(), nullable=True))
    op.create_foreign_key(
        'fk_masters_avatar',  # имя ограничения
        'masters',            # таблица
        'photos',             # целевая таблица (уже существует)
        ['avatar'],           # колонка в masters
        ['id']                # колонка в photos
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('fk_masters_avatar', 'masters', type_='foreignkey')
    # Удаляем колонку
    op.drop_column('masters', 'avatar')
    pass
