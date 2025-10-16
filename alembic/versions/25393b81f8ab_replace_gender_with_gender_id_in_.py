"""Replace gender with gender_id in employee

Revision ID: 25393b81f8ab
Revises: a0c0d825d493
Create Date: 2025-09-17 10:03:25.279834

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '25393b81f8ab'
down_revision: Union[str, Sequence[str], None] = 'a0c0d825d493'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('employee', sa.Column('gender_id', sa.Integer(), nullable=True))
    
    op.execute("""
        UPDATE employee AS e
        JOIN gender AS g ON e.gender = g.name
        SET e.gender_id = g.id
    """)
    
    op.alter_column('employee', 'gender_id', existing_type=sa.Integer(), nullable=False)
    
    op.drop_column('employee', 'gender')



def downgrade() -> None:
    op.add_column('employee', sa.Column('gender', sa.String(length=50), nullable=True))
    op.execute("""
        UPDATE employee AS e
        JOIN gender AS g ON e.gender_id = g.id
        SET e.gender = g.name
    """)
    op.drop_column('employee', 'gender_id')
