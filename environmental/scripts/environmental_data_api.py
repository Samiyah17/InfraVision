import pandas as pd
from pathlib import Path

# Base directory for the environmental component
# This resolves to the 'environmental' directory regardless of where the script is called from
BASE_DIR = Path(__file__).resolve().parent.parent

def _load_csv(relative_path: str) -> pd.DataFrame:
    """Helper function to load a CSV file using utf-8 encoding."""
    file_path = BASE_DIR / relative_path
    if not file_path.exists():
        raise FileNotFoundError(f"Required data file not found: {file_path}")
    return pd.read_csv(file_path, encoding='utf-8')

def get_monthly_temperature() -> pd.DataFrame:
    """
    Return the monthly temperature data.
    Provides environmental context for examining associated temperature variation.
    """
    return _load_csv("data/processed/india_monthly_temperature.csv")

def get_yearly_temperature() -> pd.DataFrame:
    """
    Return yearly temperature summary.
    Provides long-term environmental context.
    """
    return _load_csv("data/processed/india_yearly_temperature.csv")

def get_temperature_anomalies() -> pd.DataFrame:
    """
    Return monthly temperature anomaly data.
    Provides context for potential infrastructure thermal/material stress.
    """
    return _load_csv("data/processed/india_temperature_anomalies.csv")

def get_enso_data() -> pd.DataFrame:
    """
    Return NOAA ONI and ENSO phase data.
    Provides contextual analysis of El Niño, La Niña, and Neutral phases.
    """
    return _load_csv("data/processed/noaa_oni_classified.csv")

def get_temperature_enso_combined() -> pd.DataFrame:
    """
    Return the combined temperature, ONI, and ENSO dataset.
    Provides a comprehensive dataset for contextual analysis.
    """
    return _load_csv("data/processed/temperature_enso_combined.csv")

def get_enso_summary() -> pd.DataFrame:
    """
    Return the El Niño / La Niña / Neutral summary.
    Provides climate context for examining associated temperature and rainfall variations.
    """
    return _load_csv("results/tables/enso_infrastructure_summary.csv")

def get_anomaly_summary() -> pd.DataFrame:
    """
    Return the temperature anomaly category summary.
    Provides analysis of potential pavement and rail thermal stress.
    """
    return _load_csv("results/tables/temperature_anomaly_infrastructure_summary.csv")

def get_climate_infrastructure_analysis() -> pd.DataFrame:
    """
    Return the climate-infrastructure impact analysis.
    Provides a contextual analysis of potential stress, NOT causal proof.
    """
    return _load_csv("results/tables/climate_infrastructure_impact_analysis_v2.csv")

def get_key_environmental_metrics() -> dict:
    """
    Return a simple dictionary containing key dashboard values.
    Calculates metrics dynamically based on existing processed data.
    """
    df_combined = get_temperature_enso_combined()
    
    # Calculate ONI-temperature correlation using pandas
    # Assuming 'temperature_anomaly_c' and 'oni' are columns in the relationship data
    df_relationship = _load_csv("data/processed/temperature_oni_relationship.csv")
    correlation = df_relationship['temperature_anomaly_c'].corr(df_relationship['oni'])
    
    # Get phase counts
    enso_summary = get_enso_summary()
    # Safely extract months for each phase
    def get_phase_months(phase):
        res = enso_summary[enso_summary['enso_phase'] == phase]
        if not res.empty:
            return int(res['months'].iloc[0])
        return 0

    metrics = {
        "analysis_period": f"{df_combined['valid_time'].min()[:4]} - {df_combined['valid_time'].max()[:4]}",
        "number_of_months_analyzed": len(df_combined),
        "el_nino_month_count": get_phase_months("El Niño"),
        "la_nina_month_count": get_phase_months("La Niña"),
        "neutral_month_count": get_phase_months("Neutral"),
        "minimum_temperature": float(df_combined['temperature_c'].min()),
        "maximum_temperature": float(df_combined['temperature_c'].max()),
        "average_temperature": float(df_combined['temperature_c'].mean()),
        "minimum_temperature_anomaly": float(df_relationship['temperature_anomaly_c'].min()),
        "maximum_temperature_anomaly": float(df_relationship['temperature_anomaly_c'].max()),
        "oni_minimum": float(df_combined['oni'].min()),
        "oni_maximum": float(df_combined['oni'].max()),
        "oni_temperature_correlation": float(correlation)
    }
    return metrics

def get_latest_environmental_status() -> dict:
    """
    Return a small dictionary describing the latest available environmental record.
    Provides current climate context.
    """
    df_relationship = _load_csv("data/processed/temperature_oni_relationship.csv")
    # Assuming the data is sorted or the last row is the latest
    latest_record = df_relationship.sort_values(by="valid_time").iloc[-1]
    
    status = {
        "valid_time": latest_record['valid_time'],
        "temperature_c": float(latest_record['temperature_c']),
        "temperature_anomaly_c": float(latest_record['temperature_anomaly_c']),
        "oni": float(latest_record['oni']),
        "enso_phase": latest_record['enso_phase']
    }
    return status
