"""Migrate data from mock_data to normalized tables

Revision ID: 0658c4ff4691
Revises: f504140af08f
Create Date: 2025-09-17 09:32:45.480316

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0658c4ff4691'
down_revision: Union[str, Sequence[str], None] = 'f504140af08f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    connection = op.get_bind()

    connection.execute(
        sa.text("INSERT IGNORE INTO position (name) SELECT DISTINCT position FROM mock_data WHERE position IS NOT NULL;")
    )

    connection.execute(
        sa.text("INSERT IGNORE INTO department (name) SELECT DISTINCT department FROM mock_data WHERE department IS NOT NULL;")
    )

    connection.execute(
        sa.text("INSERT IGNORE INTO top_size (label) SELECT DISTINCT top_size FROM mock_data WHERE top_size IS NOT NULL;")
    )

    results = connection.execute(
        sa.text("SELECT id, first_name, last_name, gender, email, date_started, position, department, top_size, region FROM mock_data;")
    ).fetchall()

    for row in results:
        position_id = connection.execute(
            sa.text("SELECT id FROM position WHERE name = :name"), {'name': row.position}
        ).scalar()
        department_id = connection.execute(
            sa.text("SELECT id FROM department WHERE name = :name"), {'name': row.department}
        ).scalar()
        top_size_id = connection.execute(
            sa.text("SELECT id FROM top_size WHERE label = :label"), {'label': row.top_size}
        ).scalar()

        connection.execute(
            sa.text("""
                INSERT INTO employee (id, first_name, last_name, gender, email, date_started, position_id, department_id, top_size_id, region)
                VALUES (:id, :first_name, :last_name, :gender, :email, :date_started, :position_id, :department_id, :top_size_id, :region)
            """), {
                'id': row.id,
                'first_name': row.first_name,
                'last_name': row.last_name,
                'gender': row.gender,
                'email': row.email,
                'date_started': row.date_started,
                'position_id': position_id,
                'department_id': department_id,
                'top_size_id': top_size_id,
                'region': row.region
            }
        )


def downgrade():
    op.execute("DELETE FROM employee")
    op.execute("DELETE FROM top_size")
    op.execute("DELETE FROM department")
    op.execute("DELETE FROM position")
