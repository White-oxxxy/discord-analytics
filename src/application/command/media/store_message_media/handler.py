import logging
from dataclasses import dataclass
from typing import override

from src.application.command.base import BaseCommandHandler
from src.application.command.media.store_message_media.command import (
    StoreMessageMediaCommand,
)
from src.application.command.media.store_message_media.exception import (
    MediaFileConflictException,
)
from src.application.command.media.validator import validate_media
from src.application.event.media import MediaStored
from src.application.handler_log import HandlerLogContext
from src.application.ports.event_bus import EventBus
from src.application.ports.media_storage.metadata import (
    MediaFileDataMapper,
    MediaReservation,
)
from src.application.ports.media_storage.reference import media_file_id

logger = logging.getLogger(__name__)


@dataclass(
    slots=True,
    kw_only=True,
)
class StoreMessageMediaCommandHandler(BaseCommandHandler[StoreMessageMediaCommand]):
    _media_files: MediaFileDataMapper
    _event_bus: EventBus

    @override
    async def handle(self, command: StoreMessageMediaCommand) -> None:
        log_context = HandlerLogContext(
            logger=logger,
            handler_name=type(self).__name__,
            operation="command.handle",
        )

        with log_context:
            validate_media(command)

            reference = command.upload.reference
            log_context.bind_identifiers(
                observation_id=command.observation_id,
                guild_discord_id=reference.guild_id,
                message_discord_id=reference.message_id,
                file_id=media_file_id(reference),
            )

            state = await self._media_files.reserve(command.upload)

            if state == MediaReservation.CONFLICT:
                raise MediaFileConflictException()

            if state == MediaReservation.READY:
                await self._event_bus.publish(MediaStored(upload=command.upload))

            elif state == MediaReservation.UNCHANGED:
                log_context.unchanged = True
