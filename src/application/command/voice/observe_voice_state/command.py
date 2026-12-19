from dataclasses import dataclass
from typing import Literal

from src.application.command.voice.state import VoiceStateCommand


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ObserveVoiceStateCommand(VoiceStateCommand):
    source: Literal["gateway"] = "gateway"
