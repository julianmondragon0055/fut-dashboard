"""Model class for the Player table."""

from datetime import datetime

from sqlalchemy import BigInteger, Column, String, DateTime
from sqlmodel import Field, SQLModel, Relationship


class Player(SQLModel, table=True):
    """Player model."""

    __tablename__ = "player"

    player_id: int | None = Field(
        description="Primary Key",
        default=None,
        sa_column=Column(BigInteger, primary_key=True),
    )

    fbref_id: str = Field(
        description="The internal id fbref assigns to this player",
        sa_column=Column(String(255), index=True, nullable=False),
    )

    name: str = Field(
        description="The name of the player.",
        sa_column=Column(String(255), nullable=False),
    )

    birthday: datetime = Field(
        description="The birthday of the player",
        sa_column=Column(DateTime(timezone=False), nullable=False),
    )

    player_matches: list["PlayerMatchStats"] = Relationship(back_populates="player")
