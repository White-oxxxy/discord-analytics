from dataclasses import dataclass
from datetime import datetime

from src.application.ports.readers.message_feed.read_model import MessageCursor


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class MessageFeedQuery:
    guild_discord_id: str
    channel_discord_id: str
    start: datetime
    end: datetime
    limit: int = 50
    after: MessageCursor | None = None
