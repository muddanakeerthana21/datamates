"""Helper functions for cleaning and analyzing data."""

from typing import Any


def clean_data(data: list[Any]) -> list[Any]:
    """Remove None values and empty strings from a list.

    Args:
        data: The input list of items.

    Returns:
        A new list with None values and empty strings removed.
    """
    cleaned = []
    for item in data:
        if item is not None and item != "":
            cleaned.append(item)
    return cleaned


def remove_duplicates(data: list[Any]) -> list[Any]:
    """Remove duplicate elements while preserving the original order.

    Args:
        data: The input list containing hashable elements.

    Returns:
        A new list with duplicates removed.
    """
    seen = set()
    unique_items = []
    for item in data:
        if item not in seen:
            seen.add(item)
            unique_items.append(item)
    return unique_items
