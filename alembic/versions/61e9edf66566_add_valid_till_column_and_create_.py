"""Add validity_days column and create deactivation event external_companies

Revision ID: 61e9edf66566
Revises: 70911083a62a
Create Date: 2025-09-30 09:07:39.186041

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import text


# revision identifiers, used by Alembic.
revision: str = '61e9edf66566'
down_revision: Union[str, Sequence[str], None] = '70911083a62a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'external_companies',
        sa.Column(
            'validity_days',
            sa.Integer(),
            server_default='30',
            nullable=False
        )
    )
    
    conn = op.get_bind()
    
    conn.execute(text("""
        CREATE EVENT IF NOT EXISTS deactivate_expired_companies
        ON SCHEDULE EVERY 1 DAY
        STARTS CURRENT_DATE + INTERVAL 1 DAY
        DO
          UPDATE external_companies
          SET is_active = 0
          WHERE DATE_ADD(created_at, INTERVAL validity_days DAY) < CURDATE() 
          AND is_active = 1
    """))

def downgrade() -> None:
    conn = op.get_bind()
    
    conn.execute(text("DROP EVENT IF EXISTS deactivate_expired_companies"))
    
    op.drop_column('external_companies', 'validity_days')
