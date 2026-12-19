from dataclasses import dataclass
from typing import Literal

from src.application.command.observation import ObservationCommand
from src.domain.values.reaction.base import ReactionKeyValue


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ObserveReactionAddedCommand(ObservationCommand):
    channel_id: str
    message_id: str
    reaction: ReactionKeyValue
    message_author_id: str | None = None
    source: Literal["gateway"] = "gateway"
