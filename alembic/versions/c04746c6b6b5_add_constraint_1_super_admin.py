"""Add constraint 1 super admin

Revision ID: c04746c6b6b5
Revises: f068789ef085
Create Date: 2025-09-23 14:39:03.416416

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c04746c6b6b5'
down_revision: Union[str, Sequence[str], None] = 'f068789ef085'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
    CREATE TRIGGER enforce_single_super_admin
    BEFORE INSERT ON employee
    FOR EACH ROW
    BEGIN
        IF NEW.role_id IS NOT NULL THEN
            SET @role_level = (SELECT level FROM roles WHERE id = NEW.role_id);
            IF @role_level = 1 THEN
                SET @super_admin_count = (
                    SELECT COUNT(*) 
                    FROM employee e 
                    JOIN roles r ON e.role_id = r.id 
                    WHERE r.level = 1
                );
                IF @super_admin_count >= 1 THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Only one super admin is allowed';
                END IF;
            END IF;
        END IF;
    END;
    """)
    
    op.execute("""
    CREATE TRIGGER enforce_single_super_admin_update
    BEFORE UPDATE ON employee
    FOR EACH ROW
    BEGIN
        IF NEW.role_id IS NOT NULL AND (OLD.role_id IS NULL OR OLD.role_id != NEW.role_id) THEN
            SET @role_level = (SELECT level FROM roles WHERE id = NEW.role_id);
            IF @role_level = 1 THEN
                SET @super_admin_count = (
                    SELECT COUNT(*) 
                    FROM employee e 
                    JOIN roles r ON e.role_id = r.id 
                    WHERE r.level = 1 AND e.id != NEW.id
                );
                IF @super_admin_count >= 1 THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Only one super admin is allowed';
                END IF;
            END IF;
        END IF;
    END;
    """)


def downgrade() -> None:
    op.execute("DROP TRIGGER IF EXISTS enforce_single_super_admin")
    op.execute("DROP TRIGGER IF EXISTS enforce_single_super_admin_update")
    pass
