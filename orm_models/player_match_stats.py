"""Model class for the PlayerMatchStats table."""

from sqlalchemy import BigInteger, Column, Float, Boolean, ForeignKey, Integer
from sqlmodel import Field, SQLModel, Relationship


class PlayerMatchStats(SQLModel, table=True):
    """PlayerMatchStats model."""

    __tablename__ = "player_match_stats"

    player_match_id: int | None = Field(
        description="Primary Key",
        default=None,
        sa_column=Column(BigInteger, primary_key=True),
    )

    player_id: int = Field(
        description="Foreign key to the player these stats belong to",
        sa_column=Column(
            BigInteger, ForeignKey("player.player_id"), index=True, nullable=False
        ),
    )

    match_id: int = Field(
        description="Foreign key to the match these stats belong to",
        sa_column=Column(
            BigInteger, ForeignKey("match.match_id"), index=True, nullable=False
        ),
    )

    start: bool = Field(
        description="Boolean describing if the player started this match.",
        sa_column=Column(Boolean, nullable=True),
    )

    minutes: int = Field(
        description="The number of minutes played",
        sa_column=Column(Integer, nullable=True),
    )

    goals: int = Field(
        description="The number of goals scored",
        sa_column=Column(Integer, nullable=True),
    )

    assists: int = Field(
        description="The number of assists made",
        sa_column=Column(Integer, nullable=True),
    )

    pk: int = Field(
        description="Penalties scored", sa_column=Column(Integer, nullable=True)
    )

    pk_att: int = Field(
        description="Penalties attempted", sa_column=Column(Integer, nullable=True)
    )

    shots: int = Field(
        description="Total shots", sa_column=Column(Integer, nullable=True)
    )

    sot: int = Field(
        description="Shots on target", sa_column=Column(Integer, nullable=True)
    )

    card_y: int = Field(
        description="Number of yellow cards", sa_column=Column(Integer, nullable=True)
    )

    card_r: int = Field(
        description="Number of red cards", sa_column=Column(Integer, nullable=True)
    )

    touches: int = Field(
        description="Number of touches on the ball",
        sa_column=Column(Integer, nullable=True),
    )

    tackles: int = Field(
        description="Number of players tackled",
        sa_column=Column(Integer, nullable=True),
    )

    interceptions: int = Field(
        description="Number of interceptions", sa_column=Column(Integer, nullable=True)
    )

    blocks: int = Field(
        description="Number of shots blocked", sa_column=Column(Integer, nullable=True)
    )

    xG: float = Field(
        description="Expected Goals", sa_column=Column(Float, nullable=True)
    )

    npxG: float = Field(
        description="Non-penalty xG", sa_column=Column(Float, nullable=True)
    )

    xAG: float = Field(
        description="Expected assists", sa_column=Column(Float, nullable=True)
    )

    sca: int = Field(
        description="Shot creating actions", sa_column=Column(Integer, nullable=True)
    )

    gca: int = Field(
        description="Goal creating actions", sa_column=Column(Integer, nullable=True)
    )

    pass_cmp: int = Field(
        description="Passes completed", sa_column=Column(Integer, nullable=True)
    )

    pass_att: int = Field(
        description="Passes attempted", sa_column=Column(Integer, nullable=True)
    )

    pass_cmp_percent: float = Field(
        description="Percentage of passes completed",
        sa_column=Column(Float, nullable=True),
    )

    pass_prog: int = Field(
        description="Progressive passes", sa_column=Column(Integer, nullable=True)
    )

    carries: int = Field(
        description="Number of carries", sa_column=Column(Integer, nullable=True)
    )

    carries_prog: int = Field(
        description="Number of progressive carries",
        sa_column=Column(Integer, nullable=True),
    )

    to_att: int = Field(
        description="Take-ons attempted", sa_column=Column(Integer, nullable=True)
    )

    to_succ: int = Field(
        description="Take-ons succeeded", sa_column=Column(Integer, nullable=True)
    )

    player: "Player" = Relationship(back_populates="player_matches")
    match: "Match" = Relationship(back_populates="player_matches")
