"""add chat_sessions table

Revision ID: 3fca6ff13e5a
Revises: 6cb2fe73e741
Create Date: 2025-12-27 14:20:15.891948

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import func


# revision identifiers, used by Alembic.
revision: str = '3fca6ff13e5a'
down_revision: Union[str, Sequence[str], None] = '6cb2fe73e741'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        "chat_sessions",
        sa.Column("session_id", sa.Integer, primary_key=True),
        sa.Column("signup_id", sa.Integer, nullable=False),
        sa.Column("is_active", sa.Boolean, server_default=sa.true(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=func.now(),
            nullable=False,
        ),
    )


def downgrade():
    op.drop_table("chat_sessions")