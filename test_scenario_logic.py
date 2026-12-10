import sys
from pathlib import Path
import pandas as pd

# Load Reference Data
sys.path.insert(0, str(Path(".")))
from environmental.scripts.environmental_data_api import get_monthly_temperature

def test_scenario(infra_type, temp_input, month_name, enso_phase):
    print(f"\n--- Testing Scenario: {infra_type}, {temp_input}°C, {month_name}, {enso_phase} ---")
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    
    df_monthly = get_monthly_temperature()
    df_monthly['valid_time'] = pd.to_datetime(df_monthly['valid_time'])
    df_monthly['month'] = df_monthly['valid_time'].dt.month
    
    month_idx = months.index(month_name) + 1
    ref_temp = float(df_monthly[df_monthly['month'] == month_idx]['temperature_c'].mean())
    print(f"Reference Temperature from Environmental Data: {ref_temp:.2f} °C")
    
    anomaly = temp_input - ref_temp
    print(f"Calculated Anomaly: {anomaly:+.2f} °C")
    
    if anomaly >= 1.0:
        cat = "Strong positive anomaly"
    elif anomaly >= 0.5:
        cat = "Positive anomaly"
    elif anomaly > -0.5:
        cat = "Near baseline"
    elif anomaly > -1.0:
        cat = "Negative anomaly"
    else:
        cat = "Strong negative anomaly"
        
    print(f"Anomaly Category: {cat}")
    
    # Impact
    if infra_type == "Road":
        if anomaly >= 0.5:
            impact = "Increased temperature can contribute to asphalt softening..."
        elif anomaly <= -0.5:
            impact = "Cooling causes material contraction..."
        else:
            impact = "The scenario represents relatively small temperature deviation..."
    else:
        if anomaly >= 0.5:
            impact = "Rails expand with increasing temperature..."
        elif anomaly <= -0.5:
            impact = "Rails contract with decreasing temperature..."
        else:
            impact = "The temperature deviation from the reference baseline is relatively small."
            
    print(f"Impact: {impact}")
    
    # ENSO
    if enso_phase == "El Niño":
        enso_ctx = "El Niño is a climate context that can influence regional weather..."
    elif enso_phase == "La Niña":
        enso_ctx = "La Niña represents the opposite ENSO phase..."
    else:
        enso_ctx = "There is no El Niño/La Niña classification for the selected scenario."
    print(f"ENSO Context: {enso_ctx}")

# Road Scenario 1
test_scenario("Road", 35.0, "July", "El Niño")
test_scenario("Road", 15.0, "July", "La Niña") # Dynamic change

# Railway Scenario
test_scenario("Railway", 45.0, "May", "Neutral")

