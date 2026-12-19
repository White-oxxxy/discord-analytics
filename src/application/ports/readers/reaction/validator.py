from src.application.ports.readers.exception import InvalidAnalyticsQueryException
from src.application.ports.readers.reaction.query import ActiveReactionsQuery
from src.application.ports.readers.validator import validate_scope
from src.domain.validators.values import non_blank


def validate_active_reactions(query: ActiveReactionsQuery) -> None:
    validate_scope(query)

    if not non_blank(query.message_id):
        raise InvalidAnalyticsQueryException()
