import os
import shutil
from collections import defaultdict
import yaml

src_base = r'C:\Users\ADMIN\Desktop\InfraVision\dataset\railway'
dst_base = r'C:\Users\ADMIN\Desktop\InfraVision\dataset\railway_model'

splits = ['train', 'valid', 'test']

stats = {
    'train': {'images': 0, 'labels': 0, 'annotations': defaultdict(int)},
    'valid': {'images': 0, 'labels': 0, 'annotations': defaultdict(int)},
    'test': {'images': 0, 'labels': 0, 'annotations': defaultdict(int)}
}
out_of_bounds = set()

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
            continue
            
        with open(src_lbl_path, 'r') as f:
            lines = [l.strip() for l in f.readlines() if l.strip()]
            
        remapped_lines = []
        local_ann_counts = defaultdict(int)
        
        for line in lines:
            parts = line.split()
            cls_id = int(parts[0])
            
            new_cls_id = cls_id - 1
            if new_cls_id < 0 or new_cls_id > 8:
                out_of_bounds.add(new_cls_id)
                
            parts[0] = str(new_cls_id)
            remapped_lines.append(' '.join(parts))
            local_ann_counts[new_cls_id] += 1
            
        # Copy image and write new label
        src_img_path = os.path.join(src_img_dir, img_name)
        dst_img_path = os.path.join(dst_img_dir, img_name)
        dst_lbl_path = os.path.join(dst_lbl_dir, lbl_name)
        
        shutil.copy2(src_img_path, dst_img_path)
        with open(dst_lbl_path, 'w') as f:
            f.write('\n'.join(remapped_lines) + '\n')
            
        stats[split]['images'] += 1
        stats[split]['labels'] += 1
        for cid, count in local_ann_counts.items():
            stats[split]['annotations'][cid] += count

# Create data.yaml
yaml_content = {
    'train': 'train/images',
    'val': 'valid/images',
    'test': 'test/images',
    'names': {
        0: 'railway_class_1',
        1: 'railway_class_2',
        2: 'railway_class_3',
        3: 'railway_class_4',
        4: 'railway_class_5',
        5: 'railway_class_6',
        6: 'railway_class_7',
        7: 'railway_class_8',
        8: 'railway_class_9'
    }
}
yaml_path = os.path.join(dst_base, 'data.yaml')
with open(yaml_path, 'w') as f:
    yaml.dump(yaml_content, f, sort_keys=False)

print('---REPORT---')
print('REMAPPING_REQUIRED: YES')
for split in splits:
    print(f"{split.upper()}_IMAGES: {stats[split]['images']}")
    print(f"{split.upper()}_LABELS: {stats[split]['labels']}")

for split in splits:
    missing_classes = []
    for cid in range(9):
        if stats[split]['annotations'].get(cid, 0) == 0:
            missing_classes.append(cid)
    print(f"{split.upper()}_MISSING_CLASSES: {missing_classes}")

print(f"OUT_OF_BOUNDS: {list(out_of_bounds)}")
print("ORIGINAL_MODIFIED: NO")
print('---END---')
