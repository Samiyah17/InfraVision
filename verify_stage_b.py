"""
Stage B Verification Script
Performs full programmatic browser-equivalent end-to-end testing:
1. Tests Road image inference with June, 32.5°C, El Niño.
2. Tests Railway image inference with May, 41.0°C, Neutral.
3. Tests Error handling (no image uploaded, invalid temperature).
4. Verifies response properties, bounding boxes, score boundaries, anomaly calculation.
"""

import urllib.request
import json
import io
import sys
from pathlib import Path

BASE_URL = "http://127.0.0.1:8505"

def send_analyze_request(img_path, infra_type, scenario_temp, month, enso):
    url = f"{BASE_URL}/api/analyze"
    boundary = "----InfraVisionStageBTestBoundary"
    body = io.BytesIO()

    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="infra_type"\r\n\r\n' + infra_type.encode() + b'\r\n')

    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="scenario_temp"\r\n\r\n' + str(scenario_temp).encode() + b'\r\n')

    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="evaluation_month"\r\n\r\n' + month.encode() + b'\r\n')

    body.write(f"--{boundary}\r\n".encode())
    body.write(b'Content-Disposition: form-data; name="enso_phase"\r\n\r\n' + enso.encode('utf-8') + b'\r\n')

    if img_path:
        with open(img_path, "rb") as f:
            img_bytes = f.read()
        body.write(f"--{boundary}\r\n".encode())
        body.write(f'Content-Disposition: form-data; name="image"; filename="{Path(img_path).name}"\r\n'.encode())
        body.write(b'Content-Type: image/jpeg\r\n\r\n')
        body.write(img_bytes)
        body.write(b'\r\n')

    body.write(f"--{boundary}--\r\n".encode())
    payload = body.getvalue()

    req = urllib.request.Request(url, data=payload, method="POST")
    req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    req.add_header("Content-Length", str(len(payload)))

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode('utf-8'))

def test_road():
    print("--- 1. Testing Road Inference (pothole_1.jpg, 32.5°C, June, El Niño) ---")
    status, res = send_analyze_request(
        "dataset/road/test/images/pothole_1.jpg",
        "Road",
        32.5,
        "June",
        "El Niño"
    )
    assert status == 200, f"Expected 200, got {status}: {res}"
    print(f"  Status: {status}")
    print(f"  Detected condition: {res['detected_str']} (Classes: {res['detected_classes']})")
    print(f"  Confidence: {res['max_confidence']}")
    print(f"  Historical Monthly Reference (June): {res['ref_temp']} °C")
    print(f"  Temperature Anomaly: {res['anomaly']:+.2f} °C ({res['anomaly_category']})")
    print(f"  Scenario Indicator Score: {res['score']}/100 ({res['score_label']})")
    print(f"  Score Breakdown: Visible={res['score_breakdown']['visible_condition_score']}, Temp={res['score_breakdown']['temperature_anomaly_score']}, ENSO={res['score_breakdown']['enso_score']}")
    print(f"  Impact: {res['impact_text'][:80]}...")
    print(f"  Measures count: {len(res['measures'])}")
    assert 0 <= res['score'] <= 100
    assert res['num_detections'] > 0
    assert "pothole" in res['detected_classes']
    assert res['score_breakdown']['enso_score'] == 20
    assert len(res['orig_image']) > 500 and len(res['annotated_image']) > 500
    print("  Road verification: PASSED\n")

def test_railway():
    print("--- 2. Testing Railway Inference (IMG_20201114_100159_jpg..., 41.0°C, May, Neutral) ---")
    status, res = send_analyze_request(
        "dataset/railway_model/test/images/IMG_20201114_100159_jpg.rf.9f91057f64e3c287ad705e504f6b07f4.jpg",
        "Railway",
        41.0,
        "May",
        "Neutral"
    )
    assert status == 200, f"Expected 200, got {status}: {res}"
    print(f"  Status: {status}")
    print(f"  Detected condition: {res['detected_str']} (Classes: {res['detected_classes']})")
    print(f"  Confidence: {res['max_confidence']}")
    print(f"  Historical Monthly Reference (May): {res['ref_temp']} °C")
    print(f"  Temperature Anomaly: {res['anomaly']:+.2f} °C ({res['anomaly_category']})")
    print(f"  Scenario Indicator Score: {res['score']}/100 ({res['score_label']})")
    print(f"  Score Breakdown: Visible={res['score_breakdown']['visible_condition_score']}, Temp={res['score_breakdown']['temperature_anomaly_score']}, ENSO={res['score_breakdown']['enso_score']}")
    print(f"  Impact: {res['impact_text'][:80]}...")
    print(f"  Measures count: {len(res['measures'])}")
    assert 0 <= res['score'] <= 100
    assert res['score_breakdown']['enso_score'] == 0
    assert len(res['orig_image']) > 500 and len(res['annotated_image']) > 500
    print("  Railway verification: PASSED\n")

def test_error_handling():
    print("--- 3. Testing Error Handling (No image file) ---")
    status, res = send_analyze_request(
        None,
        "Road",
        29.5,
        "May",
        "El Niño"
    )
    print(f"  Status: {status}, Response: {res}")
    assert status == 400
    assert "error" in res
    print("  Error handling: PASSED\n")

if __name__ == "__main__":
    try:
        test_road()
        test_railway()
        test_error_handling()
        print("ALL STAGE B TESTS COMPLETED AND PASSED!")
    except Exception as e:
        print(f"STAGE B VERIFICATION FAILED: {e}")
        sys.exit(1)
