"""create migration_tracking table

Revision ID: bf509f073bd3
Revises: a4ec31373bdc
Create Date: 2026-04-01 15:38:45.031003

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bf509f073bd3'
down_revision: Union[str, None] = 'a4ec31373bdc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    op.create_table(
        "migration_status",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("task_name", sa.String(50), unique=True),
        sa.Column("processed", sa.Integer, default=0),
        sa.Column("total", sa.Integer),
        sa.Column("status", sa.String(20), default="running")  # running / completed
    )


def downgrade() -> None:
    op.drop_table("migration_status")
