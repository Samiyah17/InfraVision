import sys
from pathlib import Path

# Fix Windows console encoding for utf-8 output
sys.stdout.reconfigure(encoding='utf-8')

# Add project root to sys.path so we can import the module easily
sys.path.insert(0, str(Path(r"C:\Users\ADMIN\Desktop\InfraVision")))

from environmental.scripts.environmental_data_api import (
    get_monthly_temperature,
    get_yearly_temperature,
    get_temperature_anomalies,
    get_enso_data,
    get_temperature_enso_combined,
    get_enso_summary,
    get_anomaly_summary,
    get_climate_infrastructure_analysis,
    get_key_environmental_metrics,
    get_latest_environmental_status
)

print("Starting verification of environmental_data_api.py...\n")

def check_func(name, func):
    try:
        res = func()
        if hasattr(res, 'shape'):
            print(f"[OK] {name}() -> DataFrame shape: {res.shape}")
        elif isinstance(res, dict):
            print(f"[OK] {name}() -> Dict keys: {list(res.keys())}")
        else:
            print(f"[OK] {name}() -> type: {type(res)}")
    except Exception as e:
        print(f"[ERROR] {name}() failed: {e}")

check_func("get_monthly_temperature", get_monthly_temperature)
check_func("get_yearly_temperature", get_yearly_temperature)
check_func("get_temperature_anomalies", get_temperature_anomalies)
check_func("get_enso_data", get_enso_data)
check_func("get_temperature_enso_combined", get_temperature_enso_combined)
check_func("get_enso_summary", get_enso_summary)
check_func("get_anomaly_summary", get_anomaly_summary)
check_func("get_climate_infrastructure_analysis", get_climate_infrastructure_analysis)

print("\n--- Key Environmental Metrics ---")
try:
    metrics = get_key_environmental_metrics()
    for k, v in metrics.items():
        print(f"{k}: {v}")
    
    # Confirm text displays correctly
    print(f"\nChecking text decoding: El Niño count is {metrics['el_nino_month_count']}, La Niña count is {metrics['la_nina_month_count']}")
except Exception as e:
    print(f"[ERROR] get_key_environmental_metrics() failed: {e}")

print("\n--- Latest Environmental Status ---")
try:
    status = get_latest_environmental_status()
    for k, v in status.items():
        print(f"{k}: {v}")
except Exception as e:
    print(f"[ERROR] get_latest_environmental_status() failed: {e}")

print("\nVerification finished.")
