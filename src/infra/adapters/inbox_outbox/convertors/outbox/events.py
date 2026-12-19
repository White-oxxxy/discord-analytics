from adaptix import P
from adaptix.conversion import allow_unlinked_optional, impl_converter, link

from src.application.event.media import MediaStored
from src.application.ports.event_bus import PublishedEvent
from src.application.ports.media_storage.metadata import MediaUpload
from src.domain.event.base import DomainEvent
from src.infra.adapters.message_broker.integration_events.media import (
    MediaStoredIntegrationEvent,
)


class MediaStoredConvertor:
    @staticmethod
    @impl_converter(
        recipe=[
            link(P.capture_id, P.aggregate_id, coercer=str),
            link(P.reference, P.guild_id, coercer=lambda ref: ref.guild_id),
            link(P.reference, P.message_id, coercer=lambda ref: ref.message_id),
            link(P.reference, P.media_id, coercer=lambda ref: ref.media_id),
            link(P.reference, P.source, coercer=lambda ref: ref.source),
            allow_unlinked_optional(P.ANY),
        ]
    )
    def from_upload(upload: MediaUpload) -> MediaStoredIntegrationEvent: ...


def to_outbox_event(event: PublishedEvent) -> DomainEvent | MediaStoredIntegrationEvent:
    if isinstance(event, MediaStored):
        return MediaStoredConvertor.from_upload(event.upload)

    return event
