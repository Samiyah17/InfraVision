import sys
import importlib

print(f"Python version: {sys.version}")
print("-" * 40)

required_libraries = [
    ("ultralytics", "ultralytics"),
    ("torch", "torch"),
    ("cv2", "opencv-python"),
    ("numpy", "numpy"),
    ("pandas", "pandas"),
    ("matplotlib", "matplotlib")
]

all_passed = True

for import_name, pkg_name in required_libraries:
    try:
        module = importlib.import_module(import_name)
        version = getattr(module, '__version__', 'Unknown')
        print(f"[OK] {pkg_name} imported successfully (Version: {version})")
    except ImportError as e:
        print(f"[ERROR] Failed to import {pkg_name}: {e}")
        all_passed = False

print("-" * 40)
try:
    import torch
    print("[INFO] PyTorch is available.")
    cuda_available = torch.cuda.is_available()
    print(f"[INFO] CUDA available: {cuda_available}")
    if cuda_available:
        print(f"[INFO] CUDA Device: {torch.cuda.get_device_name(0)}")
except ImportError:
    pass

print("-" * 40)
if all_passed:
    print("Environment verification PASSED.")
else:
    print("Environment verification FAILED.")
