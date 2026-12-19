import logging
from dataclasses import replace
from typing import Any
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest
from structlog.contextvars import bound_contextvars, get_contextvars

from src.application.command.media.store_message_media.command import (
    StoreMessageMediaCommand,
)
from src.application.command.media.store_message_media.exception import (
    InvalidMediaException,
)
from src.application.command.media.store_message_media.handler import (
    StoreMessageMediaCommandHandler,
)
from src.application.ports.event_bus import EventBus
from src.application.ports.media_storage.metadata import (
    MediaFileDataMapper,
    MediaReservation,
    MediaUpload,
)
from src.application.ports.media_storage.reference import MediaReference, media_file_id


@pytest.fixture
def command() -> StoreMessageMediaCommand:
    return StoreMessageMediaCommand(
        observation_id=uuid4(),
        upload=MediaUpload(
            capture_id=uuid4(),
            reference=MediaReference(
                guild_id="1",
                message_id="2",
                source="attachment",
                media_id="3",
            ),
            content_type="image/gif",
            size_bytes=5,
            checksum="0" * 64,
        ),
    )


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("observation_id", "invalid"),
        ("upload", None),
        ("capture_id", "invalid"),
        ("reference", None),
        ("guild_id", ""),
        ("message_id", " "),
        ("media_id", ""),
        ("source", "unknown"),
        ("content_type", " "),
        ("size_bytes", True),
        ("size_bytes", 0),
        ("size_bytes", 2**63),
        ("checksum", None),
        ("checksum", "0" * 63),
        ("checksum", "A" * 64),
    ],
)
async def test_invalid_media_rejected_before_reservation(
    command: StoreMessageMediaCommand,
    field: str,
    value: Any,
    caplog: pytest.LogCaptureFixture,
) -> None:
    files = AsyncMock(spec=MediaFileDataMapper)
    bus = AsyncMock(spec=EventBus)
    handler = StoreMessageMediaCommandHandler(_media_files=files, _event_bus=bus)

    if field in ("observation_id", "upload"):
        invalid = replace(command, **{field: value})
    elif field in ("guild_id", "message_id", "media_id", "source"):
        reference = replace(command.upload.reference, **{field: value})
        invalid = replace(command, upload=replace(command.upload, reference=reference))
    else:
        invalid = replace(command, upload=replace(command.upload, **{field: value}))

    with caplog.at_level(logging.INFO), pytest.raises(InvalidMediaException):
        await handler.handle(invalid)

    files.reserve.assert_not_awaited()
    bus.publish.assert_not_awaited()

    (record,) = caplog.records
    assert record.__dict__["outcome"] == "failed"
    assert record.__dict__["error_type"] == "InvalidMediaException"


async def test_validated_identifiers_are_scoped_to_handler(
    command: StoreMessageMediaCommand,
    caplog: pytest.LogCaptureFixture,
) -> None:
    files = AsyncMock(spec=MediaFileDataMapper)
    files.reserve.return_value = MediaReservation.UNCHANGED
    bus = AsyncMock(spec=EventBus)
    handler = StoreMessageMediaCommandHandler(_media_files=files, _event_bus=bus)

    with bound_contextvars(file_id="outer"), caplog.at_level(logging.INFO):
        await handler.handle(command)

        assert get_contextvars()["file_id"] == "outer"

    files.reserve.assert_awaited_once_with(command.upload)
    bus.publish.assert_not_awaited()

    (record,) = caplog.records
    assert record.__dict__["outcome"] == "unchanged"
    assert record.__dict__["file_id"] == media_file_id(command.upload.reference)
    assert record.__dict__["observation_id"] == command.observation_id
