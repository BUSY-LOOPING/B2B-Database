"""Add foreign key constraint gender_id references gender(id)

Revision ID: 9adce02f04f1
Revises: 0b3d4afa8f61
Create Date: 2025-09-17 14:39:29.079910

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9adce02f04f1'
down_revision: Union[str, Sequence[str], None] = '0b3d4afa8f61'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_foreign_key(
        constraint_name='fk_employee_gender_id_gender',
        source_table='employee',
        referent_table='gender',
        local_cols=['gender_id'],
        remote_cols=['id'],
        ondelete='RESTRICT' 
    )


def downgrade() -> None:
    op.drop_constraint(
        constraint_name='fk_employee_gender_id_gender',
        table_name='employee',
        type_='foreignkey'
    )
