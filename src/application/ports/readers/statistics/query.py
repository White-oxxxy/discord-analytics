from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum

from src.application.ports.readers.query import PeriodQuery
from src.domain.values.reaction.base import ReactionType


class RankingMetric(StrEnum):
    MESSAGES = "messages"
    REACTIONS = "reactions"
    VOICE = "voice"


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class StatisticsQuery(PeriodQuery):
    data_as_of: datetime


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ParticipantRankingQuery(StatisticsQuery):
    metric: RankingMetric
    limit: int = 10


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class EmojiTopQuery(PeriodQuery):
    user_id: str | None = None
    reaction_type: ReactionType | None = None
    limit: int = 10


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class MemberStatisticsQuery(StatisticsQuery):
    user_id: str
    emoji_limit: int = 10
