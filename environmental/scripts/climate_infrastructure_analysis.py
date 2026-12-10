import pandas as pd
from pathlib import Path

BASE = Path("environmental")
PROCESSED = BASE / "data" / "processed"
RESULTS = BASE / "results" / "tables"

RESULTS.mkdir(parents=True, exist_ok=True)

# Load existing environmental data
temp = pd.read_csv(
    PROCESSED / "temperature_oni_relationship.csv"
)

# Clean ENSO text encoding if required
temp["enso_phase"] = (
    temp["enso_phase"]
    .astype(str)
    .str.replace("El NiÃ±o", "El Niño", regex=False)
    .str.replace("La NiÃ±a", "La Niña", regex=False)
)

# Temperature thresholds are used only as analytical categories,
# not as predictions of actual infrastructure failure.
def temperature_condition(value):
    if value >= 20:
        return "High temperature"
    elif value >= 15:
        return "Moderate temperature"
    else:
        return "Lower temperature"

temp["temperature_condition"] = temp["temperature_c"].apply(
    temperature_condition
)

# Potential infrastructure stress interpretation
def road_impact(condition):
    if condition == "High temperature":
        return "Higher potential for asphalt softening, rutting and thermal stress"
    elif condition == "Moderate temperature":
        return "Moderate potential for temperature-related pavement stress"
    return "Lower temperature-related thermal stress potential"

def railway_impact(condition):
    if condition == "High temperature":
        return "Higher potential for rail expansion and thermal track stress"
    elif condition == "Moderate temperature":
        return "Moderate potential for temperature-related rail stress"
    return "Lower temperature-related thermal stress potential"

temp["road_temperature_impact"] = temp["temperature_condition"].apply(
    road_impact
)

temp["railway_temperature_impact"] = temp["temperature_condition"].apply(
    railway_impact
)

# El Niño / La Niña provide climate context.
def enso_context(phase):
    if phase == "El Niño":
        return "El Niño climate context; temperature and rainfall patterns may differ from neutral conditions"
    elif phase == "La Niña":
        return "La Niña climate context; temperature and rainfall patterns may differ from neutral conditions"
    return "Neutral ENSO climate context"

temp["enso_context"] = temp["enso_phase"].apply(enso_context)

# Save the combined climate-impact analysis
output = RESULTS / "climate_infrastructure_impact_analysis.csv"
temp.to_csv(output, index=False, encoding="utf-8-sig")

print("CLIMATE IMPACT ANALYSIS CREATED")
print(f"Rows analysed: {len(temp)}")
print(f"Output: {output}")
print("\nENSO phases:")
print(temp["enso_phase"].value_counts())
print("\nTemperature conditions:")
print(temp["temperature_condition"].value_counts())
