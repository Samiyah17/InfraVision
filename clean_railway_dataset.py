import os
import shutil
from collections import defaultdict

src_base = r'C:\Users\ADMIN\Desktop\InfraVision\dataset\railway_raw\rail defects detection.v18i.yolov8'
dst_base = r'C:\Users\ADMIN\Desktop\InfraVision\dataset\railway'

skipped_no_label = 0
skipped_empty = 0
skipped_only_class0 = 0

stats = {
    'train': {'images': 0, 'labels': 0, 'annotations': defaultdict(int)},
    'valid': {'images': 0, 'labels': 0, 'annotations': defaultdict(int)},
    'test': {'images': 0, 'labels': 0, 'annotations': defaultdict(int)}
}
out_of_bounds = set()

splits = ['train', 'valid', 'test']

for split in splits:
    src_img_dir = os.path.join(src_base, split, 'images')
    src_lbl_dir = os.path.join(src_base, split, 'labels')
    
    dst_img_dir = os.path.join(dst_base, split, 'images')
    dst_lbl_dir = os.path.join(dst_base, split, 'labels')
    
    os.makedirs(dst_img_dir, exist_ok=True)
    os.makedirs(dst_lbl_dir, exist_ok=True)
    
    if not os.path.exists(src_img_dir):
        continue
        
    for img_name in os.listdir(src_img_dir):
        if not img_name.endswith(('.jpg', '.jpeg', '.png')):
            continue
            
        base_name = os.path.splitext(img_name)[0]
        lbl_name = base_name + '.txt'
        src_lbl_path = os.path.join(src_lbl_dir, lbl_name)
        
        if not os.path.exists(src_lbl_path):
            skipped_no_label += 1
            continue
            
        with open(src_lbl_path, 'r') as f:
            lines = [l.strip() for l in f.readlines() if l.strip()]
            
        if not lines:
            skipped_empty += 1
            continue
            
        filtered_lines = []
        local_ann_counts = defaultdict(int)
        
        for line in lines:
            try:
                parts = line.split()
                cls_id = int(parts[0])
            except (ValueError, IndexError):
                continue
                
            if cls_id == 0:
                continue
            
            if cls_id not in [1,2,3,4,5,6,7,8,9]:
                out_of_bounds.add(cls_id)
                
            filtered_lines.append(line)
            local_ann_counts[cls_id] += 1
            
        if not filtered_lines:
            skipped_only_class0 += 1
            continue
            
        # Copy image and write new label
        src_img_path = os.path.join(src_img_dir, img_name)
        dst_img_path = os.path.join(dst_img_dir, img_name)
        dst_lbl_path = os.path.join(dst_lbl_dir, lbl_name)
        
        shutil.copy2(src_img_path, dst_img_path)
        with open(dst_lbl_path, 'w') as f:
            f.write('\n'.join(filtered_lines) + '\n')
            
        stats[split]['images'] += 1
        stats[split]['labels'] += 1
        for cid, count in local_ann_counts.items():
            stats[split]['annotations'][cid] += count

print('---REPORT---')
for split in splits:
    print(f"{split.upper()}_IMAGES: {stats[split]['images']}")
    print(f"{split.upper()}_LABELS: {stats[split]['labels']}")

target_ids = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
for cid in target_ids:
    total = sum(stats[s]['annotations'].get(cid, 0) for s in splits)
    print(f"CLASS_{cid}_TOTAL: {total}")

print(f"OUT_OF_BOUNDS: {list(out_of_bounds)}")
print(f"SKIPPED_NO_LABEL: {skipped_no_label}")
print(f"SKIPPED_EMPTY: {skipped_empty}")
print(f"SKIPPED_ONLY_CLASS0: {skipped_only_class0}")
print("ORIGINAL_MODIFIED: NO")
print('---END---')
