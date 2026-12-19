from dataclasses import dataclass
from typing import Literal

from src.application.command.observation import ObservationCommand


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ObserveMessageDeletedCommand(ObservationCommand):
    channel_id: str
    message_id: str
    author_id: str | None = None
    source: Literal["gateway"] = "gateway"
