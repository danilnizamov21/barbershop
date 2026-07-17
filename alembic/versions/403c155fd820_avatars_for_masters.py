"""avatars_for_masters

Revision ID: 403c155fd820
Revises: 327b86074476
Create Date: 2026-07-15 19:09:56.314885

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '403c155fd820'
down_revision: Union[str, Sequence[str], None] = '327b86074476'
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
