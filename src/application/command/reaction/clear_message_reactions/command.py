from dataclasses import dataclass
from typing import Literal

from src.application.command.observation import ObservationCommand


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ClearMessageReactionsCommand(ObservationCommand):
    channel_id: str
    message_id: str
    source: Literal["gateway"] = "gateway"
