"""add salary column to employee

Revision ID: 6cd15e561292
Revises: 25393b81f8ab
Create Date: 2025-09-17 12:41:50.682918

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6cd15e561292'
down_revision: Union[str, Sequence[str], None] = '25393b81f8ab'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('employee', sa.Column('salary', sa.Numeric(precision=10, scale=2), nullable=True))

def downgrade() -> None:
    op.drop_column('employee', 'salary')
