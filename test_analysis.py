"""Pytest tests for the functions used in the penguin analysis."""
import pytest
import pandas as pd
from analysis_functions import calculate_mean, calculate_difference, calculate_species_average, compare_sex_average, find_heaviest_species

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

def test_calculate_species_average():
    """Test average body mass for each species."""
    data = pd.DataFrame({
        "species": ["Adelie", "Adelie", "Gentoo"],
        "body_mass_g": [3500, 3700, 5000]
    })

    result = calculate_species_average(data)

    assert result["Adelie"] == 3600
    assert result["Gentoo"] == 5000

def test_compare_sex_average():
    """Test average body mass for males and females."""
    data = pd.DataFrame({
        "sex": ["Male", "Female", "Male", "Female"],
        "body_mass_g": [4500, 3500, 4700, 3700]
    })
    result = compare_sex_average(data)

    assert result["Male"] == 4600
    assert result["Female"] == 3600

def test_find_heaviest_species():
    """Test identification of the species with highest average body mass."""
    data = pd.DataFrame({
        "species": ["Adelie", "Gentoo", "Gentoo"],
        "body_mass_g": [3500, 5000, 5200]
    })

    assert find_heaviest_species(data) == "Gentoo"
