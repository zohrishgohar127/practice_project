"""add role column to signup table

Revision ID: c893ea827686
Revises: 8b9afc27f356
Create Date: 2026-01-08 18:05:11.117668

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = 'c893ea827686'
down_revision: Union[str, Sequence[str], None] = '8b9afc27f356'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column(
        'signUp',
        sa.Column('role', sa.String(), nullable=False, server_default='user')
    )


def downgrade():
    op.drop_column('signUp', 'role')