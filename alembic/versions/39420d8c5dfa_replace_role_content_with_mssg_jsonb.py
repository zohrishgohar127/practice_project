"""replace role content with mssg jsonb

Revision ID: 39420d8c5dfa
Revises: 1ebadcc80329
Create Date: 2025-12-29 20:27:09.789831

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = '39420d8c5dfa'
down_revision: Union[str, Sequence[str], None] = '1ebadcc80329'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # 1. Add JSONB column
    op.add_column(
        "chat_messages",
        sa.Column(
            "mssg",
            postgresql.JSONB(),
            nullable=False,
            server_default=sa.text("'[]'::jsonb")
        )
    )

    # 2. Drop old columns
    op.drop_column("chat_messages", "role")
    op.drop_column("chat_messages", "content")


def downgrade():
    # 1. Re-add old columns
    op.add_column(
        "chat_messages",
        sa.Column("role", sa.String(), nullable=False)
    )
    op.add_column(
        "chat_messages",
        sa.Column("content", sa.Text(), nullable=False)
    )

    # 2. Remove JSONB column
    op.drop_column("chat_messages", "mssg")