import json
from dataclasses import dataclass
from uuid import NAMESPACE_URL, UUID, uuid5


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class MediaReference:
    guild_id: str
    message_id: str
    source: str
    media_id: str


def media_file_id(reference: MediaReference) -> UUID:
    identity = json.dumps(
        (
            reference.guild_id,
            reference.message_id,
            reference.source,
            reference.media_id,
        ),
        separators=(",", ":"),
    )

    return uuid5(NAMESPACE_URL, f"analytics:media:{identity}")


def media_object_key(reference: MediaReference) -> str:
    return f"media/{media_file_id(reference)}"
