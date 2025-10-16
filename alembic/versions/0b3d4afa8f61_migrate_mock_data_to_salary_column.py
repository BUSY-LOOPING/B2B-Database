"""migrate mock data to salary column

Revision ID: 0b3d4afa8f61
Revises: 6cd15e561292
Create Date: 2025-09-17 12:43:41.161211

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0b3d4afa8f61'
down_revision: Union[str, Sequence[str], None] = '6cd15e561292'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        UPDATE employee e
        JOIN mock_data m ON e.id = m.id
        SET e.salary = CAST(REPLACE(m.salary, '$', '') AS DECIMAL(10,2))
    """)


def downgrade() -> None:
    op.execute("""
        UPDATE employee
        SET salary = NULL
    """)
