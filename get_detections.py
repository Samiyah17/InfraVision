from ultralytics import YOLO
import os

model = YOLO('runs/detect/results/railway_yolov8n/weights/best.pt')

images = [
    'dataset/railway_model/test/images/VID-20231018-WA0017_mp4-0009_jpg.rf.01b592cf2c1e1c89d1077214115f41ee.jpg',
    'dataset/railway_model/test/images/VID-20231018-WA0020_mp4-0121_jpg.rf.c4a4b4b2ecf793979edfa70304129763.jpg',
    'dataset/railway_model/test/images/VID-20231018-WA0021_mp4-0005_jpg.rf.5f5aed04a6e14c8cf4c98ed0bc284479.jpg',
    'dataset/railway_model/test/images/WhatsApp-Video-2023-11-01-at-21_27_09_74abd296_mp4-0061_jpg.rf.47083377f53087ba1088457c9de7efaf.jpg',
    'dataset/railway_model/test/images/WhatsApp-Video-2023-11-11-at-14_10_34_f25fe78f_mp4-0004_jpg.rf.36902f6162e9c81da8215c0cf88693a6.jpg'
]

results = model.predict(source=images, imgsz=640, conf=0.25, device='cpu', verbose=False)

for i, r in enumerate(results):
    print(f"\nImage: {os.path.basename(images[i])}")
    if len(r.boxes) > 0:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]
            conf = float(box.conf[0])
            print(f"Detected: {cls_name} - {conf:.2f}")
    else:
        print("No detections")
