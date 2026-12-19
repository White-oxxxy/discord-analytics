from src.application.ports.readers.message_feed.exception import (
    InvalidMessageFeedQueryException,
)
from src.application.ports.readers.message_feed.query import MessageFeedQuery
from src.application.ports.readers.message_feed.read_model import MessageCursor
from src.application.ports.readers.validator import valid_limit, valid_period
from src.domain.validators.values import non_blank


def validate_message_feed(query: MessageFeedQuery) -> None:
    if (
        not non_blank(query.guild_discord_id)
        or not non_blank(query.channel_discord_id)
        or not valid_period(query.start, query.end)
        or not valid_limit(query.limit)
    ):
        raise InvalidMessageFeedQueryException()

    cursor = query.after

    if cursor is not None and (
        not isinstance(cursor, MessageCursor)
        or type(cursor.sent_at_ns) is not int
        or not non_blank(cursor.message_discord_id)
    ):
        raise InvalidMessageFeedQueryException()
