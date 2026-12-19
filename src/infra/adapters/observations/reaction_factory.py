from dataclasses import dataclass

from src.application.command.reaction.validator import ReactionCommand
from src.domain.values.exception import ValueObjectException
from src.infra.adapters.inbox_outbox.exception.inbox import (
    InboxMessageRejectedException,
)
from src.infra.adapters.message_broker.integration_events.base import (
    BaseIntegrationEvent,
)
from src.infra.adapters.message_broker.integration_events.reaction_observation import (
    EmojiReactionClearObservedIntegrationEvent,
    ReactionAdditionObservedIntegrationEvent,
    ReactionClearObservedIntegrationEvent,
    ReactionRemovalObservedIntegrationEvent,
    ReactionSnapshotObservedIntegrationEvent,
)
from src.infra.adapters.observations.reaction_convertor import (
    ReactionObservationConvertor,
)
from src.infra.adapters.observations.reaction_validator import (
    ReactionObservationValidator,
)


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ReactionCommandFactory:
    _validator: ReactionObservationValidator
    _convertor: ReactionObservationConvertor

    def to_command(self, event: BaseIntegrationEvent) -> ReactionCommand:
        self._validator.validate(event)

        try:
            match event:
                case ReactionAdditionObservedIntegrationEvent():
                    return self._convertor.from_add(event)

                case ReactionRemovalObservedIntegrationEvent():
                    return self._convertor.from_remove(event)

                case ReactionClearObservedIntegrationEvent():
                    return self._convertor.from_remove_all(event)

                case EmojiReactionClearObservedIntegrationEvent():
                    return self._convertor.from_remove_emoji(event)

                case ReactionSnapshotObservedIntegrationEvent():
                    return self._convertor.from_snapshot(event)

                case _:
                    raise InboxMessageRejectedException(event_id=event.event_id)

        except (ValueObjectException, ValueError) as err:
            raise InboxMessageRejectedException(event_id=event.event_id) from err
