from dataclasses import dataclass, field


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class ElasticsearchSettings:
    url: str = field(default="http://127.0.0.1:9200", repr=False)
    message_index: str = "analytics-messages-v1"
    analytics_prefix: str = "analytics"
    api_key: str | None = field(default=None, repr=False)


@dataclass(
    frozen=True,
    slots=True,
)
class ElasticsearchIndex:
    name: str
