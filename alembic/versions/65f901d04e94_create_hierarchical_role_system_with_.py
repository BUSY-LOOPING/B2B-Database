"""Create hierarchical role system with email auth

Revision ID: 65f901d04e94
Revises: 9adce02f04f1
Create Date: 2025-09-17 15:40:58.360478

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '65f901d04e94'
down_revision: Union[str, Sequence[str], None] = '9adce02f04f1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('roles',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('level', sa.Integer(), nullable=False),
        sa.Column('parent_role_id', sa.Integer(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('NOW()')),
        sa.Column('updated_at', sa.DateTime(), nullable=True,  server_default=sa.text('NOW() ON UPDATE NOW()')),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name'),
        sa.UniqueConstraint('level')  
    )
    
    op.create_foreign_key(
        'fk_roles_parent_role_id', 
        'roles', 'roles',
        ['parent_role_id'], ['id'],
        ondelete='CASCADE'
    )
    
    op.create_table('permissions',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('resource', sa.String(50), nullable=False),  # 'employee', 'department'
        sa.Column('action', sa.String(50), nullable=False),    # 'create', 'read', 'update', 'delete'
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name')
    )
    
    op.create_table('role_permissions',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('role_id', sa.Integer(), nullable=False),
        sa.Column('permission_id', sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('role_id', 'permission_id')
    )
    
    op.create_foreign_key(
        'fk_role_permissions_role_id', 
        'role_permissions', 
        'roles', 
        ['role_id'], 
        ['id'], 
        ondelete='RESTRICT'
        )
    op.create_foreign_key(
        'fk_role_permissions_permission_id', 
        'role_permissions', 
        'permissions', 
        ['permission_id'], 
        ['id'], 
        ondelete='RESTRICT'
        )
    
    op.add_column('employee', sa.Column('password', sa.String(255), nullable=True)) 
    op.add_column('employee', sa.Column('role_id', sa.Integer(), nullable=True))
    op.add_column('employee', sa.Column('is_active', sa.Boolean(), nullable=False, default=True, server_default='1'))
    op.add_column('employee', sa.Column('last_login', sa.DateTime(), nullable=True))
    
    op.create_foreign_key('fk_employee_role_id', 'employee', 'roles', ['role_id'], ['id'], ondelete='RESTRICT')

def downgrade() -> None:
    op.drop_constraint('fk_employee_role_id', 'employee', type_='foreignkey')
    op.drop_column('employee', 'last_login')
    op.drop_column('employee', 'is_active')
    op.drop_column('employee', 'role_id')
    op.drop_column('employee', 'password')
    
    op.drop_constraint('fk_role_permissions_permission_id', 'role_permissions', type_='foreignkey')
    op.drop_constraint('fk_role_permissions_role_id', 'role_permissions', type_='foreignkey')
    op.drop_table('role_permissions')
    op.drop_table('permissions')
    op.drop_constraint('fk_roles_parent_role_id', 'roles', type_='foreignkey')
    op.drop_table('roles')