"""
The Spatial and Seasonal Variability of the North Pacific
Jet Stream During ENSO Events

Author: Kate Russell
Institution: Purdue University
Course: EAPS 507
Semester: Fall 2026

This module contains reusable functions for ENSO classification,
meteorological season assignment, and the calculation of North
Pacific jet stream latitude and intensity.
"""

import numpy as np
import pandas as pd
import xarray as xr

def assign_season(month):
    """
    Assign a meteorological season based on the month.

    Parameters
    ----------
    month : int
        Calendar month represented by an integer from 1 to 12.

    Returns
    -------
    str
        Meteorological season: DJF, MAM, JJA, or SON.

    Raises
    ------
    ValueError
        If the input is not a valid calendar month.
    """

    # Assign winter months
    if month in [12, 1, 2]:
        return "DJF"

    # Assign spring months
    elif month in [3, 4, 5]:
        return "MAM"

    # Assign summer months
    elif month in [6, 7, 8]:
        return "JJA"

    # Assign autumn months
    elif month in [9, 10, 11]:
        return "SON"

    # Identify invalid inputs
    else:
        raise ValueError("Month must be between 1 and 12.")

def classify_enso(sst_anomaly, threshold=0.5):
    """
    Classify ENSO conditions based on a three-month
    running mean of Niño 3.4 SST anomalies.

    Parameters
    ----------
    sst_anomaly : float
        Three-month mean SST anomaly in degrees Celsius.
    threshold : float, optional
        SST anomaly threshold for ENSO classification.
        The default is 0.5 degrees Celsius.

    Returns
    -------
    str
        El Niño, La Niña, Neutral, or Missing.
    """

    # Account for missing SST observations
    if pd.isna(sst_anomaly):
        return "Missing"

    # Identify El Niño conditions
    elif sst_anomaly >= threshold:
        return "El Niño"

    # Identify La Niña conditions
    elif sst_anomaly <= -threshold:
        return "La Niña"

    # Identify ENSO-neutral conditions
    else:
        return "Neutral"

def calculate_jet_latitude(uwnd):
    """
    Identify the latitude of maximum zonal wind
    at each longitude.

    Parameters
    ----------
    uwnd : xarray.DataArray
        Zonal wind velocity in m/s containing
        latitude and longitude dimensions.

    Returns
    -------
    xarray.DataArray
        Latitude of maximum zonal wind in degrees
        north at each longitude.
    """

    # Identify the latitude of maximum zonal wind
    jet_latitude = uwnd.idxmax(dim="lat")

    return jet_latitude

def calculate_jet_intensity(uwnd):
    """
    Identify the maximum zonal wind velocity
    at each longitude.

    Parameters
    ----------
    uwnd : xarray.DataArray
        Zonal wind velocity in m/s containing
        latitude and longitude dimensions.

    Returns
    -------
    xarray.DataArray
        Maximum zonal wind velocity in m/s
        at each longitude.
    """

    # Identify the maximum zonal wind velocity
    jet_intensity = uwnd.max(dim="lat")

    return jet_intensity

