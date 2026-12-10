# InfraVision: AI-Based Infrastructure Stress Assessment

This project is a computer-vision-based infrastructure inspection system using YOLO.

## Features
1. Railway and road infrastructure defect detection.
2. Detection of cracks.
3. Detection of potholes.
4. Detection of surface deformation/damage.
5. Temperature information related to infrastructure conditions.
6. NOAA Oceanic Niño Index (ONI) / El Niño-related environmental information.
7. Model evaluation using Precision, Recall, mAP and F1-Score.
8. Visualization of detection and assessment results.

## Datasets
- Public railway defect dataset
- Road Defect Dataset
- ERA5-Land temperature/weather data
- NOAA ONI data

## Dataset Link :- https://drive.google.com/drive/folders/1_Brdgvj3tLee4dJKt0xEPOX_PSVhexVc?usp=sharing

## Structure
- `data/`: Directory for datasets (Public railway defect dataset, Road Defect Dataset, ERA5-Land, NOAA ONI)
- `src/`: Source code directory
  - `data_preprocessing.py`: Data loading and preprocessing scripts.
  - `model_training.py`: YOLO model training scripts.
  - `model_evaluation.py`: Model evaluation metrics calculation.
  - `inference.py`: Inference on new images/videos.
  - `visualization.py`: Visualization of results.

## Development Environment
- Operating System: Windows
- Programming Language: Python 3.x
- IDE: VS Code
- AI Model: YOLO
- Deep Learning Framework: PyTorch
- Image Processing: OpenCV
- Data Processing: Pandas and NumPy
- Visualization: Matplotlib
- Code Management: Git/GitHub
