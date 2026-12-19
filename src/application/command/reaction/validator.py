from src.application.command.reaction.clear_emoji_reactions.command import (
    ClearEmojiReactionsCommand,
)
from src.application.command.reaction.clear_message_reactions.command import (
    ClearMessageReactionsCommand,
)
from src.application.command.reaction.exception import CommandHandlerReactionException
from src.application.command.reaction.observe_reaction_added.command import (
    ObserveReactionAddedCommand,
)
from src.application.command.reaction.observe_reaction_removed.command import (
    ObserveReactionRemovedCommand,
)
from src.application.command.reaction.record_reaction_snapshot.command import (
    RecordReactionSnapshotCommand,
)
from src.application.command.validator import valid_id, validate_observation
from src.domain.values.reaction.base import EmojiKeyValue, ReactionKeyValue

type ReactionCommand = (
    ObserveReactionAddedCommand
    | ObserveReactionRemovedCommand
    | ClearMessageReactionsCommand
    | ClearEmojiReactionsCommand
    | RecordReactionSnapshotCommand
)


def validate_reaction(
    command: ReactionCommand,
    error: type[CommandHandlerReactionException],
) -> None:
    validate_observation(command, error, command.channel_id, command.message_id)

    if isinstance(command, RecordReactionSnapshotCommand):
        if (
            command.source != "reconciliation"
            or not isinstance(command.reactions, frozenset)
            or not all(isinstance(item, ReactionKeyValue) for item in command.reactions)
        ):
            raise error()

        return

    if command.source != "gateway":
        raise error()

    if isinstance(command, ClearEmojiReactionsCommand) and not isinstance(
        command.emoji_key, EmojiKeyValue
    ):
        raise error()

    if isinstance(
        command, (ObserveReactionAddedCommand, ObserveReactionRemovedCommand)
    ) and not isinstance(command.reaction, ReactionKeyValue):
        raise error()

    if (
        isinstance(command, ObserveReactionAddedCommand)
        and command.message_author_id is not None
        and not valid_id(command.message_author_id)
    ):
        raise error()
