from dataclasses import dataclass

from src.application.command.observation import ObservationCommand, ObservationHandler
from src.application.command.stage.exception import CommandHandlerStageException
from src.domain.aggregates.stage.base import StageInstanceAggregate
from src.domain.event_store.base import AggregateType, StreamKey


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class StageObservationCommand(ObservationCommand):
    stage_instance_id: str
    channel_id: str


@dataclass(
    slots=True,
    kw_only=True,
)
class StageObservationHandler[T: StageObservationCommand](ObservationHandler[T]):
    async def _load_stage(
        self,
        command: T,
        conflict: type[CommandHandlerStageException],
    ) -> StageInstanceAggregate:
        key = StreamKey(
            aggregate_type=AggregateType.STAGE,
            guild_id=command.guild_id,
            entity_id=command.stage_instance_id,
        )
        stage = await self._load(key, StageInstanceAggregate)
        if (
            stage.channel_discord_id is not None
            and stage.channel_discord_id.value != command.channel_id
        ):
            raise conflict()

        return stage
