"""Populate test roles and users with email auth

Revision ID: eb343518ef9a
Revises: 65f901d04e94
Create Date: 2025-09-17 15:51:33.178728

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from sqlalchemy import text



# revision identifiers, used by Alembic.
revision: str = 'eb343518ef9a'
down_revision: Union[str, Sequence[str], None] = '65f901d04e94'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    roles_table = table('roles',
        column('id', sa.Integer),
        column('name', sa.String),
        column('description', sa.Text),
        column('level', sa.Integer),
        column('parent_role_id', sa.Integer),
        column('created_at', sa.DateTime)
    )
    
    permissions_table = table('permissions',
        column('id', sa.Integer),
        column('name', sa.String),
        column('description', sa.Text),
        column('resource', sa.String),
        column('action', sa.String)
    )
    
    role_permissions_table = table('role_permissions',
        column('role_id', sa.Integer),
        column('permission_id', sa.Integer)
    )
    
    connection = op.get_bind()
    
    connection.execute(roles_table.insert().values([
        {'id': 1, 'name': 'Super Admin', 'description': 'Level 1 - Ultimate control, only one person', 'level': 1, 'parent_role_id': None, 'created_at': '2025-09-17 15:30:00'},
        {'id': 2, 'name': 'System Admin', 'description': 'Level 2 - System-wide administration', 'level': 2, 'parent_role_id': 1, 'created_at': '2025-09-17 15:30:00'},
        {'id': 3, 'name': 'Department Manager', 'description': 'Level 3 - Manages department operations', 'level': 3, 'parent_role_id': 2, 'created_at': '2025-09-17 15:30:00'},
        {'id': 4, 'name': 'Team Lead', 'description': 'Level 4 - Manages team members', 'level': 4, 'parent_role_id': 3, 'created_at': '2025-09-17 15:30:00'},
        {'id': 5, 'name': 'Senior Employee', 'description': 'Level 5 - Senior staff member', 'level': 5, 'parent_role_id': 4, 'created_at': '2025-09-17 15:30:00'},
        {'id': 6, 'name': 'Employee', 'description': 'Level 6 - Regular employee', 'level': 6, 'parent_role_id': 5, 'created_at': '2025-09-17 15:30:00'},
        {'id': 7, 'name': 'Intern', 'description': 'Level 7 - Trainee/Intern', 'level': 7, 'parent_role_id': 6, 'created_at': '2025-09-17 15:30:00'}
    ]))
    
    connection.execute(permissions_table.insert().values([
        # Employee permissions
        {'id': 1, 'name': 'employee_create', 'description': 'Create new employees', 'resource': 'employee', 'action': 'create'},
        {'id': 2, 'name': 'employee_read', 'description': 'View employees', 'resource': 'employee', 'action': 'read'},
        {'id': 3, 'name': 'employee_update', 'description': 'Update employee details', 'resource': 'employee', 'action': 'update'},
        {'id': 4, 'name': 'employee_delete', 'description': 'Delete employees', 'resource': 'employee', 'action': 'delete'},
        
        # Department permissions
        {'id': 5, 'name': 'department_create', 'description': 'Create departments', 'resource': 'department', 'action': 'create'},
        {'id': 6, 'name': 'department_read', 'description': 'View departments', 'resource': 'department', 'action': 'read'},
        {'id': 7, 'name': 'department_update', 'description': 'Update departments', 'resource': 'department', 'action': 'update'},
        {'id': 8, 'name': 'department_delete', 'description': 'Delete departments', 'resource': 'department', 'action': 'delete'},
        
        # Role management permissions
        {'id': 9, 'name': 'role_create', 'description': 'Create roles', 'resource': 'role', 'action': 'create'},
        {'id': 10, 'name': 'role_read', 'description': 'View roles', 'resource': 'role', 'action': 'read'},
        {'id': 11, 'name': 'role_update', 'description': 'Update roles', 'resource': 'role', 'action': 'update'},
        {'id': 12, 'name': 'role_delete', 'description': 'Delete roles', 'resource': 'role', 'action': 'delete'},
        
        # System permissions
        {'id': 13, 'name': 'system_backup', 'description': 'System backup operations', 'resource': 'system', 'action': 'backup'},
        {'id': 14, 'name': 'system_settings', 'description': 'Manage system settings', 'resource': 'system', 'action': 'settings'}
    ]))
    
    connection.execute(role_permissions_table.insert().values([
        # Super Admin (Level 1) - All permissions
        {'role_id': 1, 'permission_id': 1}, {'role_id': 1, 'permission_id': 2}, {'role_id': 1, 'permission_id': 3}, {'role_id': 1, 'permission_id': 4},
        {'role_id': 1, 'permission_id': 5}, {'role_id': 1, 'permission_id': 6}, {'role_id': 1, 'permission_id': 7}, {'role_id': 1, 'permission_id': 8},
        {'role_id': 1, 'permission_id': 9}, {'role_id': 1, 'permission_id': 10}, {'role_id': 1, 'permission_id': 11}, {'role_id': 1, 'permission_id': 12},
        {'role_id': 1, 'permission_id': 13}, {'role_id': 1, 'permission_id': 14},
        
        # System Admin (Level 2) - Most permissions except role creation
        {'role_id': 2, 'permission_id': 1}, {'role_id': 2, 'permission_id': 2}, {'role_id': 2, 'permission_id': 3}, {'role_id': 2, 'permission_id': 4},
        {'role_id': 2, 'permission_id': 5}, {'role_id': 2, 'permission_id': 6}, {'role_id': 2, 'permission_id': 7}, {'role_id': 2, 'permission_id': 8},
        {'role_id': 2, 'permission_id': 10}, {'role_id': 2, 'permission_id': 13}, {'role_id': 2, 'permission_id': 14},
        
        # Department Manager (Level 3)
        {'role_id': 3, 'permission_id': 1}, {'role_id': 3, 'permission_id': 2}, {'role_id': 3, 'permission_id': 3},
        {'role_id': 3, 'permission_id': 5}, {'role_id': 3, 'permission_id': 6}, {'role_id': 3, 'permission_id': 7},
        
        # Team Lead (Level 4)
        {'role_id': 4, 'permission_id': 2}, {'role_id': 4, 'permission_id': 3}, {'role_id': 4, 'permission_id': 6},
        
        # Senior Employee (Level 5)
        {'role_id': 5, 'permission_id': 2}, {'role_id': 5, 'permission_id': 6},
        
        # Employee (Level 6) - Basic read permissions
        {'role_id': 6, 'permission_id': 2}, {'role_id': 6, 'permission_id': 6},
        
        # Intern (Level 7) - Very limited permissions
        {'role_id': 7, 'permission_id': 2}
    ]))
    
    connection.execute(text("UPDATE employee SET email = 'superadmin@company.com', password = 'admin123', role_id = 1, is_active = 1 WHERE id = 1"))
    connection.execute(text("UPDATE employee SET email = 'john.sysadmin@company.com', password = 'sys123', role_id = 2, is_active = 1 WHERE id = 2"))
    connection.execute(text("UPDATE employee SET email = 'sarah.tech@company.com', password = 'tech123', role_id = 2, is_active = 1 WHERE id = 3"))
    connection.execute(text("UPDATE employee SET email = 'mike.manager@company.com', password = 'mgr123', role_id = 3, is_active = 1 WHERE id = 4"))
    connection.execute(text("UPDATE employee SET email = 'lisa.director@company.com', password = 'dir123', role_id = 3, is_active = 1 WHERE id = 5"))
    connection.execute(text("UPDATE employee SET email = 'david.lead@company.com', password = 'lead123', role_id = 4, is_active = 1 WHERE id = 6"))
    connection.execute(text("UPDATE employee SET email = 'emma.super@company.com', password = 'super123', role_id = 4, is_active = 1 WHERE id = 7"))
    connection.execute(text("UPDATE employee SET email = 'robert.senior@company.com', password = 'senior123', role_id = 5, is_active = 1 WHERE id = 8"))
    connection.execute(text("UPDATE employee SET email = 'anna.expert@company.com', password = 'expert123', role_id = 5, is_active = 1 WHERE id = 9"))
    connection.execute(text("UPDATE employee SET email = 'tom.emp@company.com', password = 'emp123', role_id = 6, is_active = 1 WHERE id = 10"))


def downgrade() -> None:
    connection = op.get_bind()
    connection.execute("DELETE FROM role_permissions")
    connection.execute("DELETE FROM permissions")
    connection.execute("UPDATE employee SET role_id = NULL, password = NULL, is_active = 1")
    connection.execute("DELETE FROM roles")