"""
core/climate.py

Reusable module for extracting location-specific ERA5-Land temperature information.
This module extracts 2-m air temperature (t2m) from a local NetCDF file for a specific
latitude and longitude by finding the nearest grid cell. It calculates a simple historical
monthly climatology (mean and standard deviation) based on the 2021-2025 dataset.

STATISTICAL LIMITATION:
The climatology and z-scores calculated in this module are based on exactly 5 years 
of data (2021-2025) which provides exactly 5 observations per calendar month (n=5).
This is a project-specific historical indicator and does NOT represent a standard 
30-year climatological baseline. The z-score should NOT be interpreted as a probability 
of failure, probability of damage, risk percentage, structural failure prediction, or 
engineering safety threshold. No percentiles are calculated due to the small sample size.
"""

import xarray as xr
import numpy as np
import pandas as pd
from pathlib import Path

# Resolve base path assuming this script is in core/
BASE_DIR = Path(__file__).resolve().parent.parent
NC_FILE = BASE_DIR / "environmental" / "data" / "raw" / "era5_land" / "india_temperature_2021_2025.nc"


def load_era5_dataset() -> xr.Dataset:
    """
    Loads the ERA5-Land NetCDF dataset.
    """
    if not NC_FILE.exists():
        raise FileNotFoundError(f"ERA5-Land NetCDF not found at {NC_FILE}")
    return xr.open_dataset(NC_FILE)


def get_nearest_grid_cell(ds: xr.Dataset, lat: float, lon: float) -> dict:
    """
    Finds the nearest available ERA5-Land grid cell for a given latitude and longitude.
    """
    # Use xarray's sel with method='nearest' to find the closest grid point
    lat_val = float(ds.latitude.sel(latitude=lat, method='nearest').values)
    lon_val = float(ds.longitude.sel(longitude=lon, method='nearest').values)
    
    # Calculate simple Euclidean distance in degrees
    distance = float(np.sqrt((lat_val - lat)**2 + (lon_val - lon)**2))
    
    return {
        "requested_latitude": lat,
        "requested_longitude": lon,
        "selected_grid_latitude": lat_val,
        "selected_grid_longitude": lon_val,
        "grid_distance_degrees": distance
    }


def extract_monthly_series(ds: xr.Dataset, lat_val: float, lon_val: float) -> list:
    """
    Extracts the monthly temperature series (in Celsius) for a specific grid cell.
    Returns a list of dictionaries.
    """
    # Select the specific grid point
    point_data = ds.sel(latitude=lat_val, longitude=lon_val)
    t2m_k = point_data['t2m'].values
    
    # Convert Kelvin to Celsius
    t2m_c = t2m_k - 273.15
    times = point_data['valid_time'].values
    times_pd = pd.to_datetime(times)
    
    series = []
    for i in range(len(times)):
        series.append({
            "year": int(times_pd[i].year),
            "month": int(times_pd[i].month),
            "temperature_c": float(t2m_c[i])
        })
        
    return series


def calculate_monthly_climatology(series: list, target_month: int) -> dict:
    """
    Calculates the historical climatology (mean and standard deviation) for a specific calendar month.
    """
    # Filter the series for the target calendar month
    month_temps = [entry["temperature_c"] for entry in series if entry["month"] == target_month]
    
    sample_count = len(month_temps)
    
    if sample_count == 0:
        return {
            "calendar_month": target_month,
            "historical_temperatures_used": [],
            "sample_count": 0,
            "mean_temperature_c": None,
            "standard_deviation_c": None
        }
        
    mean_temp = float(np.mean(month_temps))
    # Use ddof=1 for sample standard deviation
    std_temp = float(np.std(month_temps, ddof=1)) if sample_count > 1 else 0.0
    
    return {
        "calendar_month": target_month,
        "historical_temperatures_used": month_temps,
        "sample_count": sample_count,
        "mean_temperature_c": mean_temp,
        "standard_deviation_c": std_temp
    }


def analyze_scenario_temperature(scenario_temp: float, climatology: dict) -> dict:
    """
    Calculates the anomaly and z-score for a user-provided scenario temperature.
    """
    mean_temp = climatology.get("mean_temperature_c")
    std_temp = climatology.get("standard_deviation_c")
    sample_count = climatology.get("sample_count")
    
    if mean_temp is None:
        return {
            "error": "Climatology is missing mean temperature."
        }
        
    anomaly = scenario_temp - mean_temp
    
    if std_temp is None or std_temp == 0.0:
        z_score = 0.0
    else:
        z_score = anomaly / std_temp
        
    return {
        "scenario_temperature_c": float(scenario_temp),
        "historical_monthly_mean_c": float(mean_temp),
        "historical_monthly_standard_deviation_c": float(std_temp),
        "temperature_anomaly_c": float(anomaly),
        "z_score": float(z_score),
        "sample_count": sample_count
    }
