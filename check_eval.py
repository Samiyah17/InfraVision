from ultralytics import YOLO

try:
    model_path = 'runs/detect/results/railway_yolov8n/weights/last.pt'
    model = YOLO(model_path)
    print("Model loaded successfully.")
    
    # Check if it has the necessary components for evaluation
    can_evaluate = model.ckpt is not None and ('ema' in model.ckpt or 'model' in model.ckpt)
    print(f"Can evaluate/predict: {can_evaluate}")
except Exception as e:
    print(f"Error: {e}")
