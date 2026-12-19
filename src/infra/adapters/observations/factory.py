from dataclasses import dataclass

from src.application.command.message.validator import MessageCommand
from src.domain.values.exception import ValueObjectException
from src.infra.adapters.inbox_outbox.exception.inbox import (
    InboxMessageRejectedException,
)
from src.infra.adapters.message_broker.integration_events.base import (
    BaseIntegrationEvent,
)
from src.infra.adapters.message_broker.integration_events.observation import (
    MessageDeletionObservedIntegrationEvent,
    MessageObservedIntegrationEvent,
    MessagesBulkDeletionObservedIntegrationEvent,
    MessageUpdateObservedIntegrationEvent,
)
from src.infra.adapters.observations.convertor import MessageObservationConvertor
from src.infra.adapters.observations.validator import MessageObservationValidator


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class MessageCommandFactory:
    _validator: MessageObservationValidator
    _convertor: MessageObservationConvertor

    def to_command(self, event: BaseIntegrationEvent) -> MessageCommand:
        self._validator.validate(event)

        try:
            match event:
                case MessageObservedIntegrationEvent(source="gateway"):
                    return self._convertor.from_gateway(event)

                case MessageObservedIntegrationEvent(source="history"):
                    return self._convertor.from_history(event)

                case MessageUpdateObservedIntegrationEvent():
                    return self._convertor.from_update(event)

                case MessageDeletionObservedIntegrationEvent():
                    return self._convertor.from_delete(event)

                case MessagesBulkDeletionObservedIntegrationEvent():
                    return self._convertor.from_bulk_delete(event)

                case _:
                    raise InboxMessageRejectedException(event_id=event.event_id)

        except (ValueObjectException, ValueError) as err:
            raise InboxMessageRejectedException(event_id=event.event_id) from err
