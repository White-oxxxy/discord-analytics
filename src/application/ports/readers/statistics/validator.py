from src.application.ports.readers.exception import InvalidAnalyticsQueryException
from src.application.ports.readers.statistics.query import (
    EmojiTopQuery,
    MemberStatisticsQuery,
    ParticipantRankingQuery,
    RankingMetric,
    StatisticsQuery,
)
from src.application.ports.readers.validator import valid_limit, validate_period
from src.application.validators import aware
from src.domain.validators.values import non_blank


def validate_report(query: StatisticsQuery | EmojiTopQuery) -> None:
    validate_period(query)

    if isinstance(query, StatisticsQuery) and (
        not aware(query.data_as_of) or query.data_as_of <= query.start
    ):
        raise InvalidAnalyticsQueryException()

    if isinstance(query, (ParticipantRankingQuery, EmojiTopQuery)) and not valid_limit(
        query.limit
    ):
        raise InvalidAnalyticsQueryException()

    if isinstance(query, ParticipantRankingQuery) and not isinstance(
        query.metric, RankingMetric
    ):
        raise InvalidAnalyticsQueryException()

    if isinstance(query, MemberStatisticsQuery) and (
        not valid_limit(query.emoji_limit) or not non_blank(query.user_id)
    ):
        raise InvalidAnalyticsQueryException()
