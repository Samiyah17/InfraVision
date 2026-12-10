"""
Test script for Stage A backend verification
Verifies that all API endpoints (/api/dashboard, /api/environment, /api/model-performance, /api/analyze)
work accurately and return expected schemas and values.
"""

import urllib.request
import json
import io
import sys
from pathlib import Path

BASE_URL = "http://127.0.0.1:8505"

def test_get_endpoint(endpoint):
    url = f"{BASE_URL}{endpoint}"
    print(f"Testing GET {url}...")
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=10) as resp:
        assert resp.status == 200, f"Status code was {resp.status}"
        data = json.loads(resp.read().decode('utf-8'))
        print(f"  -> SUCCESS ({resp.status}). Keys: {list(data.keys())}")
        return data

def test_analyze_endpoint():
    url = f"{BASE_URL}/api/analyze"
    print(f"\nTesting POST {url} with Road image...")
    
    # Read test image
    img_path = Path("dataset/road/test/images/pothole_1.jpg")
    assert img_path.exists(), f"Image {img_path} not found"
    with open(img_path, "rb") as f:
        img_bytes = f.read()

    boundary = "----InfraVisionBoundaryTest123456"
    body = io.BytesIO()

    # Field: infra_type
    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="infra_type"\r\n\r\nRoad\r\n')

    # Field: scenario_temp
    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="scenario_temp"\r\n\r\n34.5\r\n')

    # Field: evaluation_month
    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="evaluation_month"\r\n\r\nMay\r\n')

    # Field: enso_phase
    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="enso_phase"\r\n\r\nEl Ni\xc3\xb1o\r\n')

    # File: image
    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="image"; filename="pothole_1.jpg"\r\n')
    body.write(b'Content-Type: image/jpeg\r\n\r\n')
    body.write(img_bytes)
    body.write(b'\r\n')

    body.write(f"--{boundary}--\r\n".encode())
    payload = body.getvalue()

    req = urllib.request.Request(url, data=payload, method="POST")
    req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    req.add_header("Content-Length", str(len(payload)))

    with urllib.request.urlopen(req, timeout=30) as resp:
        assert resp.status == 200, f"Status code was {resp.status}"
        data = json.loads(resp.read().decode('utf-8'))
        print(f"  -> SUCCESS ({resp.status}).")
        print(f"     Score: {data['score']} / 100 ({data['score_label']})")
        print(f"     Detected: {data['detected_str']}, Max Conf: {data['max_confidence']}")
        print(f"     Anomaly: {data['anomaly']} °C ({data['anomaly_category']})")
        print(f"     Detections count: {data['num_detections']}")
        assert "annotated_image" in data and len(data["annotated_image"]) > 100
        assert "orig_image" in data and len(data["orig_image"]) > 100
        return data

if __name__ == "__main__":
    try:
        test_get_endpoint("/api/dashboard")
        test_get_endpoint("/api/environment")
        test_get_endpoint("/api/model-performance")
        test_analyze_endpoint()
        print("\nAll Stage A backend checks PASSED successfully!")
    except Exception as e:
        print(f"\nVerification FAILED: {e}")
        sys.exit(1)
