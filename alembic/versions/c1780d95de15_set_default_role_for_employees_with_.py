"""Set default role for employees with null role_id

Revision ID: c1780d95de15
Revises: eb343518ef9a
Create Date: 2025-09-17 16:34:24.778728

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c1780d95de15'
down_revision: Union[str, Sequence[str], None] = 'eb343518ef9a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        UPDATE employee 
        SET role_id = 6 
        WHERE role_id IS NULL
    """)


def downgrade() -> None:
    op.execute("""
        UPDATE employee 
        SET role_id = NULL 
        WHERE role_id = 6
    """)
