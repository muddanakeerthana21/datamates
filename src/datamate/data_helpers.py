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


def calculate_average(numbers: list[int | float]) -> float:
    """Calculate the arithmetic average of a list of numbers.

    Args:
        numbers: A list of integer or float values.

    Returns:
        The average of the numbers as a float.
    """
    return sum(numbers) / len(numbers)


def find_min_max(numbers: list[int | float]) -> tuple[int | float, int | float]:
    """Find the minimum and maximum values in a list of numbers.

    Args:
        numbers: A list of integer or float values.

    Returns:
        A tuple containing (minimum, maximum).
    """
    return min(numbers), max(numbers)


def count_frequency(data: list[Any]) -> dict[Any, int]:
    """Count how many times each element occurs in a list.

    Args:
        data: The input list of hashable items.

    Returns:
        A dictionary mapping each element to its occurrence count.
    """
    counts: dict[Any, int] = {}
    for item in data:
        counts[item] = counts.get(item, 0) + 1
    return counts
