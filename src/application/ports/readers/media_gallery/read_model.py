from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from src.application.ports.readers.query import PageCursor


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class GalleryItem:
    file_id: UUID
    media_id: str
    source: str
    kind: str


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class MessageGallery:
    guild_id: str
    channel_id: str
    message_id: str
    author_id: str | None
    sent_at: datetime | None
    deleted: bool
    media: tuple[GalleryItem, ...] | None


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class GalleryEntry:
    guild_id: str
    channel_id: str
    message_id: str
    author_id: str | None
    sent_at: datetime
    media: GalleryItem


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class GalleryCursor:
    previous_message: PageCursor | None
    message_id: str
    offset: int


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class GalleryPage:
    items: tuple[GalleryEntry, ...]
    total: int
    next_cursor: GalleryCursor | None
