"""Add salary and top_size permissions

Revision ID: 62bb67811e49
Revises: c04746c6b6b5
Create Date: 2025-09-23 14:53:52.215439

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from sqlalchemy import Integer, String


# revision identifiers, used by Alembic.
revision: str = '62bb67811e49'
down_revision: Union[str, Sequence[str], None] = 'c04746c6b6b5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    permissions_table = table('permissions',
        column('name', String),
        column('description', String),
        column('resource', String),
        column('action', String)
    )
    
    # salary
    op.bulk_insert(permissions_table, [
        {
            'name': 'salary_create',
            'description': 'Create employee salary records',
            'resource': 'salary',
            'action': 'create'
        },
        {
            'name': 'salary_read',
            'description': 'View employee salary information',
            'resource': 'salary',
            'action': 'read'
        },
        {
            'name': 'salary_update',
            'description': 'Update employee salary information',
            'resource': 'salary',
            'action': 'update'
        },
        {
            'name': 'salary_delete',
            'description': 'Delete employee salary records',
            'resource': 'salary',
            'action': 'delete'
        },
        # Top size 
        {
            'name': 'top_size_create',
            'description': 'Create employee top size records',
            'resource': 'top_size',
            'action': 'create'
        },
        {
            'name': 'top_size_read',
            'description': 'View employee top size information',
            'resource': 'top_size',
            'action': 'read'
        },
        {
            'name': 'top_size_update',
            'description': 'Update employee top size information',
            'resource': 'top_size',
            'action': 'update'
        },
        {
            'name': 'top_size_delete',
            'description': 'Delete employee top size records',
            'resource': 'top_size',
            'action': 'delete'
        }
    ])


def downgrade() -> None:
    op.execute("""
        DELETE FROM permissions 
        WHERE name IN (
            'salary_create', 'salary_read', 'salary_update', 'salary_delete',
            'top_size_create', 'top_size_read', 'top_size_update', 'top_size_delete'
        )
    """)
