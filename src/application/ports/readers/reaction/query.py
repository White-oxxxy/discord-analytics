from dataclasses import dataclass

from src.application.ports.readers.query import AnalyticsScope, PageQuery
from src.domain.values.reaction.base import ReactionType


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ReactionHistoryQuery(PageQuery):
    message_id: str | None = None
    actor_id: str | None = None
    action: str | None = None
    reaction_type: ReactionType | None = None


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ActiveReactionsQuery(AnalyticsScope):
    message_id: str
