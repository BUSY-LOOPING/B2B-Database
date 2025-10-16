"""Add after insert trigger on employee

Revision ID: c4bb2f14b2b8
Revises: 65dc3f4df662
Create Date: 2025-09-18 11:53:12.204162

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c4bb2f14b2b8'
down_revision: Union[str, Sequence[str], None] = '65dc3f4df662'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.execute("DROP TRIGGER IF EXISTS trg_employee_before_insert")

    op.execute("""
CREATE TRIGGER trg_employee_before_insert
BEFORE INSERT ON employee
FOR EACH ROW
BEGIN
  IF NEW.role_id IS NULL THEN
    SET NEW.role_id = (
      SELECT id FROM roles ORDER BY level DESC LIMIT 1 OFFSET 1
    );
  END IF;
END;
""")
def downgrade() -> None:
    op.execute("""DROP TRIGGER IF EXISTS trg_employee_before_insert""")
