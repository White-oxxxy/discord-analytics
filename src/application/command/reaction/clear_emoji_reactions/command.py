from dataclasses import dataclass
from typing import Literal

from src.application.command.observation import ObservationCommand
from src.domain.values.reaction.base import EmojiKeyValue


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ClearEmojiReactionsCommand(ObservationCommand):
    channel_id: str
    message_id: str
    emoji_key: EmojiKeyValue
    source: Literal["gateway"] = "gateway"
