from typing import TYPE_CHECKING

from src.domain.event_store.exception import InvalidStreamKeyException
from src.domain.validators.values import non_blank

if TYPE_CHECKING:
    from src.domain.event_store.base import StreamKey


def validate_stream_key(key: StreamKey) -> None:
    from src.domain.event_store.base import AggregateType

    if (
        not isinstance(key.aggregate_type, AggregateType)
        or not non_blank(key.guild_id)
        or not non_blank(key.entity_id)
    ):
        raise InvalidStreamKeyException()
