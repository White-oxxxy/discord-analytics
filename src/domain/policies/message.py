from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

from src.domain.event.message import (
    MessageDeletedDomainEvent,
    MessageDomainEvent,
    MessageOriginRecordedDomainEvent,
)
from src.domain.values.message.base import MessageContentValue

if TYPE_CHECKING:
    from src.domain.aggregates.message.base import MessageAggregate


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class MessageContentUpdate:
    text: bool
    media: bool


class MessageContentUpdatePolicy:
    @staticmethod
    def select(
        message: MessageAggregate,
        content: MessageContentValue | None,
        content_at: datetime,
    ) -> MessageContentUpdate | None:
        if message.deleted_at is not None or content is None:
            return None

        text = content.text is not None and (
            message.text_updated_at is None or content_at > message.text_updated_at
        )
        media = content.media is not None and (
            message.media_updated_at is None or content_at > message.media_updated_at
        )

        if not (text or media):
            return None

        return MessageContentUpdate(text=text, media=media)


class MessageObservationPolicy:
    @staticmethod
    def accepts(message: MessageAggregate, event: MessageDomainEvent) -> bool:
        if isinstance(event, MessageDeletedDomainEvent):
            return message.deleted_at is None

        if (
            not isinstance(event, MessageOriginRecordedDomainEvent)
            or message.sent_at is None
        ):
            return True

        return (
            (message.author_discord_id is None and event.author_discord_id is not None)
            or (
                message.webhook_discord_id is None
                and event.webhook_discord_id is not None
            )
            or (message.message_type is None and event.message_type is not None)
            or (message.author_is_bot is None and event.author_is_bot is not None)
            or MessageContentUpdatePolicy.select(
                message, event.content, event.edited_at or event.sent_at
            )
            is not None
        )
