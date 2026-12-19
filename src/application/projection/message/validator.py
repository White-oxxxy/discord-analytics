from src.application.ports.readers.message_feed.exception import (
    InvalidMessageProjectionException,
)
from src.application.ports.readers.message_feed.read_model import MessageReadModel
from src.application.validators import aware
from src.domain.aggregates.message.base import MessageAggregate
from src.domain.event.base import DomainEvent
from src.domain.event.message import MessageDomainEvent
from src.domain.validators.values import non_blank


class MessageProjectionValidator:
    @staticmethod
    def validate(aggregate: MessageAggregate, event: DomainEvent) -> MessageDomainEvent:
        if (
            not isinstance(event, MessageDomainEvent)
            or aggregate.id != event.aggregate_id
            or aggregate.guild_discord_id != event.guild_discord_id
            or aggregate.message_discord_id != event.message_discord_id
            or aggregate.channel_discord_id != event.channel_discord_id
        ):
            raise InvalidMessageProjectionException()

        return event

    @staticmethod
    def validate_model(message: MessageReadModel) -> None:
        if (
            type(message.aggregate_version) is not int
            or message.aggregate_version < 0
            or not non_blank(message.guild_discord_id)
            or not non_blank(message.channel_discord_id)
            or not non_blank(message.message_discord_id)
            or any(
                timestamp is not None and not aware(timestamp)
                for timestamp in (message.sent_at, message.edited_at)
            )
        ):
            raise InvalidMessageProjectionException()
