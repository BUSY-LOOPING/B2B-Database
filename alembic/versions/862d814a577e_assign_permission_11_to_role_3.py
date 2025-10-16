"""Assign permission 11 to role 3

Revision ID: 862d814a577e
Revises: 1a631a11e41a
Create Date: 2025-09-23 15:03:22.929941

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '862d814a577e'
down_revision: Union[str, Sequence[str], None] = '1a631a11e41a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        INSERT IGNORE INTO role_permissions (role_id, permission_id)
        SELECT r.id, p.id
        FROM roles r, permissions p
        WHERE r.level <= 5 AND p.name = 'role_update'
    """)


def downgrade() -> None:
    op.execute("""
        DELETE rp FROM role_permissions rp
        INNER JOIN permissions p ON rp.permission_id = p.id
        INNER JOIN roles r ON rp.role_id = r.id
        WHERE r.level <= 5 AND p.name = 'role_update'
    """)
