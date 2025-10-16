"""Set default is_active 1 to external_companies

Revision ID: 70911083a62a
Revises: 640c6380b676
Create Date: 2025-09-25 09:48:44.936775

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '70911083a62a'
down_revision: Union[str, Sequence[str], None] = '640c6380b676'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        UPDATE external_companies 
        SET is_active = 1
        WHERE is_active IS NULL
    """)
    
    op.alter_column(
        'external_companies',
        'is_active',
        server_default=sa.text('1'),
        existing_type=sa.Boolean(),  
        existing_nullable=False      
    )


def downgrade() -> None:
    op.alter_column(
        'external_companies',
        'is_active',
        server_default=None,
        existing_type=sa.Boolean(),  
        existing_nullable=False
    )
    
    op.execute("""
        UPDATE external_companies 
        SET is_active = NULL
        WHERE is_active = 1
    """)