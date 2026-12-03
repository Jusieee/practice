"""initial schema

Revision ID: b931617e411e
Revises: 
Create Date: 2026-11-29 11:54:28.008246

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b931617e411e'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "product",

        sa.Column(
            "id",
            sa.Integer(),
            sa.Identity(always=True),
            primary_key=True
        ),
        sa.Column(
            "name",
            sa.String(100),
            nullable=False
        ),
        sa.Column(
            "price",
            sa.Numeric(10, 2),
            nullable=False
        ),
        sa.Column(
            "stock",
            sa.Integer(),
            nullable=False,
            server_default=sa.text("0")
        ),

        sa.CheckConstraint(
            "price > 0",
            name="check_product_price"
        ),
        sa.CheckConstraint(
            "stock >= 0",
            name="check_product_stock"
        ),
        sa.UniqueConstraint(
            "name",
            name="uq_product_name"
        )
    )


def downgrade() -> None:
    op.drop_table("product")
