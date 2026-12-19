from datetime import UTC, datetime, timedelta
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from src.application.command.message.import_message.command import ImportMessageCommand
from src.application.command.message.import_message.exception import (
    ImportMessageCommandHandlerException,
)
from src.application.command.message.import_message.handler import (
    ImportMessageCommandHandler,
)
from src.application.command.message.observe_messages_bulk_deleted.command import (
    ObserveMessagesBulkDeletedCommand,
)
from src.application.command.message.observe_messages_bulk_deleted.exception import (
    ObserveMessagesBulkDeletedCommandHandlerException,
)
from src.application.command.message.observe_messages_bulk_deleted.handler import (
    ObserveMessagesBulkDeletedCommandHandler,
)
from src.application.command.reaction.observe_reaction_added.command import (
    ObserveReactionAddedCommand,
)
from src.application.command.reaction.observe_reaction_added.exception import (
    ObserveReactionAddedCommandHandlerException,
)
from src.application.command.reaction.observe_reaction_added.handler import (
    ObserveReactionAddedCommandHandler,
)
from src.application.command.reaction.record_reaction_snapshot.command import (
    RecordReactionSnapshotCommand,
)
from src.application.command.stage.change_stage_topic.command import (
    ChangeStageTopicCommand,
)
from src.application.command.stage.change_stage_topic.exception import (
    ChangeStageTopicCommandHandlerException,
)
from src.application.command.stage.change_stage_topic.handler import (
    ChangeStageTopicCommandHandler,
)
from src.application.command.voice.observe_voice_state.command import (
    ObserveVoiceStateCommand,
)
from src.application.command.voice.observe_voice_state.exception import (
    ObserveVoiceStateCommandHandlerException,
)
from src.application.command.voice.observe_voice_state.handler import (
    ObserveVoiceStateCommandHandler,
)
from src.application.command.voice.reconcile_voice_state.command import (
    ReconcileVoiceStateCommand,
)
from src.application.command.voice.reconcile_voice_state.exception import (
    ReconcileVoiceStateCommandHandlerException,
)
from src.application.command.voice.reconcile_voice_state.handler import (
    ReconcileVoiceStateCommandHandler,
)
from src.domain.event.reaction import ReactionAddedDomainEvent
from tests.factories.events import make_event


async def test_import_rejects_edit_before_send() -> None:
    now = datetime.now(UTC)
    command = ImportMessageCommand(
        observation_id=uuid4(),
        guild_id="1",
        channel_id="2",
        message_id="3",
        observed_at=now,
        sent_at=now,
        edited_at=now - timedelta(seconds=1),
    )
    handler = ImportMessageCommandHandler(
        _event_store=AsyncMock(),
        _event_bus=AsyncMock(),
    )

    with pytest.raises(ImportMessageCommandHandlerException):
        await handler.handle(command)


@pytest.mark.parametrize("ids", [(), ("1", " ")])
async def test_bulk_deletion_requires_message_ids(ids: tuple[str, ...]) -> None:
    command = ObserveMessagesBulkDeletedCommand(
        observation_id=uuid4(),
        guild_id="1",
        channel_id="2",
        message_ids=ids,
        observed_at=datetime.now(UTC),
    )
    handler = ObserveMessagesBulkDeletedCommandHandler(
        _event_store=AsyncMock(),
        _event_bus=AsyncMock(),
    )

    with pytest.raises(ObserveMessagesBulkDeletedCommandHandlerException):
        await handler.handle(command)


async def test_reaction_rejects_blank_author() -> None:
    command = ObserveReactionAddedCommand(
        observation_id=uuid4(),
        guild_id="1",
        channel_id="2",
        message_id="3",
        observed_at=datetime.now(UTC),
        reaction=make_event(ReactionAddedDomainEvent).reaction,
        message_author_id=" ",
    )
    handler = ObserveReactionAddedCommandHandler(
        _event_store=AsyncMock(),
        _event_bus=AsyncMock(),
    )

    with pytest.raises(ObserveReactionAddedCommandHandlerException):
        await handler.handle(command)


def test_empty_snapshot_is_explicit() -> None:
    command = RecordReactionSnapshotCommand(
        observation_id=uuid4(),
        guild_id="1",
        channel_id="2",
        message_id="3",
        observed_at=datetime.now(UTC),
        reactions=frozenset(),
    )
    assert command.reactions == frozenset()


@pytest.mark.parametrize(
    ("stage_id", "topic"), [("0", "Topic"), ("invalid", "Topic"), ("5", " ")]
)
async def test_stage_requires_valid_id_and_topic(stage_id: str, topic: str) -> None:
    command = ChangeStageTopicCommand(
        observation_id=uuid4(),
        guild_id="1",
        channel_id="2",
        observed_at=datetime.now(UTC),
        stage_instance_id=stage_id,
        topic=topic,
    )
    handler = ChangeStageTopicCommandHandler(
        _event_store=AsyncMock(),
        _event_bus=AsyncMock(),
    )

    with pytest.raises(ChangeStageTopicCommandHandlerException):
        await handler.handle(command)


async def test_connected_voice_requires_flags() -> None:
    command = ObserveVoiceStateCommand(
        observation_id=uuid4(),
        guild_id="1",
        user_id="2",
        channel_id="3",
        observed_at=datetime.now(UTC),
    )
    handler = ObserveVoiceStateCommandHandler(
        _event_store=AsyncMock(),
        _event_bus=AsyncMock(),
    )

    with pytest.raises(ObserveVoiceStateCommandHandlerException):
        await handler.handle(command)

    reconciled = ReconcileVoiceStateCommand(
        observation_id=uuid4(),
        guild_id="1",
        user_id="2",
        channel_id="3",
        observed_at=datetime.now(UTC),
    )
    reconcile = ReconcileVoiceStateCommandHandler(
        _event_store=AsyncMock(),
        _event_bus=AsyncMock(),
    )

    with pytest.raises(ReconcileVoiceStateCommandHandlerException):
        await reconcile.handle(reconciled)
