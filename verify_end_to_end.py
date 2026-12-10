import os
import sys
from pathlib import Path
from ultralytics import YOLO

# Fix Windows console encoding for utf-8 output
sys.stdout.reconfigure(encoding='utf-8')

print("=== CHECK 1: PROJECT STRUCTURE ===")
paths_to_check = [
    r"runs\detect\results\road_yolov8n\weights\best.pt",
    r"dataset\road\data.yaml",
    r"dataset\road\test\images",
    r"runs\detect\results\railway_yolov8n\weights\best.pt",
    r"dataset\railway_model",
    r"dataset\railway_model\test\images",
    r"environmental\scripts\environmental_data_api.py",
    r"environmental\data\processed",
    r"environmental\results\figures",
    r"environmental\results\tables",
    r"frontend\app.py"
]

all_paths_exist = True
for p in paths_to_check:
    if not Path(p).exists():
        print(f"MISSING: {p}")
        all_paths_exist = False
if all_paths_exist:
    print("All project structure paths exist.")

print("\n=== CHECK 2: MODEL LOADING ===")
try:
    road_model = YOLO(r"runs\detect\results\road_yolov8n\weights\best.pt")
    print(f"Road model loaded. Classes: {len(road_model.names)}")
except Exception as e:
    print(f"Road model failed to load: {e}")

try:
    railway_model = YOLO(r"runs\detect\results\railway_yolov8n\weights\best.pt")
    print(f"Railway model loaded. Classes: {len(railway_model.names)}")
except Exception as e:
    print(f"Railway model failed to load: {e}")

print("\n=== CHECK 3: ROAD INFERENCE ===")
try:
    results_road = road_model.predict(source=r"dataset\road\test\images\pothole_1.jpg", conf=0.25, device='cpu')
    print("Road inference succeeded.")
    for r in results_road:
        print(f"Detections: {len(r.boxes)}")
        for box in r.boxes:
            cls_id = int(box.cls[0])
            print(f"Class: {road_model.names[cls_id]}, Conf: {float(box.conf[0]):.2f}")
except Exception as e:
    print(f"Road inference failed: {e}")

print("\n=== CHECK 4: RAILWAY INFERENCE ===")
try:
    results_railway = railway_model.predict(source=r"dataset\railway_model\test\images\IMG_20201114_100159_jpg.rf.9f91057f64e3c287ad705e504f6b07f4.jpg", conf=0.25, device='cpu')
    print("Railway inference succeeded.")
    for r in results_railway:
        print(f"Detections: {len(r.boxes)}")
        for box in r.boxes:
            cls_id = int(box.cls[0])
            print(f"Class: {railway_model.names.get(cls_id, f'railway_class_{cls_id + 1}')}, Conf: {float(box.conf[0]):.2f}")
except Exception as e:
    print(f"Railway inference failed: {e}")

print("\n=== CHECK 5: ENVIRONMENTAL API ===")
try:
    sys.path.insert(0, str(Path(".")))
    from environmental.scripts.environmental_data_api import get_key_environmental_metrics
    metrics = get_key_environmental_metrics()
    print("API loaded successfully.")
    print(f"Period: {metrics['analysis_period']}")
    print(f"Months: {metrics['number_of_months_analyzed']}")
    print(f"El Nino: {metrics['el_nino_month_count']}")
    print(f"La Nina: {metrics['la_nina_month_count']}")
    print(f"Neutral: {metrics['neutral_month_count']}")
    print(f"ONI-Temp Corr: {metrics['oni_temperature_correlation']}")
    print(f"Min Temp: {metrics['minimum_temperature']}")
    
    figures = [
        r"environmental\results\figures\india_temperature_trend_2021_2025.png",
        r"environmental\results\figures\noaa_oni_trend_2021_2025.png",
        r"environmental\results\figures\temperature_anomaly_vs_oni_2021_2025.png"
    ]
    all_figs_exist = True
    for f in figures:
        if not Path(f).exists():
            print(f"MISSING FIG: {f}")
            all_figs_exist = False
    if all_figs_exist:
        print("All three environmental figures exist.")
except Exception as e:
    print(f"Environmental API check failed: {e}")

print("\nFinished verification script.")
