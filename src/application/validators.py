from datetime import datetime


def aware(value: object) -> bool:
    return isinstance(value, datetime) and value.utcoffset() is not None
