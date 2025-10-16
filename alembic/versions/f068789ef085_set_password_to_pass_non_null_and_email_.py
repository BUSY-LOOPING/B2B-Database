"""Set password to pass,non null and email to unique

Revision ID: f068789ef085
Revises: c4bb2f14b2b8
Create Date: 2025-09-18 12:26:48.359120

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f068789ef085'
down_revision: Union[str, Sequence[str], None] = 'c4bb2f14b2b8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.execute("UPDATE employee SET password = 'pass' WHERE password IS NULL;")
    
    op.execute("ALTER TABLE employee MODIFY password VARCHAR(255) NOT NULL;")
    
    op.execute("ALTER TABLE employee ADD CONSTRAINT unique_email UNIQUE (email);")

def downgrade():
    op.execute("ALTER TABLE employee DROP INDEX unique_email;")
    
    op.execute("ALTER TABLE employee MODIFY password VARCHAR(255) NULL;")