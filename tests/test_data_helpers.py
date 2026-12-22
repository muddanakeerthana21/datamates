"""Unit tests for the DataMate data_helpers module."""

import pytest

from datamate.data_helpers import (
    calculate_average,
    clean_data,
    count_frequency,
    find_min_max,
    remove_duplicates,
)


def test_clean_data_removes_none_and_empty_strings():
    original = ["apple", None, "", "banana", 0, None, "cherry", ""]
    result = clean_data(original)

    assert result == ["apple", "banana", 0, "cherry"]
    assert original == ["apple", None, "", "banana", 0, None, "cherry", ""]


def test_clean_data_empty_list():
    assert clean_data([]) == []


def test_remove_duplicates_preserves_order():
    items = ["b", "a", "b", 1, 2, 1, "c", "a"]
    assert remove_duplicates(items) == ["b", "a", 1, 2, "c"]


def test_remove_duplicates_empty_list():
    assert remove_duplicates([]) == []


def test_calculate_average_valid_numbers():
    assert calculate_average([10, 20, 30]) == 20.0
    assert calculate_average([2.5, 3.5]) == 3.0


def test_calculate_average_empty_list_raises_value_error():
    with pytest.raises(ValueError, match="empty"):
        calculate_average([])


def test_find_min_max_valid_numbers():
    assert find_min_max([5, -2, 10, 0, 3]) == (-2, 10)
    assert find_min_max([42]) == (42, 42)


def test_find_min_max_empty_list_raises_value_error():
    with pytest.raises(ValueError, match="empty"):
        find_min_max([])


def test_count_frequency_valid_items():
    items = ["apple", "banana", "apple", "orange", "banana", "apple"]
    assert count_frequency(items) == {"apple": 3, "banana": 2, "orange": 1}
    assert count_frequency([]) == {}


def test_invalid_input_types_raise_type_error():
    with pytest.raises(TypeError):
        clean_data("not a list")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        calculate_average([1, "two", 3])  # type: ignore[list-item]

    with pytest.raises(TypeError):
        find_min_max([1, True, 3])
