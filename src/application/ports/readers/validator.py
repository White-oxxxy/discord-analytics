from datetime import datetime

from src.application.ports.readers.exception import InvalidAnalyticsQueryException
from src.application.ports.readers.query import (
    AnalyticsScope,
    PageCursor,
    PageQuery,
    PeriodQuery,
)
from src.application.validators import aware
from src.domain.validators.values import non_blank


def valid_limit(limit: int) -> bool:
    return type(limit) is int and 1 <= limit <= 100


def valid_period(start: datetime, end: datetime) -> bool:
    return aware(start) and aware(end) and start < end


def validate_scope(query: AnalyticsScope) -> None:
    if not non_blank(query.guild_discord_id):
        raise InvalidAnalyticsQueryException()

    channels = query.channel_discord_ids

    if channels is not None and (
        not isinstance(channels, tuple)
        or not channels
        or not all(non_blank(channel) for channel in channels)
    ):
        raise InvalidAnalyticsQueryException()


def validate_period(query: PeriodQuery) -> None:
    validate_scope(query)

    if not valid_period(query.start, query.end):
        raise InvalidAnalyticsQueryException()


def validate_cursor(cursor: PageCursor | None) -> None:
    if cursor is not None and (
        not isinstance(cursor, PageCursor)
        or type(cursor.timestamp_ns) is not int
        or not non_blank(cursor.document_id)
    ):
        raise InvalidAnalyticsQueryException()


def validate_page(query: PageQuery) -> None:
    validate_period(query)

    if not valid_limit(query.limit):
        raise InvalidAnalyticsQueryException()

    validate_cursor(query.after)
