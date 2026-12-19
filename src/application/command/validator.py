from uuid import UUID

from src.application.command.exception import CommandHandlerException
from src.application.command.observation import ObservationCommand
from src.application.validators import aware
from src.domain.validators.values import non_blank


def valid_id(value: object) -> bool:
    return non_blank(value)


def validate_observation(
    command: ObservationCommand,
    error: type[CommandHandlerException],
    *identifiers: str,
) -> None:
    if (
        not isinstance(command.observation_id, UUID)
        or not valid_id(command.guild_id)
        or not all(valid_id(value) for value in identifiers)
        or not aware(command.observed_at)
        or (command.occurred_at is not None and not aware(command.occurred_at))
    ):
        raise error()
