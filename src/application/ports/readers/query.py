from dataclasses import dataclass
from datetime import datetime


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class AnalyticsScope:
    guild_discord_id: str
    channel_discord_ids: tuple[str, ...] | None = None


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class PeriodQuery(AnalyticsScope):
    start: datetime
    end: datetime


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class PageCursor:
    timestamp_ns: int
    document_id: str


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class PageQuery(PeriodQuery):
    limit: int = 50
    after: PageCursor | None = None
