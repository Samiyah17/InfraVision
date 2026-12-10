import pandas as pd
from pathlib import Path

PROCESSED = Path("environmental/data/processed")
RESULTS = Path("environmental/results/tables")
RESULTS.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(
    PROCESSED / "temperature_oni_relationship.csv"
)

# Fix text encoding
df["enso_phase"] = (
    df["enso_phase"]
    .astype(str)
    .str.replace("El NiÃ±o", "El Niño", regex=False)
    .str.replace("La NiÃ±a", "La Niña", regex=False)
)

# Classify temperature anomaly relative to the
# 2021–2025 monthly baseline.
def anomaly_category(value):
    if value >= 1.0:
        return "Strong positive anomaly"
    elif value >= 0.5:
        return "Positive anomaly"
    elif value <= -1.0:
        return "Strong negative anomaly"
    elif value <= -0.5:
        return "Negative anomaly"
    else:
        return "Near baseline"

df["temperature_anomaly_category"] = (
    df["temperature_anomaly_c"].apply(anomaly_category)
)

# Potential infrastructure mechanisms.
# These are mechanisms/context, NOT predictions of actual damage.
df["road_stress_mechanism"] = (
    "Temperature variation may contribute to thermal expansion, "
    "contraction and pavement material stress; higher heat can "
    "also increase the potential for asphalt softening."
)

df["railway_stress_mechanism"] = (
    "Temperature variation can cause rail expansion and contraction; "
    "high rail temperatures can increase thermal stress in continuously "
    "welded track."
)

# ENSO is treated as climate context, not direct defect causation.
def climate_context(phase):
    if phase == "El Niño":
        return (
            "El Niño phase: use as climate context for examining "
            "temperature and rainfall variations."
        )
    elif phase == "La Niña":
        return (
            "La Niña phase: use as climate context for examining "
            "temperature and rainfall variations."
        )
    else:
        return (
            "Neutral ENSO phase: reference condition for comparison."
        )

df["enso_infrastructure_context"] = (
    df["enso_phase"].apply(climate_context)
)

output = RESULTS / "climate_infrastructure_impact_analysis_v2.csv"

df.to_csv(
    output,
    index=False,
    encoding="utf-8-sig"
)

print("CLIMATE IMPACT ANALYSIS V2 CREATED")
print(f"Rows analysed: {len(df)}")
print(f"Output: {output}")

print("\nTemperature anomaly categories:")
print(df["temperature_anomaly_category"].value_counts())

print("\nENSO phases:")
print(df["enso_phase"].value_counts())

print("\nTemperature anomaly range:")
print(
    f"{df['temperature_anomaly_c'].min():.2f} °C to "
    f"{df['temperature_anomaly_c'].max():.2f} °C"
)
