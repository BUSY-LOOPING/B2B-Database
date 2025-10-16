"""Add supervisor_id to employee

Revision ID: 65dc3f4df662
Revises: c1780d95de15
Create Date: 2025-09-18 09:59:45.158492

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '65dc3f4df662'
down_revision: Union[str, Sequence[str], None] = 'c1780d95de15'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('employee', sa.Column('supervisor_id', sa.Integer(), nullable=True))
    op.create_foreign_key(
        'fk_employee_supervisor_id',
        'employee', 'employee',
        ['supervisor_id'], ['id'],
        ondelete='SET NULL'
    )


def downgrade() -> None:
    op.drop_constraint('fk_employee_supervisor_id', 'employee', type_='foreignkey')
    op.drop_column('employee', 'supervisor_id')
