"""Convert chat_sessions.session_id to UUID

Revision ID: 8b9afc27f356
Revises: 39420d8c5dfa
Create Date: 2026-01-04 19:25:04.014425

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = '8b9afc27f356'
down_revision: Union[str, Sequence[str], None] = '39420d8c5dfa'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Ensure pgcrypto is installed for gen_random_uuid()
    op.execute("CREATE EXTENSION IF NOT EXISTS pgcrypto;")

    # 1. Add new UUID column to chat_sessions (nullable first)
    op.add_column('chat_sessions', sa.Column('session_uuid', postgresql.UUID(as_uuid=True), nullable=True, server_default=sa.text('gen_random_uuid()')))

    # 2. Add new UUID column to chat_messages (nullable first)
    op.add_column('chat_messages', sa.Column('session_uuid', postgresql.UUID(as_uuid=True), nullable=True))

    # 3. Copy values from chat_sessions to chat_messages
    op.execute("""
        UPDATE chat_messages m
        SET session_uuid = s.session_uuid
        FROM chat_sessions s
        WHERE m.session_id = s.session_id
    """)

    # 4. Make UUID columns NOT NULL
    op.alter_column('chat_sessions', 'session_uuid', nullable=False)
    op.alter_column('chat_messages', 'session_uuid', nullable=False)

    # 5. Drop old foreign key and old integer session_id
    op.drop_constraint('chat_messages_session_id_fkey', 'chat_messages', type_='foreignkey')
    op.drop_column('chat_messages', 'session_id')

    # 6. Drop old primary key on chat_sessions
    op.drop_constraint('chat_sessions_pkey', 'chat_sessions', type_='primary')
    op.drop_column('chat_sessions', 'session_id')

    # 7. Rename UUID columns to session_id
    op.alter_column('chat_sessions', 'session_uuid', new_column_name='session_id')
    op.alter_column('chat_messages', 'session_uuid', new_column_name='session_id')

    # 8. Recreate primary key and foreign key
    op.create_primary_key('chat_sessions_pkey', 'chat_sessions', ['session_id'])
    op.create_foreign_key(
        'chat_messages_session_id_fkey',
        'chat_messages', 'chat_sessions',
        ['session_id'], ['session_id'],
        ondelete='CASCADE'
    )

def downgrade():
    raise NotImplementedError("Downgrade not supported safely.")