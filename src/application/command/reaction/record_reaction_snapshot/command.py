from dataclasses import dataclass
from typing import Literal

from src.application.command.observation import ObservationCommand
from src.domain.values.reaction.base import ReactionKeyValue


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class RecordReactionSnapshotCommand(ObservationCommand):
    channel_id: str
    message_id: str
    reactions: frozenset[ReactionKeyValue]
    source: Literal["reconciliation"] = "reconciliation"
