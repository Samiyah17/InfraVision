import os
import glob

def inspect_folder(folder):
    jpg_files = set([os.path.splitext(os.path.basename(f))[0] for f in glob.glob(os.path.join(folder, '*.jpg'))])
    txt_files = set([os.path.splitext(os.path.basename(f))[0] for f in glob.glob(os.path.join(folder, '*.txt'))])
    
    unmatched_jpg = jpg_files - txt_files
    unmatched_txt = txt_files - jpg_files
    
    class_ids = set()
    for txt in txt_files:
        if txt not in jpg_files: continue
        with open(os.path.join(folder, txt + '.txt'), 'r') as f:
            for line in f:
                parts = line.strip().split()
                if parts:
                    class_ids.add(parts[0])
                    
    return len(jpg_files), len(txt_files), unmatched_jpg, unmatched_txt, class_ids

cracks_info = inspect_folder('c:/Users/ADMIN/Desktop/InfraVision/Data_sets/Data_sets/cracks')
pothole_info = inspect_folder('c:/Users/ADMIN/Desktop/InfraVision/Data_sets/Data_sets/pothole')

print('Cracks:', cracks_info)
print('Pothole:', pothole_info)
