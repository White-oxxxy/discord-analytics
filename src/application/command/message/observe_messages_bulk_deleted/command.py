from dataclasses import dataclass
from typing import Literal

from src.application.command.observation import ObservationCommand


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ObserveMessagesBulkDeletedCommand(ObservationCommand):
    channel_id: str
    message_ids: tuple[str, ...]
    source: Literal["gateway"] = "gateway"
