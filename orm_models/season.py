"""Model class for the Season table."""

from sqlalchemy import BigInteger, Column, String
from sqlmodel import Field, SQLModel, Relationship


class Season(SQLModel, table=True):
    """Season model."""

    __tablename__ = "season"

    season_id: int | None = Field(
        description="Primary Key",
        default=None,
        sa_column=Column(BigInteger, primary_key=True),
    )

    fbref_id: str = Field(
        description="The internal id fbref assigns to this season",
        sa_column=Column(String, index=True, nullable=False),
    )

    matches: list["Match"] = Relationship(back_populates="season")
