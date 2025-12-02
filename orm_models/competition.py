"""Model class for the Competition table."""

from sqlalchemy import BigInteger, Column, String
from sqlmodel import Field, SQLModel, Relationship


class Competition(SQLModel, table=True):
    """Competition model."""

    __tablename__ = "competition"

    competition_id: int | None = Field(
        description="Primary Key",
        default=None,
        sa_column=Column(BigInteger, primary_key=True),
    )

    fbref_id: str = Field(
        description="The internal id fbref assigns to this competition",
        sa_column=Column(String(255), index=True, nullable=False),
    )

    name: str = Field(
        description="The name of the competition.",
        sa_column=Column(String(255), nullable=False),
    )

    matches: list["Match"] = Relationship(back_populates="competition")
