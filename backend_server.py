"""
InfraVision Lightweight Backend Server
Integrates the exact Stitch UI with the trained YOLO models, environmental data,
and scenario stress assessment logic without altering models or external data.
"""

import sys
import os
import json
import base64
import tempfile
import mimetypes
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import pandas as pd
import cv2
import numpy as np

# Ensure root directory is on Python path
ROOT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT_DIR))

from ultralytics import YOLO
from environmental.scripts.environmental_data_api import (
    get_monthly_temperature,
    get_key_environmental_metrics,
    get_enso_summary,
    get_anomaly_summary,
    get_temperature_enso_combined
)

# Paths to models
ROAD_MODEL_PATH = ROOT_DIR / "runs" / "detect" / "results" / "road_yolov8n" / "weights" / "best.pt"
RAILWAY_MODEL_PATH = ROOT_DIR / "runs" / "detect" / "results" / "railway_yolov8n" / "weights" / "best.pt"

# Month list
MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

def parse_multipart(body: bytes, boundary: str):
    """Simple parser for multipart/form-data."""
    boundary_bytes = boundary.encode('utf-8')
    parts = body.split(b"--" + boundary_bytes)
    fields = {}
    files = {}

    for part in parts:
        if not part or part == b"--\r\n" or part == b"--":
            continue
        if b"\r\n\r\n" not in part:
            continue
        header_part, content_part = part.split(b"\r\n\r\n", 1)
        if content_part.endswith(b"\r\n"):
            content_part = content_part[:-2]

        headers_str = header_part.decode('utf-8', errors='ignore')
        disposition_line = None
        for line in headers_str.split("\r\n"):
            if line.lower().startswith("content-disposition:"):
                disposition_line = line
                break

        if not disposition_line:
            continue

        params = {}
        for item in disposition_line.split(";")[1:]:
            item = item.strip()
            if "=" in item:
                k, v = item.split("=", 1)
                params[k.strip().lower()] = v.strip().strip('"')

        field_name = params.get("name")
        filename = params.get("filename")

        if filename is not None:
            files[field_name] = {
                "filename": filename,
                "content": content_part
            }
        elif field_name:
            fields[field_name] = content_part.decode('utf-8', errors='ignore')

    return fields, files


def run_infrastructure_analysis(image_bytes: bytes, infra_type: str, scenario_temp: float, month_name: str, enso_phase: str):
    """
    Executes YOLO model prediction, ERA5-Land monthly anomaly calculation,
    and scenario stress score calculation.
    """
    # 1. Save temp image for YOLO inference
    suffix = ".jpg"
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(image_bytes)
            tmp_path = tmp.name

        # Model selection
        if infra_type == "Road":
            model_path = ROAD_MODEL_PATH
        else:
            model_path = RAILWAY_MODEL_PATH

        if not model_path.exists():
            raise FileNotFoundError(f"Model file not found: {model_path}")

        model = YOLO(str(model_path))
        results = model.predict(source=tmp_path, conf=0.25, device='cpu', verbose=False)
        result = results[0]

        # Annotated image to base64
        res_plotted = result.plot()  # BGR format numpy array
        _, buffer = cv2.imencode('.jpg', res_plotted)
        annotated_b64 = base64.b64encode(buffer).decode('utf-8')
        orig_b64 = base64.b64encode(image_bytes).decode('utf-8')

        # Detections extraction
        boxes = result.boxes
        num_detections = len(boxes)
        detections_list = []
        max_conf = 0.0

        for box in boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            if conf > max_conf:
                max_conf = conf

            if infra_type == "Road":
                class_names = {0: "crack", 1: "pothole"}
                cls_name = class_names.get(cls_id, f"Class {cls_id}")
            else:
                cls_name = model.names.get(cls_id, f"railway_class_{cls_id + 1}")

            detections_list.append({
                "class_id": cls_id,
                "class_name": cls_name,
                "confidence": round(conf, 4)
            })

        unique_detected = sorted(list(set(d["class_name"] for d in detections_list)))
        detected_str = ", ".join(unique_detected) if unique_detected else "no visible condition"

        # 2. Climate & Temperature Anomaly
        df_temp = get_monthly_temperature()
        df_temp['valid_time'] = pd.to_datetime(df_temp['valid_time'])
        if month_name not in MONTH_NAMES:
            month_name = "May"
        month_idx = MONTH_NAMES.index(month_name) + 1
        df_month = df_temp[df_temp['valid_time'].dt.month == month_idx]
        ref_temp = float(df_month['temperature_c'].mean())
        anomaly = scenario_temp - ref_temp

        if anomaly >= 1.0:
            cat = "Strong Positive Anomaly"
        elif anomaly >= 0.5:
            cat = "Positive Anomaly"
        elif anomaly > -0.5:
            cat = "Near Baseline"
        elif anomaly > -1.0:
            cat = "Negative Anomaly"
        else:
            cat = "Strong Negative Anomaly"

        # 3. Scenario Stress Score Calculation (0-100)
        vis_score = min(max_conf * 50, 50) if num_detections > 0 else 0
        temp_score = min(abs(anomaly) * 5, 30)

        if enso_phase == "El Niño":
            enso_score = 20
        elif enso_phase == "La Niña":
            enso_score = 10
        else:
            enso_score = 0

        total_score = int(vis_score + temp_score + enso_score)
        total_score = max(0, min(100, total_score))

        if total_score < 25:
            score_label = "Low Scenario Indicator Level 1"
            scale_segment = 0
        elif total_score < 50:
            score_label = "Moderate Scenario Indicator Level 2"
            scale_segment = 1
        elif total_score < 75:
            score_label = "Elevated Scenario Indicator Level 3"
            scale_segment = 2
        else:
            score_label = "High Scenario Indicator Level 4"
            scale_segment = 3

        # 4. Domain Effects Text
        if num_detections == 0:
            impact_text = "No visible structural condition was identified by the model. General environmental temperature variations apply to the asset baseline."
        elif infra_type == "Road":
            if "pothole" in unique_detected:
                if anomaly >= 0.5:
                    impact_text = "Elevated temperature may contribute to asphalt softening, thermal expansion, and increased susceptibility to further surface deformation, rutting or deterioration around existing damage."
                elif anomaly <= -0.5:
                    impact_text = "Temperature contraction and thermal movement can contribute to material stress and may worsen existing surface deterioration."
                else:
                    impact_text = "The scenario represents relatively small temperature deviation, so temperature-related stress is comparatively lower."
            else:  # crack or other
                if anomaly >= 0.5:
                    impact_text = "Temperature variation can contribute to thermal expansion and contraction of pavement materials and may influence further crack development depending on material and environmental conditions."
                elif anomaly <= -0.5:
                    impact_text = "Contraction and thermal movement may contribute to further crack deterioration."
                else:
                    impact_text = "The scenario represents relatively small temperature deviation."
        else:
            if anomaly >= 0.5:
                impact_text = "Railway components, particularly continuously welded rail, undergo thermal expansion and high temperatures can increase compressive thermal stress; under unfavorable conditions this can contribute to track deformation or buckling risk."
            elif anomaly <= -0.5:
                impact_text = "Rail contraction and increased tensile thermal stress during cooler periods."
            else:
                impact_text = "The temperature deviation from monthly baseline is relatively small."

        # 5. ENSO Context Text
        if enso_phase == "El Niño":
            enso_text = "El Niño provides broader climate context that may influence regional temperature and weather patterns. It is not treated as the direct cause of the detected infrastructure condition."
        elif enso_phase == "La Niña":
            enso_text = "La Niña represents the opposite ENSO phase and can influence regional climate patterns. It is not treated as the direct cause of the detected infrastructure condition."
        else:
            enso_text = "Neutral phase selected: Macro-environmental forcing from ENSO is not applied as an elevated thermal factor."

        # 6. Mitigation Measures
        if num_detections == 0:
            measures = [
                {"title": "Conduct routine infrastructure inspection", "desc": "Maintain standard scheduled visual inspection frequency along the corridor."},
                {"title": "Track seasonal thermal shifts", "desc": "Record ambient and surface temperatures during transition months."}
            ]
        elif infra_type == "Road":
            if "pothole" in unique_detected:
                measures = [
                    {"title": "Inspect and repair the existing pothole", "desc": "Prioritize repair of damaged pavement area using bituminous patching compounds."},
                    {"title": "Monitor surrounding pavement for rutting", "desc": "Check for localized deformation and aggregate ravelling under heavy axle traffic."},
                    {"title": "Apply appropriate pavement repair practices", "desc": "Use high-temperature-rated asphalt binder suitable for regional thermal extremes."},
                    {"title": "Continue monitoring under temperature variation", "desc": "Maintain inspection frequency during warm summer periods and pre-monsoon thermal cycles."}
                ]
            else:
                measures = [
                    {"title": "Inspect crack progression", "desc": "Inspect and monitor crack progression along wheel paths and high-shear pavement transitions."},
                    {"title": "Apply crack sealing or pavement repair", "desc": "Apply appropriate crack sealing using elastomer or polymeric crack sealant."},
                    {"title": "Monitor surrounding pavement deterioration", "desc": "Check for localized raveling, micro-cracking, or early-stage rutting under sustained heavy traffic."},
                    {"title": "Continue monitoring under temperature variation", "desc": "Maintain systematic visual inspection frequency during warm periods and post-monsoon thermal cycles."}
                ]
        else:  # Railway
            measures = [
                {"title": "Inspect track geometry and alignment", "desc": "Monitor track geometry, alignment, sleepers, fasteners, and rail joint conditions."},
                {"title": "Monitor thermal conditions during high temperatures", "desc": "Pay particular attention to continuously welded rail (CWR) neutral temperature and rail expansion."},
                {"title": "Apply railway thermal-stress maintenance protocols", "desc": "Follow standard civil railway procedures for destressing rails and inspecting rail anchors."},
                {"title": "Investigate abnormal deformation promptly", "desc": "Report and rectify any observed misalignment or track kick-out tendencies immediately."}
            ]

        return {
            "success": True,
            "infra_type": infra_type,
            "scenario_temp": scenario_temp,
            "evaluation_month": month_name,
            "enso_phase": enso_phase,
            "detected_classes": unique_detected,
            "detected_str": detected_str,
            "num_detections": num_detections,
            "max_confidence": round(max_conf, 4),
            "detections": detections_list,
            "ref_temp": round(ref_temp, 2),
            "anomaly": round(anomaly, 2),
            "anomaly_category": cat,
            "score": total_score,
            "score_label": score_label,
            "scale_segment": scale_segment,
            "score_breakdown": {
                "visible_condition_score": int(vis_score),
                "temperature_anomaly_score": int(temp_score),
                "enso_score": int(enso_score)
            },
            "impact_text": impact_text,
            "enso_text": enso_text,
            "measures": measures,
            "orig_image": f"data:image/jpeg;base64,{orig_b64}",
            "annotated_image": f"data:image/jpeg;base64,{annotated_b64}"
        }

    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except Exception:
                pass


class InfraVisionHandler(BaseHTTPRequestHandler):
    """HTTP Request Handler serving API and frontend static files."""

    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        # ── API: Dashboard ──
        if path == "/api/dashboard":
            data = {
                "total_test_images": 345,
                "road_test_images": 48,
                "railway_test_images": 297,
                "environmental_months": 60,
                "environmental_period": "2021 - 2025",
                "road_model": "YOLOv8n (20 epochs completed)",
                "railway_model": "YOLOv8n (7 epochs completed, interrupted)"
            }
            self.send_json(data)
            return

        # ── API: Environment ──
        if path == "/api/environment":
            try:
                metrics = get_key_environmental_metrics()
                enso_summary = get_enso_summary().to_dict(orient="records")
                anomaly_summary = get_anomaly_summary().to_dict(orient="records")
                data = {
                    "metrics": metrics,
                    "enso_summary": enso_summary,
                    "anomaly_summary": anomaly_summary,
                    "figures": [
                        {"title": "ERA5-Land Temperature Trend (2021-2025)", "url": "/environmental/results/figures/india_temperature_trend_2021_2025.png"},
                        {"title": "NOAA ONI Trend (2021-2025)", "url": "/environmental/results/figures/noaa_oni_trend_2021_2025.png"},
                        {"title": "Temperature Anomaly vs ONI Relationship", "url": "/environmental/results/figures/temperature_anomaly_vs_oni_2021_2025.png"}
                    ]
                }
                self.send_json(data)
            except Exception as e:
                self.send_json({"error": str(e)}, status=500)
            return

        # ── API: Model Performance ──
        if path == "/api/model-performance":
            data = {
                "road": {
                    "architecture": "YOLOv8n",
                    "status": "Completed (20 epochs)",
                    "classes": ["crack", "pothole"],
                    "test_images": 48,
                    "precision": 0.621,
                    "recall": 0.587,
                    "map50": 0.594,
                    "map50_95": 0.287
                },
                "railway": {
                    "architecture": "YOLOv8n",
                    "status": "Training interrupted at Epoch 8 (7 completed epochs)",
                    "classes_count": 9,
                    "classes_description": "9 generic railway classes (railway_class_1 to railway_class_9)",
                    "test_images": 297,
                    "precision": 0.353,
                    "recall": 0.401,
                    "map50": 0.327,
                    "map50_95": 0.148,
                    "limitation": "Training was interrupted after 7 completed epochs. Metrics reflect recovered best.pt weights from epoch 7."
                }
            }
            self.send_json(data)
            return

        # ── Serve Static Files ──
        if path == "/" or path == "/index.html":
            file_path = ROOT_DIR / "stitch" / "code.html"
        else:
            clean_path = path.lstrip("/")
            file_path = ROOT_DIR / clean_path

        if file_path.is_file() and file_path.exists():
            mime, _ = mimetypes.guess_type(str(file_path))
            if not mime:
                mime = "application/octet-stream"
            try:
                with open(file_path, "rb") as f:
                    content = f.read()
                self.send_response(200)
                self.send_header("Content-Type", mime)
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
            except Exception as e:
                self.send_json({"error": f"Failed to read file: {e}"}, status=500)
        else:
            self.send_json({"error": "Not Found", "path": path}, status=404)

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/analyze":
            content_type = self.headers.get("Content-Type", "")
            if not content_type.startswith("multipart/form-data"):
                self.send_json({"error": "Content-Type must be multipart/form-data"}, status=400)
                return

            boundary = None
            for part in content_type.split(";"):
                part = part.strip()
                if part.startswith("boundary="):
                    boundary = part.split("=", 1)[1].strip('"')
                    break

            if not boundary:
                self.send_json({"error": "No multipart boundary found"}, status=400)
                return

            try:
                content_length = int(self.headers.get("Content-Length", 0))
                body = self.rfile.read(content_length)
                fields, files = parse_multipart(body, boundary)

                image_file = files.get("image")
                if not image_file or not image_file["content"]:
                    self.send_json({"error": "No infrastructure image provided in upload"}, status=400)
                    return

                infra_type = fields.get("infra_type", "Road")
                if infra_type not in ["Road", "Railway"]:
                    infra_type = "Road"

                try:
                    scenario_temp = float(fields.get("scenario_temp", 29.5))
                except (ValueError, TypeError):
                    scenario_temp = 29.5

                month_name = fields.get("evaluation_month", "May")
                enso_phase = fields.get("enso_phase", "El Niño")

                result = run_infrastructure_analysis(
                    image_bytes=image_file["content"],
                    infra_type=infra_type,
                    scenario_temp=scenario_temp,
                    month_name=month_name,
                    enso_phase=enso_phase
                )
                self.send_json(result)

            except Exception as e:
                self.send_json({"error": f"Analysis failed: {str(e)}"}, status=500)
            return

        self.send_json({"error": "Not Found"}, status=404)

    def send_json(self, data: dict, status: int = 200):
        body = json.dumps(data, indent=2).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_server(port=8501):
    server_address = ('127.0.0.1', port)
    httpd = HTTPServer(server_address, InfraVisionHandler)
    print(f"InfraVision Server running at http://127.0.0.1:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.server_close()


if __name__ == "__main__":
    port = 8505
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    run_server(port)
