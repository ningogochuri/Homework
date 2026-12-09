"""add reader foreign key

Revision ID: 33d29de123dd
Revises: c9d220963094
Create Date: 2026-12-09 21:59:54.393689

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '33d29de123dd'
down_revision: Union[str, Sequence[str], None] = 'c9d220963094'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:
    op.add_column(
        'books',
        sa.Column('borrowed_by_id', sa.Integer(), nullable=True)
    )

    op.create_foreign_key(
        'fk_books_borrowed_by_id_readers',
        'books',
        'readers',
        ['borrowed_by_id'],
        ['id']
    )
    # ### end Alembic commands ###


def downgrade() -> None:
    
    op.drop_constraint(
        'fk_books_borrowed_by_id_readers',
        'books',
        type_='foreignkey'
    )

    op.drop_column('books', 'borrowed_by_id')
    # ### end Alembic commands ###
