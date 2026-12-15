"""
Unit tests for the North Pacific jet stream
and ENSO analysis functions.

Author: Kate Russell
Institution: Purdue University
Course: EAPS 507
Semester: Fall 2026
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr
import pytest

# Establish the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Allow Python to locate the source module
sys.path.insert(0, str(PROJECT_ROOT / "src"))

# Import the functions being tested
from jet_analysis import (
    assign_season,
    classify_enso,
    calculate_jet_latitude,
    calculate_jet_intensity
)


def test_assign_season():
    """Verify correct season assignment for all 12 months."""

    # Expected winter months
    assert assign_season(12) == "DJF"
    assert assign_season(1) == "DJF"
    assert assign_season(2) == "DJF"

    # Expected spring months
    assert assign_season(3) == "MAM"
    assert assign_season(4) == "MAM"
    assert assign_season(5) == "MAM"

    # Expected summer months
    assert assign_season(6) == "JJA"
    assert assign_season(7) == "JJA"
    assert assign_season(8) == "JJA"

    # Expected autumn months
    assert assign_season(9) == "SON"
    assert assign_season(10) == "SON"
    assert assign_season(11) == "SON"


def test_invalid_month():
    """Verify that invalid months raise an error."""

    with pytest.raises(ValueError):
        assign_season(0)

    with pytest.raises(ValueError):
        assign_season(13)
def test_classify_enso():
    """Verify classification of the three ENSO phases."""

    assert classify_enso(1.5) == "El Niño"
    assert classify_enso(-1.5) == "La Niña"
    assert classify_enso(0.0) == "Neutral"


def test_enso_thresholds():
    """Verify classification at threshold boundaries."""

    assert classify_enso(0.5) == "El Niño"
    assert classify_enso(-0.5) == "La Niña"
    assert classify_enso(0.49) == "Neutral"
    assert classify_enso(-0.49) == "Neutral"


def test_missing_sst():
    """Verify handling of missing SST observations."""

    assert classify_enso(np.nan) == "Missing"


def test_custom_threshold():
    """Verify that the classification threshold is adjustable."""

    assert classify_enso(0.6, threshold=0.7) == "Neutral"
    assert classify_enso(0.8, threshold=0.7) == "El Niño"
    assert classify_enso(-0.8, threshold=0.7) == "La Niña"

def create_test_wind():
    """Create a controlled zonal wind dataset for testing."""

    return xr.DataArray(
        [
            [20, 30, 45],
            [50, 60, 35],
            [25, 20, 15]
        ],
        dims=["lat", "lon"],
        coords={
            "lat": [50, 40, 30],
            "lon": [140, 150, 160]
        }
    )


def test_calculate_jet_latitude():
    """Verify identification of the latitude of maximum wind."""

    test_wind = create_test_wind()

    result = calculate_jet_latitude(test_wind)

    expected = np.array([40, 40, 50])

    np.testing.assert_array_equal(result.values, expected)


def test_calculate_jet_intensity():
    """Verify identification of maximum zonal wind velocity."""

    test_wind = create_test_wind()

    result = calculate_jet_intensity(test_wind)

    expected = np.array([50, 60, 45])

    np.testing.assert_array_equal(result.values, expected)
