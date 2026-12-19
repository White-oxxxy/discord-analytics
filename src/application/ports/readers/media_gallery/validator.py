from src.application.ports.readers.exception import InvalidAnalyticsQueryException
from src.application.ports.readers.media_gallery.query import MediaGalleryQuery
from src.application.ports.readers.media_gallery.read_model import GalleryCursor
from src.application.ports.readers.validator import (
    valid_limit,
    validate_cursor,
    validate_period,
)
from src.domain.validators.values import non_blank


def validate_gallery(query: MediaGalleryQuery) -> None:
    validate_period(query)

    if not valid_limit(query.limit):
        raise InvalidAnalyticsQueryException()

    cursor = query.after

    if cursor is None:
        return

    if (
        not isinstance(cursor, GalleryCursor)
        or not non_blank(cursor.message_id)
        or type(cursor.offset) is not int
        or cursor.offset < 0
    ):
        raise InvalidAnalyticsQueryException()

    validate_cursor(cursor.previous_message)
