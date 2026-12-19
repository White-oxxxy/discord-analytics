import re
from uuid import UUID

from src.application.command.media.store_message_media.command import (
    StoreMessageMediaCommand,
)
from src.application.command.media.store_message_media.exception import (
    InvalidMediaException,
)
from src.application.command.validator import valid_id
from src.application.ports.media_storage.metadata import MediaUpload
from src.application.ports.media_storage.reference import MediaReference
from src.domain.validators.values import non_blank
from src.domain.values.message.media import MessageMediaSource


def validate_media(command: StoreMessageMediaCommand) -> None:
    upload = command.upload

    if (
        not isinstance(command.observation_id, UUID)
        or not isinstance(upload, MediaUpload)
        or not isinstance(upload.capture_id, UUID)
    ):
        raise InvalidMediaException()

    reference = upload.reference

    if (
        not isinstance(reference, MediaReference)
        or not valid_id(reference.guild_id)
        or not valid_id(reference.message_id)
        or not valid_id(reference.media_id)
        or reference.source not in tuple(MessageMediaSource)
    ):
        raise InvalidMediaException()

    if (
        not non_blank(upload.content_type)
        or type(upload.size_bytes) is not int
        or not 0 < upload.size_bytes < 2**63
        or not isinstance(upload.checksum, str)
        or not re.fullmatch("[0-9a-f]{64}", upload.checksum)
    ):
        raise InvalidMediaException()
