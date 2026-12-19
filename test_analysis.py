"""Pytest tests for the functions used in the penguin analysis."""

import pytest
from analysis_functions import calculate_mean, calculate_difference


def test_calculate_mean_with_multiple_values():
    """The mean of 2, 4 and 6 should be 4."""
    assert calculate_mean([2, 4, 6]) == 4


def test_calculate_mean_with_single_value():
    """A one-item list should return that item."""
    assert calculate_mean([7]) == 7


def test_calculate_mean_with_empty_list():
    """An empty list should raise a clear error."""
    with pytest.raises(ValueError):
        calculate_mean([])


def test_calculate_difference():
    """The difference should be calculated as first minus second."""
    assert calculate_difference(10, 4) == 6
