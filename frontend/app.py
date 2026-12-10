import streamlit as st
import sys
from pathlib import Path

# Add project root to path to import environmental scripts
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from environmental.scripts.environmental_data_api import (
    get_key_environmental_metrics,
    get_enso_summary,
    get_anomaly_summary,
    get_monthly_temperature
)

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="InfraVision | AI Infrastructure Assessment",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# STITCH DESIGN SYSTEM CSS
# -----------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* ── Base Surface ── */
    .stApp {
        background-color: #15111f !important;
        color: #e7dff3;
        font-family: 'Inter', 'Segoe UI', sans-serif;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background-color: #2c2836 !important;
        border-right: 1px solid rgba(72,69,78,0.4);
    }
    [data-testid="stSidebar"] * {
        color: #cac4cf !important;
    }
    [data-testid="stSidebar"] .stRadio label[data-checked="true"],
    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label[aria-checked="true"] {
        background-color: #afa3d9 !important;
        color: #423866 !important;
        border-radius: 8px;
        font-weight: 600;
    }

    /* ── Header ── */
    header[data-testid="stHeader"] {
        background-color: rgba(21,17,31,0.9) !important;
        backdrop-filter: blur(12px);
        border-bottom: 1px solid rgba(72,69,78,0.3);
    }

    /* ── Cards ── */
    .iv-card {
        background: #211d2b;
        border: 1px solid rgba(72,69,78,0.6);
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .iv-card-high {
        background: #2c2836;
        border: 1px solid rgba(72,69,78,0.4);
        border-radius: 8px;
        padding: 16px;
    }

    /* ── Section Headers ── */
    .iv-section-header {
        display: flex;
        align-items: center;
        gap: 10px;
        padding-bottom: 12px;
        border-bottom: 1px solid rgba(72,69,78,0.4);
        margin-bottom: 20px;
    }
    .iv-section-title {
        font-size: 16px;
        font-weight: 600;
        color: #e7dff3;
        letter-spacing: -0.01em;
    }

    /* ── Metric Cards ── */
    .iv-metric {
        background: #211d2b;
        border: 1px solid rgba(72,69,78,0.6);
        border-radius: 12px;
        padding: 16px;
        text-align: left;
    }
    .iv-metric-label {
        font-size: 10px;
        font-weight: 600;
        color: #cac4cf;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 6px;
    }
    .iv-metric-value {
        font-size: 28px;
        font-weight: 600;
        color: #e7dff3;
        letter-spacing: -0.02em;
        line-height: 1.1;
    }
    .iv-metric-sub {
        font-size: 12px;
        color: #938f99;
        margin-top: 4px;
    }
    .iv-metric-footer {
        font-size: 11px;
        color: #cac4cf;
        padding-top: 8px;
        margin-top: 8px;
        border-top: 1px solid rgba(72,69,78,0.3);
    }

    /* ── Color Accents ── */
    .iv-primary { color: #ccbff7; }
    .iv-secondary { color: #98d1c9; }
    .iv-tertiary { color: #f8b7a8; }

    .iv-badge-primary {
        background: rgba(204,191,247,0.15);
        border: 1px solid rgba(204,191,247,0.3);
        color: #ccbff7;
        padding: 2px 10px;
        border-radius: 9999px;
        font-size: 11px;
        font-weight: 600;
        display: inline-block;
    }
    .iv-badge-secondary {
        background: rgba(152,209,201,0.15);
        border: 1px solid rgba(152,209,201,0.3);
        color: #98d1c9;
        padding: 2px 10px;
        border-radius: 9999px;
        font-size: 11px;
        font-weight: 600;
        display: inline-block;
    }
    .iv-badge-tertiary {
        background: rgba(248,183,168,0.2);
        border: 1px solid rgba(248,183,168,0.4);
        color: #f8b7a8;
        padding: 2px 10px;
        border-radius: 9999px;
        font-size: 11px;
        font-weight: 600;
        display: inline-block;
    }

    /* ── Score Display ── */
    .iv-score-big {
        font-size: 48px;
        font-weight: 700;
        letter-spacing: -0.025em;
        line-height: 1;
    }
    .iv-score-suffix {
        font-size: 20px;
        font-weight: 400;
        color: #cac4cf;
    }

    /* ── Scale Bar ── */
    .iv-scale-bar {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 6px;
        height: 28px;
    }
    .iv-scale-segment {
        background: #373241;
        border: 1px solid rgba(72,69,78,0.4);
        border-radius: 4px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 10px;
        font-weight: 500;
        color: #cac4cf;
    }
    .iv-scale-active {
        background: #f8b7a8;
        color: #4d251b;
        font-weight: 600;
    }

    /* ── Info Banner ── */
    .iv-info-banner {
        background: rgba(152,209,201,0.1);
        border: 1px solid rgba(152,209,201,0.3);
        border-radius: 8px;
        padding: 12px 16px;
        font-size: 12px;
        color: #cac4cf;
        line-height: 1.5;
    }
    .iv-warn-banner {
        background: rgba(248,183,168,0.08);
        border: 1px solid rgba(248,183,168,0.25);
        border-radius: 8px;
        padding: 12px 16px;
        font-size: 12px;
        color: #cac4cf;
        line-height: 1.5;
    }
    .iv-note-banner {
        background: #100c19;
        border: 1px solid rgba(72,69,78,0.4);
        border-radius: 8px;
        padding: 12px 16px;
        font-size: 12px;
        color: #cac4cf;
        line-height: 1.5;
    }

    /* ── Checklist Item ── */
    .iv-checklist {
        background: #2c2836;
        border: 1px solid rgba(72,69,78,0.4);
        border-radius: 8px;
        padding: 14px;
        display: flex;
        align-items: flex-start;
        gap: 12px;
    }
    .iv-check-icon {
        width: 28px; height: 28px;
        border-radius: 50%;
        background: rgba(152,209,201,0.15);
        border: 1px solid rgba(152,209,201,0.4);
        display: flex;
        align-items: center;
        justify-content: center;
        color: #98d1c9;
        font-size: 14px;
        flex-shrink: 0;
    }
    .iv-check-title {
        font-size: 14px;
        font-weight: 500;
        color: #e7dff3;
        margin-bottom: 2px;
    }
    .iv-check-desc {
        font-size: 12px;
        color: #cac4cf;
        line-height: 1.4;
    }

    /* ── Hero ── */
    .iv-hero {
        text-align: center;
        padding: 40px 24px;
    }
    .iv-hero-title {
        font-size: 36px;
        font-weight: 600;
        color: #e7dff3;
        letter-spacing: -0.025em;
        margin-bottom: 4px;
    }
    .iv-hero-sub {
        font-size: 16px;
        color: #cac4cf;
    }

    /* ── Disclaimer Cards ── */
    .iv-disclaimer {
        background: #211d2b;
        border: 1px solid rgba(72,69,78,0.5);
        border-radius: 12px;
        padding: 16px;
    }
    .iv-disclaimer-title {
        font-size: 10px;
        font-weight: 600;
        color: #e7dff3;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 6px;
    }
    .iv-disclaimer-text {
        font-size: 12px;
        color: #cac4cf;
        line-height: 1.5;
    }

    /* ── Streamlit overrides ── */
    .stAlert {
        background-color: #211d2b !important;
        border: 1px solid rgba(72,69,78,0.5) !important;
        color: #cac4cf !important;
    }
    .stDataFrame {
        border-radius: 8px;
        overflow: hidden;
        border: 1px solid rgba(72,69,78,0.5);
    }
    div[data-testid="stMetric"] {
        background: #2c2836;
        border: 1px solid rgba(72,69,78,0.4);
        border-radius: 8px;
        padding: 12px;
    }
    div[data-testid="stMetric"] label {
        color: #cac4cf !important;
        font-size: 11px !important;
        text-transform: uppercase;
        letter-spacing: 0.02em;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #e7dff3 !important;
    }
    .stProgress > div > div {
        background-color: rgba(72,69,78,0.3) !important;
    }
    .stProgress > div > div > div {
        background-color: #ccbff7 !important;
    }
    button[kind="primary"], .stButton > button[kind="primary"] {
        background-color: #ccbff7 !important;
        color: #332957 !important;
        border: none !important;
        font-weight: 600 !important;
    }
    .stFileUploader {
        border-color: rgba(72,69,78,0.5) !important;
    }
    .stSelectbox > div > div, .stNumberInput > div > div > input {
        background-color: #2c2836 !important;
        color: #e7dff3 !important;
        border-color: rgba(72,69,78,0.5) !important;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.markdown("## InfraVision")
    st.caption("AI-Based Infrastructure Stress Assessment")
    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Infrastructure Assessment",
            "Environmental Analysis",
            "Model Performance"
        ]
    )

    st.divider()
    st.markdown("""
    <div style="background: #211d2b; border: 1px solid rgba(72,69,78,0.5); border-radius: 8px; padding: 8px 12px; font-size: 10px; color: #cac4cf; text-transform: uppercase; letter-spacing: 0.04em; text-align: center;">
        Computer Vision + Climate Context
    </div>
    """, unsafe_allow_html=True)

# =============================================================================
# DASHBOARD
# =============================================================================
if page == "Dashboard":

    st.markdown("""
    <div class="iv-hero">
        <div class="iv-hero-title">InfraVision</div>
        <div class="iv-hero-sub" style="font-size: 20px; font-weight: 500; color: #ccbff7;">AI-Based Infrastructure Stress Assessment</div>
        <div class="iv-hero-sub" style="margin-top: 8px;">
            Computer vision and climate-context analysis for road and railway infrastructure.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Metric cards
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("""
        <div class="iv-metric">
            <div class="iv-metric-label">Total Test Images</div>
            <div class="iv-metric-value iv-primary">345</div>
            <div class="iv-metric-sub">Road + Railway combined</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="iv-metric">
            <div class="iv-metric-label">Road Test Images</div>
            <div class="iv-metric-value iv-secondary">48</div>
            <div class="iv-metric-sub">Crack &amp; Pothole classes</div>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="iv-metric">
            <div class="iv-metric-label">Railway Test Images</div>
            <div class="iv-metric-value iv-secondary">297</div>
            <div class="iv-metric-sub">9 generic railway classes</div>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown("""
        <div class="iv-metric">
            <div class="iv-metric-label">Environmental Months</div>
            <div class="iv-metric-value iv-tertiary">60</div>
            <div class="iv-metric-sub">ERA5-Land 2021–2025</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Workflow card
    st.markdown("""
    <div class="iv-card">
        <div class="iv-section-header">
            <span class="iv-section-title">Analysis Workflow</span>
        </div>
        <div style="display: flex; flex-wrap: wrap; gap: 8px; align-items: center; font-size: 13px; color: #cac4cf;">
            <span class="iv-badge-primary">Image Upload</span>
            <span style="color: #938f99;">→</span>
            <span class="iv-badge-primary">YOLO Detection</span>
            <span style="color: #938f99;">→</span>
            <span class="iv-badge-tertiary">Temperature Analysis</span>
            <span style="color: #938f99;">→</span>
            <span class="iv-badge-secondary">ENSO Context</span>
            <span style="color: #938f99;">→</span>
            <span class="iv-badge-tertiary">Stress Assessment</span>
            <span style="color: #938f99;">→</span>
            <span class="iv-badge-secondary">Mitigation</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# =============================================================================
# INFRASTRUCTURE ASSESSMENT
# =============================================================================
elif page == "Infrastructure Assessment":

    st.markdown("""
    <div style="margin-bottom: 4px;">
        <span style="font-size: 20px; font-weight: 600; color: #e7dff3;">Integrated Infrastructure Assessment</span>
        <span class="iv-badge-primary" style="margin-left: 10px;">Computer Vision based Infrastructure Stress Assessment (Railways/Roads) during El Niño Temperature Variations using YOLO</span>
    </div>
    <p style="font-size: 14px; color: #cac4cf; margin-bottom: 20px;">Analyze visible infrastructure conditions together with temperature variation and ENSO context.</p>
    """, unsafe_allow_html=True)

    # --- Inspection & Scenario Parameters ---
    st.markdown("""
    <div class="iv-card" style="margin-bottom: 20px;">
        <div class="iv-section-header">
            <span class="iv-section-title">Inspection &amp; Scenario Parameters</span>
            <span style="margin-left: auto; font-size: 11px; color: #938f99;">Pipeline Input Config</span>
        </div>
    """, unsafe_allow_html=True)

    col_left, col_right = st.columns([7, 5])

    with col_left:
        infra_type = st.radio("Infrastructure Type", ["Road", "Railway"], horizontal=True)

        c_month, c_temp = st.columns(2)
        with c_month:
            months = ["January", "February", "March", "April", "May", "June",
                       "July", "August", "September", "October", "November", "December"]
            month_input = st.selectbox("Evaluation Month", months, key="int_month")
        with c_temp:
            temp_input = st.number_input("Scenario Air Temperature (°C)", value=29.5, step=0.5, key="int_temp")

        enso_phase = st.radio("ENSO Phase", ["El Niño", "Neutral", "La Niña"], horizontal=True, key="int_enso")

        st.markdown("""
        <div class="iv-info-banner" style="margin-top: 10px;">
            No latitude or longitude coordinates required. Context is evaluated against India-region historical monthly temperature baseline (2021–2025).
        </div>
        """, unsafe_allow_html=True)

    with col_right:
        uploaded = st.file_uploader("Upload Infrastructure Image", type=["jpg", "jpeg", "png"],
                                    help="Supported formats: JPG, PNG")
        run_btn = st.button("Analyze Infrastructure", type="primary", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # --- Analysis Execution ---
    if run_btn and uploaded:
        import tempfile
        import os
        import pandas as pd
        from ultralytics import YOLO

        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
            tmp_file.write(uploaded.getvalue())
            tmp_path = tmp_file.name

        with st.spinner("Analyzing Image & Environment..."):
            try:
                # ── STEP 1: YOLO DETECTION ──
                if infra_type == "Road":
                    model_path = str(Path(__file__).resolve().parent.parent / "runs" / "detect" / "results" / "road_yolov8n" / "weights" / "best.pt")
                else:
                    model_path = str(Path(__file__).resolve().parent.parent / "runs" / "detect" / "results" / "railway_yolov8n" / "weights" / "best.pt")

                model = YOLO(model_path)
                results = model.predict(source=tmp_path, conf=0.25, device='cpu')
                result = results[0]
                res_plotted = result.plot()[:, :, ::-1]

                boxes = result.boxes
                num_detections = len(boxes)
                detected_classes = []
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
                    detected_classes.append(cls_name)

                detected_str = ", ".join(set(detected_classes)) if detected_classes else "no visible condition"

                # ── STEP 2: CLIMATE ──
                df_temp = get_monthly_temperature()
                df_temp['valid_time'] = pd.to_datetime(df_temp['valid_time'])
                month_idx = months.index(month_input) + 1
                df_month = df_temp[df_temp['valid_time'].dt.month == month_idx]
                ref_temp = df_month['temperature_c'].mean()
                std_dev = df_month['temperature_c'].std()
                anomaly = temp_input - ref_temp

                if anomaly >= 1.0: cat = "Strong positive anomaly"
                elif anomaly >= 0.5: cat = "Positive anomaly"
                elif anomaly > -0.5: cat = "Near baseline"
                elif anomaly > -1.0: cat = "Negative anomaly"
                else: cat = "Strong negative anomaly"

                # ── STEP 3: STRESS SCORE ──
                vis_score = min(max_conf * 50, 50) if num_detections > 0 else 0
                temp_score = min(abs(anomaly) * 5, 30)
                if enso_phase == "El Niño": enso_score = 20
                elif enso_phase == "La Niña": enso_score = 10
                else: enso_score = 0
                total_score = int(vis_score + temp_score + enso_score)
                if total_score > 100: total_score = 100

                if total_score < 25: score_label = "Low Scenario Indicator"
                elif total_score < 50: score_label = "Moderate Scenario Indicator"
                elif total_score < 75: score_label = "Elevated Scenario Indicator"
                else: score_label = "High Scenario Indicator"

                # Determine which scale segment is active (0-based: 0=Low, 1=Mod, 2=Elev, 3=High)
                if total_score < 25: active_seg = 0
                elif total_score < 50: active_seg = 1
                elif total_score < 75: active_seg = 2
                else: active_seg = 3

                # ══════════════════════════════════════════════
                # SECTION 2: Summary Metric Cards
                # ══════════════════════════════════════════════
                mc1, mc2, mc3, mc4 = st.columns(4)
                with mc1:
                    st.markdown(f"""
                    <div class="iv-metric">
                        <div class="iv-metric-label">Infrastructure Type</div>
                        <div class="iv-metric-value">{infra_type}</div>
                        <div class="iv-metric-sub">{'Flexible Bituminous Surface' if infra_type == 'Road' else 'Railway Track Components'}</div>
                        <div class="iv-metric-footer">{infra_type} Analysis</div>
                    </div>
                    """, unsafe_allow_html=True)
                with mc2:
                    st.markdown(f"""
                    <div class="iv-metric">
                        <div class="iv-metric-label">Detected Condition</div>
                        <div class="iv-metric-value">{detected_str.capitalize() if num_detections > 0 else 'None'}</div>
                        <div class="iv-metric-sub">{'YOLO Detection' if num_detections > 0 else 'No condition detected'}</div>
                        <div class="iv-metric-footer">{'Confidence: ' + f'{max_conf:.0%} ({max_conf:.2f})' if num_detections > 0 else 'Below threshold'}</div>
                    </div>
                    """, unsafe_allow_html=True)
                with mc3:
                    st.markdown(f"""
                    <div class="iv-metric">
                        <div class="iv-metric-label">Temperature Anomaly</div>
                        <div class="iv-metric-value iv-tertiary">{anomaly:+.2f} °C</div>
                        <div class="iv-metric-sub">{month_input} thermal departure</div>
                        <div class="iv-metric-footer"><span class="iv-badge-tertiary">{cat}</span></div>
                    </div>
                    """, unsafe_allow_html=True)
                with mc4:
                    st.markdown(f"""
                    <div class="iv-metric">
                        <div class="iv-metric-label">Stress Assessment</div>
                        <div style="display: flex; align-items: baseline; gap: 4px;">
                            <span class="iv-score-big iv-tertiary">{total_score}</span>
                            <span class="iv-score-suffix">/ 100</span>
                        </div>
                        <div class="iv-metric-sub">Project-defined scenario indicator</div>
                        <div class="iv-metric-footer"><span class="iv-badge-tertiary">{score_label}</span></div>
                    </div>
                    """, unsafe_allow_html=True)

                # ══════════════════════════════════════════════
                # SECTION 3: Computer Vision Visual Detection
                # ══════════════════════════════════════════════
                st.markdown("""
                <div class="iv-card" style="margin-top: 20px;">
                    <div class="iv-section-header">
                        <span class="iv-section-title">Computer Vision Visual Detection</span>
                        <span style="margin-left: auto; font-size: 11px; color: #938f99;">YOLOv8n Inference</span>
                    </div>
                """, unsafe_allow_html=True)

                img1, img2 = st.columns(2)
                with img1:
                    st.markdown('<p style="font-size:10px; text-transform:uppercase; letter-spacing:0.04em; color:#cac4cf; font-weight:600;">Input Image</p>', unsafe_allow_html=True)
                    st.image(uploaded, use_container_width=True)
                with img2:
                    st.markdown('<p style="font-size:10px; text-transform:uppercase; letter-spacing:0.04em; color:#cac4cf; font-weight:600;">YOLO Detection Result</p>', unsafe_allow_html=True)
                    st.image(res_plotted, use_container_width=True)

                # Detection metrics bar
                det1, det2, det3 = st.columns(3)
                with det1:
                    st.markdown(f"""
                    <div class="iv-card-high">
                        <div class="iv-metric-label">Detected Condition</div>
                        <div style="font-size:14px; font-weight:600; color:#e7dff3;">{detected_str.capitalize() if num_detections > 0 else 'None detected'}</div>
                    </div>
                    """, unsafe_allow_html=True)
                with det2:
                    st.markdown(f"""
                    <div class="iv-card-high">
                        <div class="iv-metric-label">Confidence Score</div>
                        <div style="font-size:14px; font-weight:600; color:#98d1c9;">{f'{max_conf:.0%} ({max_conf:.2f})' if num_detections > 0 else 'N/A'}</div>
                    </div>
                    """, unsafe_allow_html=True)
                with det3:
                    st.markdown(f"""
                    <div class="iv-card-high">
                        <div class="iv-metric-label">Number of Detections</div>
                        <div style="font-size:14px; font-weight:600; color:#ccbff7;">{num_detections} {'Feature' if num_detections == 1 else 'Features'}</div>
                    </div>
                    """, unsafe_allow_html=True)

                if num_detections > 0:
                    for i, box in enumerate(boxes):
                        cls_id = int(box.cls[0])
                        conf = float(box.conf[0])
                        if infra_type == "Road":
                            cls_name = {0: "crack", 1: "pothole"}.get(cls_id, f"Class {cls_id}")
                        else:
                            cls_name = model.names.get(cls_id, f"railway_class_{cls_id + 1}")
                        st.success(f"Detection {i+1}: **{cls_name}** (Confidence: {conf:.2f})")
                else:
                    st.info("No visible condition was detected by the current model.")

                st.markdown("</div>", unsafe_allow_html=True)

                # ══════════════════════════════════════════════
                # SECTION 4: Environmental Condition
                # ══════════════════════════════════════════════
                st.markdown(f"""
                <div class="iv-card" style="margin-top: 20px;">
                    <div class="iv-section-header">
                        <span class="iv-section-title">Environmental Condition</span>
                        <span style="margin-left: auto;"><span class="iv-badge-tertiary">{cat}</span></span>
                    </div>
                    <p style="font-size: 12px; color: #cac4cf; margin-bottom: 16px;">Evaluation against India-region historical monthly reference baseline (2021–2025)</p>
                """, unsafe_allow_html=True)

                ec1, ec2, ec3, ec4 = st.columns(4)
                with ec1:
                    st.markdown(f"""
                    <div class="iv-card-high">
                        <div class="iv-metric-label">Scenario Air Temperature</div>
                        <div style="font-size:20px; font-weight:600; color:#e7dff3;">{temp_input:.2f} °C</div>
                        <div class="iv-metric-sub">Ambient atmospheric input</div>
                    </div>
                    """, unsafe_allow_html=True)
                with ec2:
                    st.markdown(f"""
                    <div class="iv-card-high">
                        <div class="iv-metric-label">Historical Monthly Reference</div>
                        <div style="font-size:20px; font-weight:600; color:#e7dff3;">{ref_temp:.2f} °C</div>
                        <div class="iv-metric-sub">India {month_input} baseline 2021–2025</div>
                    </div>
                    """, unsafe_allow_html=True)
                with ec3:
                    st.markdown(f"""
                    <div class="iv-card-high">
                        <div class="iv-metric-label">Temperature Anomaly</div>
                        <div style="font-size:20px; font-weight:600; color:#f8b7a8;">{anomaly:+.2f} °C</div>
                        <div class="iv-metric-sub">{'Positive' if anomaly > 0 else 'Negative' if anomaly < 0 else 'Neutral'} thermal departure</div>
                    </div>
                    """, unsafe_allow_html=True)
                with ec4:
                    st.markdown(f"""
                    <div class="iv-card-high">
                        <div class="iv-metric-label">Anomaly Category</div>
                        <div style="margin-top: 6px;"><span class="iv-badge-tertiary" style="font-size: 12px;">{cat}</span></div>
                    </div>
                    """, unsafe_allow_html=True)

                # Formula banner
                st.markdown(f"""
                <div class="iv-note-banner" style="margin-top: 12px;">
                    <strong style="color: #e7dff3;">Evaluation Formula:</strong>
                    <code style="background: #2c2836; padding: 2px 8px; border-radius: 4px; color: #e7dff3; font-size: 12px;">
                    Scenario Air Temp ({temp_input:.2f}°C) − Historical Reference ({ref_temp:.2f}°C) = Temperature Anomaly ({anomaly:+.2f}°C)
                    </code>
                </div>
                """, unsafe_allow_html=True)

                # Comparative bar
                max_temp_scale = max(temp_input, ref_temp, 40)
                ref_pct = (ref_temp / max_temp_scale) * 100
                scen_pct = (temp_input / max_temp_scale) * 100
                delta_pct = max(scen_pct - ref_pct, 0)

                st.markdown(f"""
                <div class="iv-card-high" style="margin-top: 12px;">
                    <div style="display: flex; justify-content: space-between; font-size: 11px; text-transform: uppercase; letter-spacing: 0.02em; color: #cac4cf; font-weight: 600; margin-bottom: 8px;">
                        <span>Comparative Thermal Departure ({month_input})</span>
                        <span style="font-weight: 400;">Unit: Degrees Celsius (°C)</span>
                    </div>
                    <div style="margin-bottom: 6px;">
                        <div style="display: flex; justify-content: space-between; font-size: 11px; color: #cac4cf; margin-bottom: 3px;">
                            <span>Historical Monthly Reference (2021–2025 Baseline)</span>
                            <span style="color: #e7dff3;">{ref_temp:.2f} °C</span>
                        </div>
                        <div style="width: 100%; height: 14px; border-radius: 4px; background: #100c19; overflow: hidden;">
                            <div style="height: 100%; width: {ref_pct:.0f}%; background: #938f99; border-radius: 4px;"></div>
                        </div>
                    </div>
                    <div>
                        <div style="display: flex; justify-content: space-between; font-size: 11px; color: #e7dff3; margin-bottom: 3px;">
                            <span>Scenario Air Temperature</span>
                            <span style="color: #f8b7a8; font-weight: 600;">{temp_input:.2f} °C ({anomaly:+.2f} °C Delta)</span>
                        </div>
                        <div style="width: 100%; height: 14px; border-radius: 4px; background: #100c19; overflow: hidden; display: flex;">
                            <div style="height: 100%; width: {ref_pct:.0f}%; background: #938f99; border-radius: 4px 0 0 4px;"></div>
                            <div style="height: 100%; width: {delta_pct:.0f}%; background: #f8b7a8; border-radius: 0 4px 4px 0;"></div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("""
                <div style="font-size: 12px; color: #938f99; margin-top: 6px; padding-left: 4px;">
                    Scenario air temperature is ambient atmospheric reference and does not imply direct physical road surface or rail temperature.
                </div>
                """, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

                # ══════════════════════════════════════════════
                # SECTION 5: Scenario Stress Assessment
                # ══════════════════════════════════════════════
                scale_labels = ["0–24 Low", "25–49 Moderate", "50–74 Elevated", f"75–100 High ({total_score})" if active_seg == 3 else "75–100 High"]
                scale_html_parts = []
                for i, lbl in enumerate(scale_labels):
                    if i == active_seg:
                        scale_html_parts.append(f'<div class="iv-scale-segment iv-scale-active" style="border-radius: {"4px 0 0 4px" if i == 0 else "0 4px 4px 0" if i == 3 else "0"};">{lbl}</div>')
                    else:
                        scale_html_parts.append(f'<div class="iv-scale-segment" style="border-radius: {"4px 0 0 4px" if i == 0 else "0 4px 4px 0" if i == 3 else "0"};">{lbl}</div>')

                st.markdown(f"""
                <div class="iv-card" style="margin-top: 20px;">
                    <div class="iv-section-header">
                        <span class="iv-section-title">Scenario Stress Assessment</span>
                        <span style="margin-left: auto;"><span class="iv-badge-tertiary">Score: {total_score} / 100</span></span>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 2fr; gap: 24px;">
                        <div class="iv-card-high" style="text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 24px;">
                            <div class="iv-metric-label">Scenario Indicator Score</div>
                            <div class="iv-score-big iv-tertiary" style="margin: 8px 0;">{total_score}<span class="iv-score-suffix"> / 100</span></div>
                            <div class="iv-badge-tertiary" style="margin-bottom: 6px;">{score_label}</div>
                            <div class="iv-metric-sub">Project-defined scenario scoring</div>
                        </div>
                        <div style="display: flex; flex-direction: column; justify-content: space-between; gap: 12px;">
                            <div>
                                <div style="display: flex; justify-content: space-between; font-size: 10px; color: #cac4cf; margin-bottom: 4px;">
                                    <span>Assessment Scale Ranges</span>
                                    <span style="color: #f8b7a8; font-weight: 600;">Current Value: {total_score}</span>
                                </div>
                                <div class="iv-scale-bar">{''.join(scale_html_parts)}</div>
                            </div>
                            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px;">
                                <div class="iv-card-high" style="padding: 10px;">
                                    <div class="iv-metric-label">Visible Condition</div>
                                    <div style="font-size:13px; font-weight:600; color:#ccbff7;">{detected_str.capitalize() if num_detections > 0 else 'None'}</div>
                                    <div style="font-size:11px; color:#938f99;">Score: {int(vis_score)} / 50</div>
                                </div>
                                <div class="iv-card-high" style="padding: 10px;">
                                    <div class="iv-metric-label">Temperature Anomaly</div>
                                    <div style="font-size:13px; font-weight:600; color:#f8b7a8;">{anomaly:+.2f} °C</div>
                                    <div style="font-size:11px; color:#938f99;">Score: {int(temp_score)} / 30</div>
                                </div>
                                <div class="iv-card-high" style="padding: 10px;">
                                    <div class="iv-metric-label">ENSO Context</div>
                                    <div style="font-size:13px; font-weight:600; color:#98d1c9;">{enso_phase}</div>
                                    <div style="font-size:11px; color:#938f99;">Score: {int(enso_score)} / 20</div>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="iv-note-banner" style="margin-top: 16px;">
                        <strong style="color: #e7dff3;">Methodological Note:</strong> This is a project-defined scenario indicator combining visible-condition evidence, temperature anomaly and ENSO context. It is not a measured physical stress value or failure probability.
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # ══════════════════════════════════════════════
                # SECTION 6: Potential Effects & ENSO Context
                # ══════════════════════════════════════════════
                # Build impact text
                impact_text = "No specific condition was detected. General thermal variation applies to the infrastructure."
                if num_detections > 0:
                    if infra_type == "Road":
                        if "pothole" in detected_classes:
                            if anomaly >= 0.5:
                                impact_text = "Elevated temperature may contribute to asphalt softening, thermal expansion, and increased susceptibility to further surface deformation, rutting or deterioration around existing damage."
                            elif anomaly <= -0.5:
                                impact_text = "Temperature contraction and thermal movement can contribute to material stress and may worsen existing surface deterioration."
                            else:
                                impact_text = "The scenario represents relatively small temperature deviation, so temperature-related stress is comparatively lower."
                        elif "crack" in detected_classes:
                            if anomaly >= 0.5:
                                impact_text = "Temperature variation can contribute to thermal expansion and contraction of pavement materials and may influence further crack development depending on material and environmental conditions."
                            elif anomaly <= -0.5:
                                impact_text = "Contraction and thermal movement may contribute to further crack deterioration."
                            else:
                                impact_text = "The scenario represents relatively small temperature deviation."
                    else:
                        if anomaly >= 0.5:
                            impact_text = "Railway components, particularly continuously welded rail, undergo thermal expansion and high temperatures can increase compressive thermal stress; under unfavorable conditions this can contribute to track deformation/buckling risk."
                        elif anomaly <= -0.5:
                            impact_text = "Rail contraction and increased tensile thermal stress."
                        else:
                            impact_text = "The temperature deviation is relatively small."

                # ENSO text
                if enso_phase == "El Niño":
                    enso_text = "El Niño provides broader climate context that may influence regional temperature and weather patterns. It is not treated as the direct cause of the detected infrastructure condition."
                    enso_badge = "El Niño"
                elif enso_phase == "La Niña":
                    enso_text = "La Niña represents the opposite ENSO phase and can influence regional climate patterns. It is not treated as the direct cause of the detected infrastructure condition."
                    enso_badge = "La Niña"
                else:
                    enso_text = "No El Niño/La Niña phase is being applied as contextual forcing."
                    enso_badge = "Neutral"

                eff_col, enso_col = st.columns(2)

                with eff_col:
                    st.markdown(f"""
                    <div class="iv-card" style="height: 100%;">
                        <div class="iv-section-header">
                            <span class="iv-section-title">Potential Effects on This Infrastructure</span>
                        </div>
                        <div class="iv-card-high" style="border-left: 2px solid #ccbff7; margin-bottom: 12px;">
                            <div style="font-size: 10px; text-transform: uppercase; letter-spacing: 0.04em; color: #ccbff7; font-weight: 600; margin-bottom: 4px;">
                                {infra_type} — {detected_str.capitalize()} {'(Active Detected Condition)' if num_detections > 0 else ''}
                            </div>
                            <p style="font-size: 12px; color: #e7dff3; line-height: 1.5;">{impact_text}</p>
                        </div>
                        <div style="font-size: 12px; color: #938f99; padding-top: 8px; border-top: 1px solid rgba(72,69,78,0.3);">
                            Domain engineering context does not claim temperature directly caused the initial defect.
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                with enso_col:
                    st.markdown(f"""
                    <div class="iv-card" style="height: 100%;">
                        <div class="iv-section-header">
                            <span class="iv-section-title">ENSO / El Niño Context</span>
                            <span style="margin-left: auto;"><span class="iv-badge-tertiary">{enso_badge}</span></span>
                        </div>
                        <p style="font-size: 12px; color: #e7dff3; line-height: 1.5; margin-bottom: 12px;">{enso_text}</p>
                        <div style="font-size: 12px; color: #938f99; padding-top: 8px; border-top: 1px solid rgba(72,69,78,0.3);">
                            Evaluated against India monthly aggregated meteorological baseline intervals (2021–2025).
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                # ══════════════════════════════════════════════
                # SECTION 7: Recommended Mitigation Measures
                # ══════════════════════════════════════════════
                st.markdown("""
                <div class="iv-card" style="margin-top: 20px;">
                    <div class="iv-section-header">
                        <span class="iv-section-title">Recommended Preventive / Mitigation Measures</span>
                        <span style="margin-left: auto;"><span class="iv-badge-secondary">Advisory Protocol</span></span>
                    </div>
                """, unsafe_allow_html=True)

                if num_detections == 0:
                    measures = [("Conduct routine infrastructure inspection", "Maintain standard visual inspection frequency.")]
                elif infra_type == "Road":
                    if "pothole" in detected_classes:
                        measures = [
                            ("Inspect and repair the existing pothole", "Prioritize repair of damaged area to prevent further deterioration."),
                            ("Monitor surrounding pavement for rutting/deformation", "Check for localized deformation under sustained traffic."),
                            ("Apply appropriate pavement repair practices", "Use suitable materials and methods for surface restoration."),
                            ("Continue monitoring under temperature variation", "Maintain inspection frequency during warm periods and thermal cycles.")
                        ]
                    else:
                        measures = [
                            ("Inspect crack progression", "Monitor crack development along wheel paths and high-shear pavement transitions."),
                            ("Apply crack sealing or pavement repair", "Apply appropriate crack sealing or pavement repair practices."),
                            ("Monitor surrounding pavement deterioration", "Check for localized raveling or micro-cracking."),
                            ("Continue monitoring under temperature variation", "Maintain systematic visual inspection frequency during temperature extremes.")
                        ]
                else:
                    measures = [
                        ("Inspect track condition", "Monitor track geometry, alignment and component condition."),
                        ("Monitor thermal conditions during high-temperature periods", "Pay attention to continuously welded rail thermal state."),
                        ("Apply railway thermal-stress and track-maintenance procedures", "Follow applicable standards for thermal movement monitoring."),
                        ("Investigate abnormal deformation or alignment changes promptly", "Report and assess any unusual track geometry deviations.")
                    ]

                m1, m2 = st.columns(2)
                for idx, (title, desc) in enumerate(measures):
                    col = m1 if idx % 2 == 0 else m2
                    with col:
                        st.markdown(f"""
                        <div class="iv-checklist" style="margin-bottom: 8px;">
                            <div class="iv-check-icon">✓</div>
                            <div>
                                <div class="iv-check-title">{title}</div>
                                <div class="iv-check-desc">{desc}</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                st.markdown("""
                    <div style="font-size: 12px; color: #938f99; padding-top: 8px; margin-top: 8px; border-top: 1px solid rgba(72,69,78,0.3);">
                        Maintenance considerations are advisory engineering guidance protocols.
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # ══════════════════════════════════════════════
                # SECTION 8: Scientific Disclaimers
                # ══════════════════════════════════════════════
                dis1, dis2 = st.columns(2)
                with dis1:
                    st.markdown("""
                    <div class="iv-disclaimer" style="margin-top: 20px;">
                        <div class="iv-disclaimer-title">Scenario-Based Analysis Scope</div>
                        <div class="iv-disclaimer-text">
                            Scenario-based analysis: this result describes potential temperature-related infrastructure effects using engineering context. It does not predict a specific defect or establish that ENSO caused an individual infrastructure defect.
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                with dis2:
                    st.markdown("""
                    <div class="iv-disclaimer" style="margin-top: 20px;">
                        <div class="iv-disclaimer-title">Scenario Stress Indicator Definition</div>
                        <div class="iv-disclaimer-text">
                            The 0–100 Scenario Stress Assessment is a project-defined indicator based on visible-condition evidence, temperature anomaly and ENSO context. It is not a measured physical stress value or failure probability.
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"Error during analysis: {e}")
            finally:
                try:
                    os.remove(tmp_path)
                except:
                    pass

    elif run_btn and not uploaded:
        st.warning("Please upload an infrastructure image before clicking Analyze.")


# =============================================================================
# ENVIRONMENTAL ANALYSIS
# =============================================================================
elif page == "Environmental Analysis":

    st.markdown("""
    <div style="margin-bottom: 20px;">
        <span style="font-size: 20px; font-weight: 600; color: #e7dff3;">Climate & Environmental Context</span>
        <p style="font-size: 14px; color: #cac4cf; margin-top: 4px;">Environmental context utilizing ERA5-Land temperature data and NOAA Oceanic Niño Index (ONI).</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="iv-warn-banner" style="margin-bottom: 20px;">
        <strong style="color: #e7dff3;">Scientific Context:</strong> The analysis is purely contextual and does not establish causation for individual defects. El Niño provides climate context for examining temperature variations. Temperature variation may contribute to potential infrastructure stress.
    </div>
    """, unsafe_allow_html=True)

    metrics = get_key_environmental_metrics()

    st.markdown("### Key Environmental Metrics")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Analysis Period", metrics['analysis_period'])
    c2.metric("Months Analyzed", metrics['number_of_months_analyzed'])
    c3.metric("ONI-Temp Correlation", f"{metrics['oni_temperature_correlation']:.4f}")
    c4.metric("Avg Temp (°C)", f"{metrics['average_temperature']:.2f}")

    st.markdown("### ENSO Phase Distribution (Months)")
    e1, e2, e3 = st.columns(3)
    e1.metric("El Niño Phase", metrics['el_nino_month_count'])
    e2.metric("La Niña Phase", metrics['la_nina_month_count'])
    e3.metric("Neutral Phase", metrics['neutral_month_count'])

    st.markdown("### Temperature & Anomalies Context (°C)")
    t1, t2, t3, t4 = st.columns(4)
    t1.metric("Min Temp", f"{metrics['minimum_temperature']:.2f}")
    t2.metric("Max Temp", f"{metrics['maximum_temperature']:.2f}")
    t3.metric("Min Anomaly", f"{metrics['minimum_temperature_anomaly']:.2f}")
    t4.metric("Max Anomaly", f"{metrics['maximum_temperature_anomaly']:.2f}")

    st.markdown("---")
    st.markdown("### Environmental Visualizations")

    v1, v2 = st.columns(2)
    with v1:
        st.image("environmental/results/figures/india_temperature_trend_2021_2025.png",
                 caption="ERA5-Land Temperature Trend (2021-2025)", use_container_width=True)
    with v2:
        st.image("environmental/results/figures/noaa_oni_trend_2021_2025.png",
                 caption="NOAA ONI Trend (2021-2025)", use_container_width=True)

    st.image("environmental/results/figures/temperature_anomaly_vs_oni_2021_2025.png",
             caption="Temperature Anomaly vs ONI Relationship", use_container_width=True)

    st.markdown("---")
    st.markdown("### Processed Data Summaries")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**ENSO Summary Table**")
        st.dataframe(get_enso_summary(), use_container_width=True)
    with col_b:
        st.markdown("**Temperature Anomaly Summary Table**")
        st.dataframe(get_anomaly_summary(), use_container_width=True)

    st.markdown("### Potential Infrastructure Stress Mechanisms")
    st.markdown("""
    <div class="iv-info-banner">
        <strong style="color: #e7dff3;">Road Infrastructure:</strong> Temperature variation may contribute to thermal expansion, contraction and pavement material stress; higher heat can also increase the potential for asphalt softening.<br><br>
        <strong style="color: #e7dff3;">Railway Infrastructure:</strong> Temperature variation can cause rail expansion and contraction; high rail temperatures can increase thermal stress in continuously welded track.
    </div>
    """, unsafe_allow_html=True)


# =============================================================================
# MODEL PERFORMANCE
# =============================================================================
elif page == "Model Performance":

    st.markdown("""
    <div style="margin-bottom: 20px;">
        <span style="font-size: 20px; font-weight: 600; color: #e7dff3;">Detection Model Evaluation</span>
        <p style="font-size: 14px; color: #cac4cf; margin-top: 4px;">Evaluation metrics on test datasets using YOLOv8n architecture.</p>
    </div>
    """, unsafe_allow_html=True)

    # Road Model
    st.markdown("""
    <div class="iv-card" style="margin-bottom: 20px;">
        <div class="iv-section-header">
            <span class="iv-section-title">Road Model Performance</span>
            <span style="margin-left: auto;"><span class="iv-badge-secondary">Training: 20 epochs completed</span></span>
        </div>
        <p style="font-size: 12px; color: #cac4cf; margin-bottom: 12px;">2 Classes (Crack, Pothole) | 48 Test Images | YOLOv8n Architecture</p>
    """, unsafe_allow_html=True)

    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Precision", "0.621")
    r2.metric("Recall", "0.587")
    r3.metric("mAP@50", "0.594")
    r4.metric("mAP@50-95", "0.287")

    st.markdown("</div>", unsafe_allow_html=True)

    # Railway Model
    st.markdown("""
    <div class="iv-card" style="margin-bottom: 20px;">
        <div class="iv-section-header">
            <span class="iv-section-title">Railway Model Performance</span>
            <span style="margin-left: auto;"><span class="iv-badge-tertiary">Training interrupted: 7/20 epochs</span></span>
        </div>
        <p style="font-size: 12px; color: #cac4cf; margin-bottom: 12px;">9 Generic Railway Classes | 297 Test Images | YOLOv8n Architecture</p>
    """, unsafe_allow_html=True)

    w1, w2, w3, w4 = st.columns(4)
    w1.metric("Precision", "0.353")
    w2.metric("Recall", "0.401")
    w3.metric("mAP@50", "0.327")
    w4.metric("mAP@50-95", "0.148")

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="iv-warn-banner">
        <strong style="color: #e7dff3;">Limitation:</strong> Railway model training was interrupted after 7 completed epochs. Performance metrics reflect the best.pt weights recovered from epoch 7. Lower metrics are expected compared to fully trained models.
    </div>
    """, unsafe_allow_html=True)
