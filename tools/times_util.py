"""
Time utils for the ChatMagen application.

This module provides time utilities to handle time delta calculations and time
formatting.
"""

from datetime import datetime, timedelta, timezone


def has_time_passed_since(dt: datetime, **kwargs) -> bool:
    """
    Return True if the given datetime is older than the time delta specified via kwargs.

    Args:
        dt: The datetime to compare against
        **kwargs: Keyword arguments for timedelta

    Returns:
        bool: True if the given datetime is older than the time delta specified via kwargs
    """
    if not dt or dt is None:
        return True

    valid_keys = {"seconds", "minutes", "hours", "days", "weeks"}
    if any(k not in valid_keys for k in kwargs):
        raise ValueError(f"Invalid timedelta argument: {set(kwargs) - valid_keys}")

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        dt = dt.astimezone(timezone.utc)

    delta = timedelta(**kwargs)
    now = datetime.now(timezone.utc)
    return now - dt >= delta
