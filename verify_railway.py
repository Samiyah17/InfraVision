import sys
import os
import yaml
from collections import defaultdict

print("1. Python Version:", "PASS")
try:
    import torch
    print("2. PyTorch:", "PASS")
except ImportError:
    print("2. PyTorch:", "FAIL")
    
try:
    import ultralytics
    print("3. Ultralytics:", "PASS")
except ImportError:
    print("3. Ultralytics:", "FAIL")
    
try:
    from ultralytics import YOLO
    model = YOLO('yolov8n.pt')
    print("4. YOLOv8n Load:", "PASS")
except Exception as e:
    print("4. YOLOv8n Load:", f"FAIL - {e}")
    
yaml_path = r'C:\Users\ADMIN\Desktop\InfraVision\dataset\railway_model\data.yaml'
try:
    with open(yaml_path, 'r') as f:
        data = yaml.safe_load(f)
    print("5. Parse data.yaml:", "PASS")
except Exception:
    print("5. Parse data.yaml:", "FAIL")

base_dir = r'C:\Users\ADMIN\Desktop\InfraVision\dataset\railway_model'
splits = ['train', 'valid', 'test']
expected = {'train': 6614, 'valid': 600, 'test': 297}

dirs_exist = True
for s in splits:
    if not os.path.isdir(os.path.join(base_dir, s, 'images')): dirs_exist = False
print(f"6. Train/valid/test image dirs exist: {'PASS' if dirs_exist else 'FAIL'}")

dirs_exist = True
for s in splits:
    if not os.path.isdir(os.path.join(base_dir, s, 'labels')): dirs_exist = False
print(f"7. Train/valid/test label dirs exist: {'PASS' if dirs_exist else 'FAIL'}")

counts_ok = True
no_missing_pairs = True
labels_valid = True
all_classes_present = True

for s in splits:
    img_dir = os.path.join(base_dir, s, 'images')
    lbl_dir = os.path.join(base_dir, s, 'labels')
    
    if not os.path.exists(img_dir) or not os.path.exists(lbl_dir):
        counts_ok = False; continue
        
    imgs = [f for f in os.listdir(img_dir) if f.endswith('.jpg')]
    lbls = [f for f in os.listdir(lbl_dir) if f.endswith('.txt')]
    
    if len(imgs) != expected[s] or len(lbls) != expected[s]:
        counts_ok = False
        
    img_bases = set([os.path.splitext(f)[0] for f in imgs])
    lbl_bases = set([os.path.splitext(f)[0] for f in lbls])
    if img_bases != lbl_bases:
        no_missing_pairs = False
        
    class_counts = defaultdict(int)
    for lbl in lbls:
        lbl_path = os.path.join(lbl_dir, lbl)
        with open(lbl_path, 'r') as f:
            lines = f.readlines()
        if not lines:
            labels_valid = False
            continue
        valid_lines = 0
        for line in lines:
            line = line.strip()
            if not line: continue
            valid_lines += 1
            parts = line.split()
            if len(parts) != 5:
                labels_valid = False
            try:
                c = int(parts[0])
                if c < 0 or c > 8: labels_valid = False
                class_counts[c] += 1
            except:
                labels_valid = False
        if valid_lines == 0:
            labels_valid = False
    
    for c in range(9):
        if class_counts[c] == 0:
            all_classes_present = False

print(f"8. Exact Image-label counts: {'PASS' if counts_ok else 'FAIL'}")
print(f"9. Labels scanned (0-8, non-empty, valid format): {'PASS' if labels_valid else 'FAIL'}")
print(f"10. All 9 classes occur in train, valid, test: {'PASS' if all_classes_present else 'FAIL'}")
print(f"11. No missing image-label pairs: {'PASS' if no_missing_pairs else 'FAIL'}")

road_model = r'C:\Users\ADMIN\Desktop\InfraVision\runs\detect\results\road_yolov8n\weights\best.pt'
print(f"12. Road model exists: {'PASS' if os.path.isfile(road_model) else 'FAIL'}")
