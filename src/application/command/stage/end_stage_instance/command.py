from dataclasses import dataclass
from typing import Literal

from src.application.command.stage.observation import StageObservationCommand


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class EndStageInstanceCommand(StageObservationCommand):
    source: Literal["gateway"] = "gateway"
