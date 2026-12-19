from dataclasses import dataclass
from typing import Literal

from src.application.command.message.origin import MessageOriginCommand


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ObserveMessageCreatedCommand(MessageOriginCommand):
    source: Literal["gateway"] = "gateway"
