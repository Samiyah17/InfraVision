import sys
import pandas as pd
from pathlib import Path
from ultralytics import YOLO

sys.path.insert(0, str(Path(".")))
from environmental.scripts.environmental_data_api import get_monthly_temperature

def test_integration(infra_type, img_path, temp_input, month_name, enso_phase):
    print(f"\n--- Testing Integration: {infra_type}, {temp_input}°C, {month_name}, {enso_phase} ---")
    
    # 1. YOLO
    if infra_type == "Road":
        model = YOLO(r"runs\detect\results\road_yolov8n\weights\best.pt")
    else:
        model = YOLO(r"runs\detect\results\railway_yolov8n\weights\best.pt")
        
    results = model.predict(source=img_path, conf=0.25, device='cpu', verbose=False)
    boxes = results[0].boxes
    detected = []
    for box in boxes:
        cls_id = int(box.cls[0])
        if infra_type == "Road":
            names = {0: "crack", 1: "pothole"}
            detected.append(names.get(cls_id, f"Class {cls_id}"))
        else:
            detected.append(model.names.get(cls_id, f"railway_class_{cls_id+1}"))
    detected_str = ", ".join(set(detected)) if detected else "no visible condition"
    print(f"YOLO Detected: {detected_str}")
    
    # 2. Temp
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    df_monthly = get_monthly_temperature()
    df_monthly['valid_time'] = pd.to_datetime(df_monthly['valid_time'])
    df_monthly['month'] = df_monthly['valid_time'].dt.month
    month_idx = months.index(month_name) + 1
    ref_temp = float(df_monthly[df_monthly['month'] == month_idx]['temperature_c'].mean())
    anomaly = temp_input - ref_temp
    
    if anomaly >= 1.0: cat = "Strong positive anomaly"
    elif anomaly >= 0.5: cat = "Positive anomaly"
    elif anomaly > -0.5 and anomaly < 0.5: cat = "Near baseline"
    elif anomaly <= -0.5 and anomaly > -1.0: cat = "Negative anomaly"
    else: cat = "Strong negative anomaly"
    print(f"Anomaly: {anomaly:+.2f} ({cat})")
    
    # 3. Impact
    if infra_type == "Road":
        if anomaly >= 0.5:
            impact = f"YOLO detected {detected_str}. The selected temperature is substantially above the monthly reference, representing a {cat.lower()}. Higher temperatures can contribute to asphalt softening and thermal expansion and may increase susceptibility to further surface deformation, rutting, or deterioration around an existing damaged area."
        elif anomaly <= -0.5:
            impact = f"YOLO detected {detected_str}. Cooling causes thermal contraction and temperature cycling may contribute to material movement and stress around the detected condition."
        else:
            impact = f"YOLO detected {detected_str}. The temperature deviation is relatively small compared with the selected monthly reference, so the temperature-related stress context is comparatively lower."
    else:
        if anomaly >= 0.5:
            impact = f"YOLO detected {detected_str}. The selected temperature represents a {cat.lower()}. Rail expansion at elevated temperatures can increase compressive thermal stress and, under unfavorable conditions, contribute to deformation or buckling risk in continuously welded track."
        elif anomaly <= -0.5:
            impact = f"YOLO detected {detected_str}. Rails contract with decreasing temperature and thermal movement can increase tensile thermal stress."
        else:
            impact = f"YOLO detected {detected_str}. The temperature deviation from the reference is relatively small."
    print(f"Impact: {impact}")

test_integration("Road", r"dataset\road\test\images\pothole_1.jpg", 35.0, "July", "El Niño")
test_integration("Railway", r"dataset\railway_model\test\images\IMG_20201114_100159_jpg.rf.9f91057f64e3c287ad705e504f6b07f4.jpg", 45.0, "May", "Neutral")
