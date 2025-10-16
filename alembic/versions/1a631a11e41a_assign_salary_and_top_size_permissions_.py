"""Assign salary and top_size permissions to roles

Revision ID: 1a631a11e41a
Revises: 62bb67811e49
Create Date: 2025-09-23 14:56:30.616297

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from sqlalchemy import Integer, String

# revision identifiers, used by Alembic.
revision: str = '1a631a11e41a'
down_revision: Union[str, Sequence[str], None] = '62bb67811e49'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
   
    op.execute("""
        INSERT INTO role_permissions (role_id, permission_id)
        SELECT r.id, p.id
        FROM roles r, permissions p
        WHERE r.level <= 3 AND p.name IN (
            'salary_create', 'salary_read', 'salary_update', 'salary_delete'
        )
    """)
    
    # Team Lead (level 4-5) 
    op.execute("""
        INSERT INTO role_permissions (role_id, permission_id)
        SELECT r.id, p.id
        FROM roles r, permissions p
        WHERE r.level IN (4, 5) AND p.name IN ('top_size_read', 'top_size_update')
    """)
    
    # Higher level roles 
    op.execute("""
        INSERT INTO role_permissions (role_id, permission_id)
        SELECT r.id, p.id
        FROM roles r, permissions p
        WHERE r.level <= 3 AND p.name IN (
            'top_size_create', 'top_size_read', 'top_size_update', 'top_size_delete'
        )
    """)
    
    # Roles with level 5 or above can assign roles (role management permissions)
    op.execute("""
        INSERT INTO role_permissions (role_id, permission_id)
        SELECT r.id, p.id
        FROM roles r, permissions p
        WHERE r.level >= 5 AND p.name IN ('role_update')
    """)



def downgrade() -> None:
    op.execute("""
        DELETE rp FROM role_permissions rp
        INNER JOIN permissions p ON rp.permission_id = p.id
        INNER JOIN roles r ON rp.role_id = r.id
        WHERE r.level <= 3 AND p.name IN (
            'salary_create', 'salary_read', 'salary_update', 'salary_delete'
        )
    """)
    
    op.execute("""
        DELETE rp FROM role_permissions rp
        INNER JOIN permissions p ON rp.permission_id = p.id
        INNER JOIN roles r ON rp.role_id = r.id
        WHERE r.level IN (4, 5) AND p.name IN ('top_size_read', 'top_size_update')
    """)
    
    op.execute("""
        DELETE rp FROM role_permissions rp
        INNER JOIN permissions p ON rp.permission_id = p.id
        INNER JOIN roles r ON rp.role_id = r.id
        WHERE r.level <= 3 AND p.name IN (
            'top_size_create', 'top_size_read', 'top_size_update', 'top_size_delete'
        )
    """)
    
    op.execute("""
        DELETE rp FROM role_permissions rp
        INNER JOIN permissions p ON rp.permission_id = p.id
        INNER JOIN roles r ON rp.role_id = r.id
        WHERE r.level >= 5 AND p.name IN ('role_update')
    """)