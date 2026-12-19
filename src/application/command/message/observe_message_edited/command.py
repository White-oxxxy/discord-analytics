from dataclasses import dataclass, field
from typing import Literal

from src.application.command.observation import ObservationCommand
from src.domain.values.message.base import MessageContentValue


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ObserveMessageEditedCommand(ObservationCommand):
    channel_id: str
    message_id: str
    author_id: str | None = None
    content: MessageContentValue | None = field(default=None, repr=False)
    source: Literal["gateway"] = "gateway"
