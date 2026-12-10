from ultralytics import YOLO

try:
    model_path = 'runs/detect/results/railway_yolov8n/weights/last.pt'
    model = YOLO(model_path)
    print("Model loaded successfully.")
    is_resumable = model.ckpt is not None and 'optimizer' in model.ckpt
    print(f"Can resume: {is_resumable}")
except Exception as e:
    print(f"Error: {e}")
