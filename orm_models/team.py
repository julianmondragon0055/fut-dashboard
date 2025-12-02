"""Model class for the Team table."""

from sqlalchemy import BigInteger, Column, String, Integer
from sqlmodel import Field, SQLModel, Relationship


class Team(SQLModel, table=True):
    """Team model."""

    __tablename__ = "team"

    team_id: int | None = Field(
        description="Primary Key",
        default=None,
        sa_column=Column(BigInteger, primary_key=True),
    )

    fbref_id: str = Field(
        description="The internal id fbref assigns to this team",
        sa_column=Column(String(255), index=True, nullable=False),
    )

    name: str = Field(
        description="The name of the team.", sa_column=Column(String, nullable=False)
    )

    year_founded: int | None = Field(
        description="The year the team was founded",
        sa_column=Column(Integer, nullable=True),
    )

    city: str | None = Field(
        description="The city this team was founded in",
        sa_column=Column(String(255), nullable=True),
    )

    home_matches: list["Match"] = Relationship(back_populates="home_team")
    away_matches: list["Match"] = Relationship(back_populates="away_team")
