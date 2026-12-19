from src.application.command.stage.change_stage_topic.command import (
    ChangeStageTopicCommand,
)
from src.application.command.stage.discover_stage_instance.command import (
    DiscoverStageInstanceCommand,
)
from src.application.command.stage.end_stage_instance.command import (
    EndStageInstanceCommand,
)
from src.application.command.stage.exception import CommandHandlerStageException
from src.application.command.stage.observe_stage_started.command import (
    ObserveStageStartedCommand,
)
from src.application.command.validator import validate_observation
from src.domain.validators.values import non_blank
from src.domain.values.stage.base import StageInstanceDiscordIdValue
from src.domain.values.stage.exception import StageInstanceValueException

type StageCommand = (
    ObserveStageStartedCommand
    | DiscoverStageInstanceCommand
    | ChangeStageTopicCommand
    | EndStageInstanceCommand
)


def validate_stage(
    command: StageCommand,
    error: type[CommandHandlerStageException],
) -> None:
    validate_observation(command, error, command.channel_id, command.stage_instance_id)

    try:
        StageInstanceDiscordIdValue(command.stage_instance_id)

    except StageInstanceValueException as err:
        raise error() from err

    source = (
        "reconciliation"
        if isinstance(command, DiscoverStageInstanceCommand)
        else "gateway"
    )

    if command.source != source:
        raise error()

    if not isinstance(command, EndStageInstanceCommand) and not non_blank(
        command.topic
    ):
        raise error()
