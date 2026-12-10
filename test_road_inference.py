from ultralytics import YOLO
import sys

try:
    model_path = r"C:\Users\ADMIN\Desktop\InfraVision\runs\detect\results\road_yolov8n\weights\best.pt"
    img_path = r"C:\Users\ADMIN\Desktop\InfraVision\dataset\road\test\images\pothole_1.jpg"
    print("Loading model...")
    model = YOLO(model_path)
    print("Running inference...")
    results = model.predict(source=img_path, conf=0.25, device='cpu')
    print("Inference successful.")
    for r in results:
        print(f"Boxes: {len(r.boxes)}")
        for box in r.boxes:
            print(f"Class: {int(box.cls[0])}, Conf: {float(box.conf[0]):.2f}")
    sys.exit(0)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
