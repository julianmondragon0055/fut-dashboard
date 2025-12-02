"""Model class for the Match table."""

from datetime import datetime

from sqlalchemy import BigInteger, Column, DateTime, ForeignKey, Integer
from sqlmodel import Field, SQLModel, Relationship


class Match(SQLModel, table=True):
    """Condition Occurrence model."""

    __tablename__ = "match"

    match_id: int | None = Field(
        description="Primary Key",
        default=None,
        sa_column=Column(BigInteger, primary_key=True),
    )

    fbref_id: int = Field(
        description="The internal id fbref assigns to this match",
        sa_column=Column(BigInteger, index=True, nullable=False),
    )

    competition_id: int = Field(
        description="Foreign key to the competition this match was played in.",
        sa_column=Column(
            BigInteger,
            ForeignKey("competition.competition_id"),
            index=True,
            nullable=False,
        ),
    )

    season_id: int = Field(
        description="Foreign key to the season this match was played in.",
        sa_column=Column(
            BigInteger, ForeignKey("season.season_id"), index=True, nullable=False
        ),
    )

    home_team_id: int = Field(
        description="Foreign key to the home team fbref_id",
        sa_column=Column(
            BigInteger, ForeignKey("team.team_id"), index=True, nullable=False
        ),
    )

    away_team_id: int = Field(
        description="Foreign key to the away team fbref_id",
        sa_column=Column(
            BigInteger, ForeignKey("team.team_id"), index=True, nullable=False
        ),
    )

    home_score: int = Field(
        description="The score of the home team",
        sa_column=Column(Integer, nullable=False),
    )

    away_score: int = Field(
        description="The score of the away team",
        sa_column=Column(Integer, nullable=False),
    )

    date: datetime = Field(
        description="The date this match was played on",
        sa_column=Column(DateTime(timezone=False), nullable=False),
    )

    competition: "Competition" = Relationship(back_populates="matches")
    season: "Season" = Relationship(back_populates="matches")
    home_team: "Team" = Relationship(back_populates="home_matches")
    away_team: "Team" = Relationship(back_populates="away_matches")
    player_matches: list["PlayerMatchStats"] = Relationship(back_populates="match")
