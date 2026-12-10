@echo off
cd /d "C:\Users\ADMIN\Desktop\InfraVision"

call ".venv\Scripts\activate.bat"

echo.
echo
======================================================
echo     InfraVision-Road Demo
echo
======================================================
echo.
echo Running YOLOv8nn on image.....
echo.

python -c "from ultralytics import YOLO;
model=YOLO('runs/detect/results/road_yolov8n/weights/best.pt');
model.predict(source='dataset/road/test/images/pothole_1.jpg',
imgsz=640,conf=0.25,device='cpu',save=True)"

echo.
echo
======================================================
echo Prediction COmpleted SUccessfully.
echo Check the runs\detect\predict folder.
echo
======================================================
pause