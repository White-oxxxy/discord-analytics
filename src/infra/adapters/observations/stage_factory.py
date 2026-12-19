from dataclasses import dataclass

from src.application.command.stage.validator import StageCommand
from src.infra.adapters.inbox_outbox.exception.inbox import (
    InboxMessageRejectedException,
)
from src.infra.adapters.message_broker.integration_events.base import (
    BaseIntegrationEvent,
)
from src.infra.adapters.message_broker.integration_events.stage_observation import (
    StageDeletionObservedIntegrationEvent,
    StageInstanceObservedIntegrationEvent,
    StageUpdateObservedIntegrationEvent,
)
from src.infra.adapters.observations.stage_convertor import StageObservationConvertor
from src.infra.adapters.observations.stage_validator import StageObservationValidator


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class StageCommandFactory:
    _validator: StageObservationValidator
    _convertor: StageObservationConvertor

    def to_command(self, event: BaseIntegrationEvent) -> StageCommand:
        self._validator.validate(event)

        match event:
            case StageInstanceObservedIntegrationEvent(source="gateway"):
                return self._convertor.from_create(event)

            case StageInstanceObservedIntegrationEvent(source="reconciliation"):
                return self._convertor.from_snapshot(event)

            case StageUpdateObservedIntegrationEvent():
                return self._convertor.from_update(event)

            case StageDeletionObservedIntegrationEvent():
                return self._convertor.from_delete(event)

            case _:
                raise InboxMessageRejectedException(event_id=event.event_id)
