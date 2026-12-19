from dataclasses import replace
from unittest.mock import patch

import pytest

from src.domain.aggregates.reaction.base import MessageReactionAggregate
from src.domain.aggregates.reaction.exception import (
    ReactionsBelongsToDifferentMessageException,
)
from src.domain.aggregates.stage.base import StageInstanceAggregate
from src.domain.aggregates.stage.exception import (
    StageBelongsToDifferentDiscordInstanceException,
)
from src.domain.event.reaction import (
    MessageReactionClosedDomainEvent,
    ReactionAddedDomainEvent,
)
from src.domain.event.stage import (
    StageInstanceEndedDomainEvent,
    StageInstanceStartedDomainEvent,
)
from src.domain.policies.stage import StageObservationPolicy
from src.domain.values.channel import ChannelDiscordIdValue
from tests.factories.events import make_event


def test_reactions_validate_closed_stream_and_replay() -> None:
    first = make_event(ReactionAddedDomainEvent)
    reactions = MessageReactionAggregate(id=first.aggregate_id)

    with patch.object(
        MessageReactionAggregate,
        "_validate_event",
        autospec=True,
        side_effect=MessageReactionAggregate._validate_event,
    ) as validate:
        reactions.observe(first)
        validate.assert_called_once()

    closed = replace(
        make_event(MessageReactionClosedDomainEvent), aggregate_id=reactions.id
    )
    foreign = replace(closed, channel_discord_id=ChannelDiscordIdValue("999"))
    original_version = foreign.aggregate_version

    with pytest.raises(ReactionsBelongsToDifferentMessageException):
        reactions.observe(foreign)

    assert foreign.aggregate_version == original_version
    assert not reactions.closed

    reactions.observe(closed)

    with pytest.raises(ReactionsBelongsToDifferentMessageException):
        reactions.observe(foreign)

    history = reactions.pull_events()
    assert history == [first, closed]
    restored = MessageReactionAggregate.rehydrate(history)
    assert restored.closed and not restored.pull_events()

    with pytest.raises(ReactionsBelongsToDifferentMessageException):
        MessageReactionAggregate.rehydrate(
            [
                *history,
                replace(foreign, aggregate_version=closed.aggregate_version.bump()),
            ]
        )


def test_stage_validates_ignored_end_and_replay(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    first = make_event(StageInstanceStartedDomainEvent)
    stage = StageInstanceAggregate(id=first.aggregate_id)

    with patch.object(
        StageInstanceAggregate,
        "_validate_event",
        autospec=True,
        side_effect=StageInstanceAggregate._validate_event,
    ) as validate:
        stage.observe(first)
        validate.assert_called_once()

    ended = replace(make_event(StageInstanceEndedDomainEvent), aggregate_id=stage.id)
    stage.observe(ended)
    foreign = replace(
        ended,
        channel_discord_id=ChannelDiscordIdValue("999"),
        aggregate_version=ended.aggregate_version.bump(),
    )

    with pytest.raises(StageBelongsToDifferentDiscordInstanceException):
        stage.observe(foreign)

    history = stage.pull_events()
    assert history == [first, ended]
    monkeypatch.delattr(StageObservationPolicy, "accepts")
    restored = StageInstanceAggregate.rehydrate(history)
    assert restored.ended_at == ended.effective_at
    assert not restored.pull_events()

    with pytest.raises(StageBelongsToDifferentDiscordInstanceException):
        StageInstanceAggregate.rehydrate([*history, foreign])
