from src.application.command.message.exception import CommandHandlerMessageException
from src.application.command.message.import_message.command import ImportMessageCommand
from src.application.command.message.observe_message_created.command import (
    ObserveMessageCreatedCommand,
)
from src.application.command.message.observe_message_deleted.command import (
    ObserveMessageDeletedCommand,
)
from src.application.command.message.observe_message_edited.command import (
    ObserveMessageEditedCommand,
)
from src.application.command.message.observe_messages_bulk_deleted.command import (
    ObserveMessagesBulkDeletedCommand,
)
from src.application.command.message.origin import MessageOriginCommand
from src.application.command.validator import valid_id, validate_observation
from src.application.validators import aware
from src.domain.values.message.base import MessageContentValue

type MessageCommand = (
    ObserveMessageCreatedCommand
    | ImportMessageCommand
    | ObserveMessageEditedCommand
    | ObserveMessageDeletedCommand
    | ObserveMessagesBulkDeletedCommand
)


def validate_message(
    command: MessageCommand,
    error: type[CommandHandlerMessageException],
) -> None:
    if isinstance(command, ObserveMessagesBulkDeletedCommand):
        validate_observation(command, error, command.channel_id)

        if (
            command.source != "gateway"
            or not isinstance(command.message_ids, tuple)
            or not command.message_ids
            or not all(valid_id(item) for item in command.message_ids)
        ):
            raise error()

        return

    validate_observation(command, error, command.channel_id, command.message_id)

    source = "history" if isinstance(command, ImportMessageCommand) else "gateway"

    if command.source != source or (
        command.author_id is not None and not valid_id(command.author_id)
    ):
        raise error()

    if isinstance(command, ObserveMessageDeletedCommand):
        return

    if command.content is not None and not isinstance(
        command.content, MessageContentValue
    ):
        raise error()

    if isinstance(command, MessageOriginCommand):
        if not aware(command.sent_at) or (
            command.edited_at is not None
            and (not aware(command.edited_at) or command.edited_at < command.sent_at)
        ):
            raise error()

        if command.webhook_id is not None and not valid_id(command.webhook_id):
            raise error()
