from dataclasses import dataclass
from typing import Literal

from src.application.command.stage.observation import StageObservationCommand


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class DiscoverStageInstanceCommand(StageObservationCommand):
    topic: str
    source: Literal["reconciliation"] = "reconciliation"
