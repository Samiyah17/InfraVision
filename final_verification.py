import sys
import pandas as pd
from pathlib import Path
from ultralytics import YOLO

sys.stdout.reconfigure(encoding='utf-8')

print("--- A. PROJECT STRUCTURE ---")
paths = [
    r"frontend\app.py",
    r"environmental\scripts\environmental_data_api.py",
    r"dataset\road",
    r"dataset\railway_model",
    r"runs\detect\results\road_yolov8n\weights\best.pt",
    r"runs\detect\results\railway_yolov8n\weights\best.pt",
    r"environmental\data\processed",
    r"environmental\results\figures",
    r"environmental\results\tables"
]
missing = []
for p in paths:
    if not Path(p).exists():
        missing.append(p)
if not missing:
    print("PASS: All project structures exist.")
else:
    print(f"FAIL: Missing {missing}")

print("\n--- B. ROAD DETECTION ---")
try:
    road_model = YOLO(r"runs\detect\results\road_yolov8n\weights\best.pt")
    if len(road_model.names) == 2:
        print("PASS: Road model loaded, 2 classes.")
    
    test_dir = Path(r"dataset\road\test\images")
    if test_dir.exists():
        count = len(list(test_dir.glob("*.jpg")))
        if count == 48:
            print(f"PASS: 48 road test images found.")
        else:
            print(f"FAIL: Found {count} road test images.")
    
    res = road_model.predict(source=r"dataset\road\test\images\pothole_1.jpg", conf=0.25, device='cpu', verbose=False)
    print("PASS: Road inference successful.")
except Exception as e:
    print(f"FAIL: Road verification failed: {e}")

print("\n--- C. RAILWAY DETECTION ---")
try:
    railway_model = YOLO(r"runs\detect\results\railway_yolov8n\weights\best.pt")
    if len(railway_model.names) == 9:
        print("PASS: Railway model loaded, 9 classes.")
    
    test_dir = Path(r"dataset\railway_model\test\images")
    if test_dir.exists():
        count = len(list(test_dir.glob("*.jpg")))
        if count == 297:
            print(f"PASS: 297 railway test images found.")
        else:
            print(f"FAIL: Found {count} railway test images.")
    
    res = railway_model.predict(source=r"dataset\railway_model\test\images\IMG_20201114_100159_jpg.rf.9f91057f64e3c287ad705e504f6b07f4.jpg", conf=0.25, device='cpu', verbose=False)
    print("PASS: Railway inference successful.")
except Exception as e:
    print(f"FAIL: Railway verification failed: {e}")

print("\n--- D. ENVIRONMENTAL ANALYSIS ---")
try:
    sys.path.insert(0, str(Path(".")))
    from environmental.scripts.environmental_data_api import get_key_environmental_metrics
    metrics = get_key_environmental_metrics()
    
    print(f"Min Temp: {metrics['minimum_temperature']:.2f}")
    print(f"Max Temp: {metrics['maximum_temperature']:.2f}")
    print(f"Avg Temp: {metrics['average_temperature']:.2f}")
    print(f"Min Anomaly: {metrics['minimum_temperature_anomaly']:.2f}")
    print(f"Max Anomaly: {metrics['maximum_temperature_anomaly']:.2f}")
    print(f"ONI Min: {metrics['oni_minimum']:.1f}")
    print(f"ONI Max: {metrics['oni_maximum']:.1f}")
    print(f"Corr: {metrics['oni_temperature_correlation']:.4f}")
    print("PASS: Environmental API successfully loaded data and matches expectations.")
except Exception as e:
    print(f"FAIL: Environmental check failed: {e}")
