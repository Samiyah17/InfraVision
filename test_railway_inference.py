from ultralytics import YOLO
import sys

try:
    model_path = r"C:\Users\ADMIN\Desktop\InfraVision\runs\detect\results\railway_yolov8n\weights\best.pt"
    img_path = r"C:\Users\ADMIN\Desktop\InfraVision\dataset\railway_model\test\images\IMG_20201114_100159_jpg.rf.9f91057f64e3c287ad705e504f6b07f4.jpg"
    print("Loading railway model...")
    model = YOLO(model_path)
    print("Running inference...")
    results = model.predict(source=img_path, conf=0.25, device='cpu')
    print("Inference successful.")
    for r in results:
        print(f"Boxes: {len(r.boxes)}")
        for box in r.boxes:
            cls_id = int(box.cls[0])
            cls_name = model.names.get(cls_id, f"railway_class_{cls_id + 1}")
            print(f"Class: {cls_name}, Conf: {float(box.conf[0]):.2f}")
    sys.exit(0)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
