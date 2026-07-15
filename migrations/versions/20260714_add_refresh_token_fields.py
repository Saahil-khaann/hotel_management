"""add refresh token id and hash index

Revision ID: 20260714_add_refresh_token_fields
Revises: 
Create Date: 2026-07-14 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '20260714_add_refresh_token_fields'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # add token_id and token_hash columns; make nullable to avoid blocking
    op.add_column('refresh_tokens', sa.Column('token_id', sa.String(length=64), nullable=True))
    op.add_column('refresh_tokens', sa.Column('token_hash', sa.String(length=128), nullable=True))
    op.create_index(op.f('ix_refresh_tokens_token_id'), 'refresh_tokens', ['token_id'], unique=False)
    op.create_index(op.f('ix_refresh_tokens_token_hash'), 'refresh_tokens', ['token_hash'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_refresh_tokens_token_hash'), table_name='refresh_tokens')
    op.drop_index(op.f('ix_refresh_tokens_token_id'), table_name='refresh_tokens')
    op.drop_column('refresh_tokens', 'token_hash')
    op.drop_column('refresh_tokens', 'token_id')
