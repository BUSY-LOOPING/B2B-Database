"""Migrate data to gender table

Revision ID: a0c0d825d493
Revises: 9a440ec199ec
Create Date: 2025-09-17 09:54:16.137708

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a0c0d825d493'
down_revision: Union[str, Sequence[str], None] = '9a440ec199ec'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    connection = op.get_bind()
    
    connection.execute(
        sa.text("""
            INSERT INTO gender (name)
            SELECT DISTINCT gender FROM employee WHERE gender IS NOT NULL;
        """)
    )


def downgrade() -> None:
    op.execute("DELETE FROM gender")
