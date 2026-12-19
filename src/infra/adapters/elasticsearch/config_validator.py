import re

from src.infra.adapters.elasticsearch.exception import (
    ElasticsearchConfigurationException,
)
from src.infra.adapters.elasticsearch.settings import ElasticsearchSettings


class ElasticsearchConfigValidator:
    @staticmethod
    def validate(settings: ElasticsearchSettings) -> None:
        if not settings.url.strip():
            raise ElasticsearchConfigurationException()

        validate_index_name(settings.message_index)
        validate_index_name(settings.analytics_prefix)


def validate_index_name(name: str) -> None:
    if not isinstance(name, str) or not re.fullmatch(
        r"[a-z0-9][a-z0-9._-]{0,254}", name
    ):
        raise ElasticsearchConfigurationException()
