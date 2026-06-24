"""add content column to posts table

Revision ID: 3815b4248ae4
Revises: 951c3bf87925
Create Date: 2026-06-24 01:28:16.702158

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3815b4248ae4'
down_revision: Union[str, Sequence[str], None] = '951c3bf87925'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
