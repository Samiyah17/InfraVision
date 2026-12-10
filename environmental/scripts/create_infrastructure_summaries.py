import pandas as pd
from pathlib import Path

PROCESSED = Path("environmental/results/tables")
RESULTS = Path("environmental/results/tables")
RESULTS.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(
    PROCESSED / "climate_infrastructure_impact_analysis_v2.csv"
)

# Summary by temperature anomaly category
anomaly_summary = (
    df.groupby("temperature_anomaly_category", sort=False)
    .agg(
        months=("valid_time", "count"),
        average_temperature_c=("temperature_c", "mean"),
        average_anomaly_c=("temperature_anomaly_c", "mean"),
        average_oni=("oni", "mean")
    )
    .reset_index()
)

anomaly_summary["road_effect"] = (
    "Potential pavement thermal/material stress; "
    "higher heat may increase asphalt softening and deformation potential"
)

anomaly_summary["railway_effect"] = (
    "Potential rail thermal expansion/contraction stress; "
    "high temperatures can increase track thermal stress"
)

anomaly_output = RESULTS / "temperature_anomaly_infrastructure_summary.csv"

anomaly_summary.to_csv(
    anomaly_output,
    index=False,
    encoding="utf-8-sig"
)

# Summary by ENSO phase
enso_summary = (
    df.groupby("enso_phase")
    .agg(
        months=("valid_time", "count"),
        average_temperature_c=("temperature_c", "mean"),
        average_anomaly_c=("temperature_anomaly_c", "mean"),
        average_oni=("oni", "mean")
    )
    .reset_index()
)

enso_summary["infrastructure_interpretation"] = (
    enso_summary["enso_phase"].map({
        "El Niño":
            "Climate context for examining associated temperature and rainfall variations",
        "La Niña":
            "Climate context for examining associated temperature and rainfall variations",
        "Neutral":
            "Reference ENSO condition for comparison"
    })
)

enso_output = RESULTS / "enso_infrastructure_summary.csv"

enso_summary.to_csv(
    enso_output,
    index=False,
    encoding="utf-8-sig"
)

print("INFRASTRUCTURE CLIMATE SUMMARIES CREATED")

print("\nTemperature anomaly summary:")
print(anomaly_summary.to_string(index=False))

print("\nENSO summary:")
print(enso_summary.to_string(index=False))

print("\nCreated files:")
print(anomaly_output)
print(enso_output)





