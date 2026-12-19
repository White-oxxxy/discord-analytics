import logging
from dataclasses import dataclass
from typing import override

from src.application.command.message.observe_message_deleted.command import (
    ObserveMessageDeletedCommand,
)
from src.application.command.message.observe_message_deleted.exception import (
    InvalidObservationException,
    ObservationIdentityConflictException,
)
from src.application.command.message.streams import MessageStreamHandler
from src.application.command.message.validator import validate_message

logger = logging.getLogger(__name__)


@dataclass(
    slots=True,
    kw_only=True,
)
class ObserveMessageDeletedCommandHandler(
    MessageStreamHandler[ObserveMessageDeletedCommand],
):
    @override
    async def handle(self, command: ObserveMessageDeletedCommand) -> None:
        log_context = self._log_context(
            logger,
            command,
            channel_discord_id=command.channel_id,
            message_discord_id=command.message_id,
        )

        with log_context:
            validate_message(command, InvalidObservationException)

            log_context.unchanged = not await self._delete_messages(
                command=command,
                channel_id=command.channel_id,
                message_ids=(command.message_id,),
                author_id=command.author_id,
                conflict=ObservationIdentityConflictException,
            )
