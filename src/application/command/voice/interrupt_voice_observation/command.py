from dataclasses import dataclass
from typing import Literal

from src.application.command.observation import ObservationCommand


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class InterruptVoiceObservationCommand(ObservationCommand):
    user_id: str
    source: Literal["gateway"] = "gateway"
