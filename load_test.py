from ultralytics import YOLO
import sys

def test_model(path, name):
    try:
        model = YOLO(path)
        print(f"{name} Load Succeeded: True")
        print(f"{name} Model Type: {model.task}")
        print(f"{name} Number of Classes: {len(model.names)}")
        return "PASS"
    except Exception as e:
        print(f"{name} Load Succeeded: False (Error: {e})")
        return "FAIL"

road_res = test_model('runs/detect/results/road_yolov8n/weights/best.pt', 'Road Model')
rail_res = test_model('runs/detect/results/railway_yolov8n/weights/best.pt', 'Railway Model')

print(f"\nROAD MODEL LOAD: {road_res}")
print(f"RAILWAY MODEL LOAD: {rail_res}")
print("\nMODEL LOADING TEST COMPLETE")
