import streamlit as st
import sys
from pathlib import Path

# Add project root to path to import environmental scripts
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from environmental.scripts.environmental_data_api import (
    get_key_environmental_metrics,
    get_enso_summary,
    get_anomaly_summary
)

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="InfraVision | AI Infrastructure Monitoring",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>
    /* Global Background and Fonts - LIGHT THEME */
    .stApp {
        background-color: #f8f9fa;
        color: #1a202c;
        font-family: 'Inter', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }

    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }
    
    [data-testid="stSidebar"] * {
        color: #2d3748 !important;
    }

    /* Hero Section */
    .hero {
        background: #ffffff;
        padding: 40px 50px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        margin-bottom: 30px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        text-align: center;
    }

    .hero-title {
        font-size: 36px;
        font-weight: 700;
        color: #1a202c;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        font-size: 16px;
        color: #4a5568;
        line-height: 1.5;
    }

    /* Metric Cards */
    .metric-container {
        background: #ffffff;
        padding: 24px;
        border-radius: 8px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        text-align: center;
    }

    .metric-value {
        font-size: 32px;
        font-weight: 700;
        color: #3182ce;
        margin-bottom: 4px;
    }

    .metric-label {
        font-size: 13px;
        font-weight: 600;
        color: #718096;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* Section Titles */
    .section-title {
        font-size: 20px;
        font-weight: 600;
        color: #2d3748;
        margin-top: 30px;
        margin-bottom: 16px;
        padding-bottom: 8px;
        border-bottom: 1px solid #e2e8f0;
    }

    /* Info Cards */
    .info-card {
        background: #ffffff;
        padding: 20px;
        border-radius: 8px;
        border: 1px solid #e2e8f0;
        height: 100%;
        box-shadow: 0 1px 2px rgba(0,0,0,0.05);
    }

    .info-card h3 {
        color: #2d3748;
        margin-bottom: 12px;
        font-size: 16px;
        font-weight: 600;
    }

    .info-card p {
        color: #4a5568;
        line-height: 1.5;
        font-size: 14px;
        margin: 0;
    }
    
    .stAlert {
        background-color: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        color: #4a5568 !important;
    }
    
    .stDataFrame {
        border-radius: 8px;
        overflow: hidden;
        border: 1px solid #e2e8f0;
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
    st.caption("Computer Vision + Climate Context")



# -----------------------------
# DASHBOARD
# -----------------------------
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="hero-title">InfraVision</div>
        <div class="hero-title" style="font-size: 24px; color: #4a5568;">AI-Based Infrastructure Stress Assessment</div>
        <div class="hero-subtitle" style="margin-top: 10px;">
            Computer vision and climate-context analysis for road and railway infrastructure.
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="metric-container"><div class="metric-value">345</div><div class="metric-label">Total Test Images</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-container"><div class="metric-value">48</div><div class="metric-label">Road Test Images</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-container"><div class="metric-value">297</div><div class="metric-label">Railway Test Images</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="metric-container"><div class="metric-value">60</div><div class="metric-label">Environmental Months</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Workflow</div>', unsafe_allow_html=True)
    st.info("Image → YOLO Detection → Temperature Analysis → ENSO Context → Infrastructure Effects → Mitigation")

# -----------------------------
# ROAD DETECTION
# -----------------------------
elif page == "Road Detection":

    st.markdown('<div class="section-title">🚧 Road Defect Detection</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style='color: #8b949e; margin-bottom: 20px;'>
        Upload a road image to run AI inference using the trained YOLOv8n model. The system detects visible surface anomalies such as cracks and potholes.
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader("Upload Image (JPG, PNG)", type=["jpg", "jpeg", "png"])

    if uploaded:
        import tempfile
        import os
        from ultralytics import YOLO

        # Save uploaded file temporarily for YOLO
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
            tmp_file.write(uploaded.getvalue())
            tmp_path = tmp_file.name

        c1, c2 = st.columns([1, 1])
        with c1:
            st.image(uploaded, caption="Input Image", use_container_width=True)
            run_btn = st.button("🔍 Run Road Detection", type="primary")
            
        with c2:
            if run_btn:
                with st.spinner("Running AI Inference..."):
                    try:
                        # Load model
                        model_path = str(Path(__file__).resolve().parent.parent / "runs" / "detect" / "results" / "road_yolov8n" / "weights" / "best.pt")
                        model = YOLO(model_path)
                        
                        # Run inference
                        results = model.predict(source=tmp_path, conf=0.25, device='cpu')
                        result = results[0]
                        
                        # Plot image with bounding boxes (convert BGR to RGB)
                        res_plotted = result.plot()[:, :, ::-1]
                        st.image(res_plotted, caption="Annotated Image", use_container_width=True)
                        
                        # Display detections
                        boxes = result.boxes
                        num_detections = len(boxes)
                        
                        st.markdown(f"**Number of Detections:** {num_detections}")
                        
                        if num_detections == 0:
                            st.info("No defect detected above the confidence threshold.")
                        else:
                            class_names = {0: "crack", 1: "pothole"}
                            for i, box in enumerate(boxes):
                                cls_id = int(box.cls[0])
                                conf = float(box.conf[0])
                                cls_name = class_names.get(cls_id, f"Class {cls_id}")
                                st.success(f"Detection {i+1}: **{cls_name.capitalize()}** (Confidence: {conf:.2f})")
                                
                    except Exception as e:
                        st.error(f"Error during inference: {e}")
                    finally:
                        try:
                            os.remove(tmp_path)
                        except:
                            pass
            else:
                st.info("Click 'Run Road Detection' to view predicted classes and confidence scores.")
                try:
                    os.remove(tmp_path)
                except:
                    pass


# -----------------------------
# RAILWAY DETECTION
# -----------------------------
elif page == "Railway Detection":

    st.markdown('<div class="section-title">🚆 Railway Defect Detection</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style='color: #8b949e; margin-bottom: 20px;'>
        Upload a railway image to run AI inference. The model utilizes 9 internal defect classes to identify component variations along the tracks.
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader("Upload Image (JPG, PNG)", type=["jpg", "jpeg", "png"])

    if uploaded:
        import tempfile
        import os
        from ultralytics import YOLO

        # Save uploaded file temporarily for YOLO
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
            tmp_file.write(uploaded.getvalue())
            tmp_path = tmp_file.name

        c1, c2 = st.columns([1, 1])
        with c1:
            st.image(uploaded, caption="Input Image", use_container_width=True)
            run_btn = st.button("🔍 Run Railway Detection", type="primary")
            
        with c2:
            if run_btn:
                with st.spinner("Running AI Inference..."):
                    try:
                        # Load model
                        model_path = str(Path(__file__).resolve().parent.parent / "runs" / "detect" / "results" / "railway_yolov8n" / "weights" / "best.pt")
                        model = YOLO(model_path)
                        
                        # Run inference
                        results = model.predict(source=tmp_path, conf=0.25, device='cpu')
                        result = results[0]
                        
                        # Plot image with bounding boxes (convert BGR to RGB)
                        res_plotted = result.plot()[:, :, ::-1]
                        st.image(res_plotted, caption="Annotated Image", use_container_width=True)
                        
                        # Display detections
                        boxes = result.boxes
                        num_detections = len(boxes)
                        
                        st.markdown(f"**Number of Detections:** {num_detections}")
                        
                        if num_detections == 0:
                            st.info("No railway defect detected above the confidence threshold.")
                        else:
                            for i, box in enumerate(boxes):
                                cls_id = int(box.cls[0])
                                conf = float(box.conf[0])
                                # Use exactly what the model stores
                                cls_name = model.names.get(cls_id, f"railway_class_{cls_id + 1}")
                                st.success(f"Detection {i+1}: **{cls_name}** (Confidence: {conf:.2f})")
                                
                    except Exception as e:
                        st.error(f"Error during inference: {e}")
                    finally:
                        try:
                            os.remove(tmp_path)
                        except:
                            pass
            else:
                st.info("Click 'Run Railway Detection' to view predicted internal classes and confidence scores.")
                try:
                    os.remove(tmp_path)
                except:
                    pass


# -----------------------------
# ENVIRONMENTAL ANALYSIS
# -----------------------------
elif page == "Environmental Analysis":

    st.markdown('<div class="section-title">🌡️ Climate & Environmental Context</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div style='color: #8b949e; margin-bottom: 20px;'>
        Environmental context utilizing ERA5-Land temperature data and NOAA Oceanic Niño Index (ONI). 
    </div>
    """, unsafe_allow_html=True)

    st.warning(
        "**Scientific Context:** The analysis is purely contextual and does not establish causation for individual defects. "
        "El Niño provides climate context for examining temperature variations. Temperature variation may contribute to potential infrastructure stress."
    )

    metrics = get_key_environmental_metrics()

    st.markdown("### Key Environmental Metrics")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Analysis Period", metrics['analysis_period'])
    c2.metric("Months Analyzed", metrics['number_of_months_analyzed'])
    c3.metric("ONI-Temp Correlation", f"{metrics['oni_temperature_correlation']:.4f}", help="Pearson correlation: ONI vs temperature anomaly")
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
        st.image("environmental/results/figures/india_temperature_trend_2021_2025.png", caption="ERA5-Land Temperature Trend (2021-2025)", use_container_width=True)
    with v2:
        st.image("environmental/results/figures/noaa_oni_trend_2021_2025.png", caption="NOAA ONI Trend (2021-2025)", use_container_width=True)
        
    st.image("environmental/results/figures/temperature_anomaly_vs_oni_2021_2025.png", caption="Temperature Anomaly vs ONI Relationship", use_container_width=True)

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
    st.info(
        "**Road Infrastructure:** Temperature variation may contribute to thermal expansion, contraction and pavement material stress; higher heat can also increase the potential for asphalt softening.\n\n"
        "**Railway Infrastructure:** Temperature variation can cause rail expansion and contraction; high rail temperatures can increase thermal stress in continuously welded track."
    )


# -----------------------------
# MODEL PERFORMANCE
# -----------------------------
elif page == "Model Performance":

    st.markdown('<div class="section-title">📊 Detection Model Evaluation</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div style='color: #8b949e; margin-bottom: 25px;'>
        Evaluation metrics on test datasets using YOLOv8n architecture.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🚧 Road Model Performance")
    st.caption("Training completed: 20 epochs | 2 Classes | 48 Test Images")
    
    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Precision", "0.6211")
    r2.metric("Recall", "0.5874")
    r3.metric("mAP@50", "0.5936")
    r4.metric("mAP@50-95", "0.2875")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("### 🚆 Railway Model Performance")
    st.caption("Training interrupted: Completed 7 of 20 epochs | 9 Internal Classes | 297 Test Images")
    
    w1, w2, w3, w4 = st.columns(4)
    w1.metric("Precision", "0.3528")
    w2.metric("Recall", "0.4005")
    w3.metric("mAP@50", "0.3274")
    w4.metric("mAP@50-95", "0.1484")

    st.markdown("---")
    st.warning("Note: The Railway model training was interrupted during epoch 8. Performance metrics reflect the `best.pt` weights recovered from epoch 7.")

# -----------------------------
# TEMPERATURE & ENSO IMPACT ANALYSIS
# -----------------------------
elif page == "Temperature & ENSO Impact Analysis":

    st.markdown('<div class="section-title">🌡️ Temperature & ENSO Impact Analysis</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div style='color: #8b949e; margin-bottom: 20px;'>
        Explore potential temperature-related infrastructure effects using engineering context and ENSO classifications.
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        infra_type = st.selectbox("Infrastructure Type", ["Road", "Railway"])
    with c2:
        temp_input = st.number_input("Temperature Input (°C)", value=25.0, step=0.5)
    with c3:
        months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
        month_input = st.selectbox("Month", months)
    with c4:
        enso_phase = st.selectbox("ENSO Phase", ["El Niño", "Neutral", "La Niña"])
        
    st.markdown("---")
    
    # Calculate baseline
    import pandas as pd
    try:
        # sys.path is already updated at the top of the file
        from environmental.scripts.environmental_data_api import get_monthly_temperature
        df_monthly = get_monthly_temperature()
        df_monthly['valid_time'] = pd.to_datetime(df_monthly['valid_time'])
        df_monthly['month'] = df_monthly['valid_time'].dt.month
        month_idx = months.index(month_input) + 1
        ref_temp = float(df_monthly[df_monthly['month'] == month_idx]['temperature_c'].mean())
    except Exception as e:
        st.error(f"Failed to load reference temperature: {e}")
        ref_temp = 20.0
        
    anomaly = temp_input - ref_temp
    
    if anomaly >= 1.0:
        cat = "Strong positive anomaly"
    elif anomaly >= 0.5:
        cat = "Positive anomaly"
    elif anomaly > -0.5:
        cat = "Near baseline"
    elif anomaly > -1.0:
        cat = "Negative anomaly"
    else:
        cat = "Strong negative anomaly"

    st.markdown("### Temperature Assessment")
    tc1, tc2, tc3, tc4 = st.columns(4)
    tc1.metric("Input Temperature", f"{temp_input:.2f} °C")
    tc2.metric("Reference Temperature", f"{ref_temp:.2f} °C")
    tc3.metric("Temperature Anomaly", f"{anomaly:+.2f} °C")
    tc4.metric("Anomaly Category", cat)
    
    st.markdown("---")
    st.markdown("### Potential Infrastructure Impact")
    
    if infra_type == "Road":
        if anomaly >= 0.5:
            st.info("Increased temperature can contribute to asphalt softening and thermal expansion, potentially increasing susceptibility to surface deformation, rutting, or pothole-related deterioration under suitable conditions.")
        elif anomaly <= -0.5:
            st.info("Cooling causes material contraction and temperature cycling can contribute to thermal movement and stress.")
        else:
            st.info("The scenario represents relatively small temperature deviation from the reference baseline, so the temperature-related stress context is comparatively lower.")
    else:
        if anomaly >= 0.5:
            st.info("Rails expand with increasing temperature. In continuously welded railway track, high temperature can increase compressive thermal stress and, under unfavorable conditions, contribute to track deformation/buckling risk.")
        elif anomaly <= -0.5:
            st.info("Rails contract with decreasing temperature, increasing tensile thermal stress and thermal movement.")
        else:
            st.info("The temperature deviation from the reference baseline is relatively small.")
            
    st.markdown("---")
    st.markdown("### ENSO Context")
    if enso_phase == "El Niño":
        st.success("El Niño is a climate context that can influence regional weather and temperature patterns.")
    elif enso_phase == "La Niña":
        st.info("La Niña represents the opposite ENSO phase and can also influence regional climate patterns.")
    else:
        st.markdown("There is no El Niño/La Niña classification for the selected scenario.")

    st.markdown("---")
    st.markdown("### Scientific Limitation")
    st.warning("Scenario-based analysis: this result describes potential temperature-related infrastructure effects using engineering context. It does not predict a specific defect or establish that ENSO caused an individual infrastructure defect.")

# -----------------------------
# INTEGRATED INFRASTRUCTURE ASSESSMENT
# -----------------------------
elif page == "Infrastructure Assessment":

    st.markdown('<div class="section-title">🏗️ Integrated Infrastructure Assessment</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div style='color: #8b949e; margin-bottom: 20px;'>
        Combine YOLO AI image detection with contextual temperature and ENSO scenario analysis.
    </div>
    """, unsafe_allow_html=True)

    infra_type = st.radio("Select Infrastructure", ["Road", "Railway"], horizontal=True)
    
    uploaded = st.file_uploader("Upload Image (JPG, PNG)", type=["jpg", "jpeg", "png"])
    
    st.markdown("### ENVIRONMENTAL SCENARIO")
    # 2 rows for inputs
    r1c1, r1c2, r1c3 = st.columns(3)
    with r1c1:
        lat_input = st.number_input("Latitude", min_value=6.0, max_value=38.0, value=20.0, step=0.1, key="int_lat")
    with r1c2:
        lon_input = st.number_input("Longitude", min_value=68.0, max_value=98.0, value=80.0, step=0.1, key="int_lon")
    with r1c3:
        months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
        month_input = st.selectbox("Month", months, key="int_month")
        
    r2c1, r2c2 = st.columns(2)
    with r2c1:
        temp_input = st.number_input("Scenario Air Temperature (°C)", value=25.0, step=0.5, key="int_temp")
    with r2c2:
        enso_phase = st.selectbox("ENSO Phase", ["El Niño", "Neutral", "La Niña"], key="int_enso")

    if uploaded:
        import tempfile
        import os
        from ultralytics import YOLO
        from core.climate import load_era5_dataset, get_nearest_grid_cell, extract_monthly_series, calculate_monthly_climatology, analyze_scenario_temperature
        
        # Save uploaded file temporarily for YOLO
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
            tmp_file.write(uploaded.getvalue())
            tmp_path = tmp_file.name
            
        c1, c2 = st.columns([1, 1])
        with c1:
            st.image(uploaded, caption="Input Image", use_container_width=True)
            run_btn = st.button("🔍 Analyze Infrastructure", type="primary")
            
        if run_btn:
            if st.session_state.get("is_analyzing", False):
                st.warning("Analysis is already running... Please wait.")
                run_btn = False
            else:
                st.session_state.is_analyzing = True
                
        if run_btn:
            with st.spinner("Analyzing Image & Environment..."):
                try:
                    # STEP 1 - IMAGE ANALYSIS
                    if infra_type == "Road":
                        model_path = str(Path(__file__).resolve().parent.parent / "runs" / "detect" / "results" / "road_yolov8n" / "weights" / "best.pt")
                    else:
                        model_path = str(Path(__file__).resolve().parent.parent / "runs" / "detect" / "results" / "railway_yolov8n" / "weights" / "best.pt")
                    
                    model = YOLO(model_path)
                    results = model.predict(source=tmp_path, conf=0.25, device='cpu')
                    result = results[0]
                    
                    res_plotted = result.plot()[:, :, ::-1]
                    with c2:
                        st.image(res_plotted, caption="Annotated Image", use_container_width=True)
                        
                    boxes = result.boxes
                    num_detections = len(boxes)
                    
                    detected_classes = []
                    
                    st.markdown("---")
                    st.markdown("### INFRASTRUCTURE ASSESSMENT")
                    st.markdown(f"**Infrastructure Type:** {infra_type}")
                    
                    if num_detections == 0:
                        st.info("No condition was detected by the model. General environmental context will be provided.")
                    else:
                        for i, box in enumerate(boxes):
                            cls_id = int(box.cls[0])
                            conf = float(box.conf[0])
                            if infra_type == "Road":
                                class_names = {0: "crack", 1: "pothole"}
                                cls_name = class_names.get(cls_id, f"Class {cls_id}")
                            else:
                                cls_name = model.names.get(cls_id, f"railway_class_{cls_id + 1}")
                            
                            detected_classes.append(cls_name)
                            st.success(f"Detected Condition {i+1}: **{cls_name}** (Confidence: {conf:.2f})")
                            
                    detected_str = ", ".join(set(detected_classes)) if detected_classes else "no visible condition"

                    # STEP 2 - LOCATION-SPECIFIC CLIMATE
                    ds = load_era5_dataset()
                    loc_info = get_nearest_grid_cell(ds, lat_input, lon_input)
                    series = extract_monthly_series(ds, loc_info['selected_grid_latitude'], loc_info['selected_grid_longitude'])
                    
                    month_idx = months.index(month_input) + 1
                    climatology = calculate_monthly_climatology(series, month_idx)
                    scen_analysis = analyze_scenario_temperature(temp_input, climatology)
                    
                    # Ensure ds is closed to free resources
                    ds.close()

                    anomaly = scen_analysis['temperature_anomaly_c']
                    z_score = scen_analysis['z_score']
                    ref_temp = scen_analysis['historical_monthly_mean_c']
                    std_dev = scen_analysis['historical_monthly_standard_deviation_c']
                    
                    if anomaly >= 1.0:
                        cat = "Strong positive anomaly"
                    elif anomaly >= 0.5:
                        cat = "Positive anomaly"
                    elif anomaly > -0.5:
                        cat = "Near baseline"
                    elif anomaly > -1.0:
                        cat = "Negative anomaly"
                    else:
                        cat = "Strong negative anomaly"

                    st.markdown("---")
                    st.markdown("### ENVIRONMENTAL CONDITION")
                    st.markdown(f"**Scenario Air Temperature:** {temp_input:.2f} °C")
                    st.markdown(f"**Selected Month:** {month_input}")
                    st.markdown(f"**Historical Location-Specific Mean:** {ref_temp:.2f} °C")
                    st.markdown(f"**Historical Standard Deviation:** {std_dev:.2f} °C")
                    st.markdown(f"**Temperature Anomaly:** {anomaly:+.2f} °C")
                    st.markdown(f"**Anomaly Category:** {cat}")
                    st.markdown(f"**Z-score:** {z_score:.2f}")
                    st.markdown(f"**Selected ERA5-Land Grid Cell:** Lat {loc_info['selected_grid_latitude']:.4f}, Lon {loc_info['selected_grid_longitude']:.4f}")
                    st.markdown(f"**Grid Distance:** {loc_info['grid_distance_degrees']:.6f} degrees")
                    
                    st.info(f"Scenario air temperature is {temp_input:.2f}°C. Historical {month_input} mean at the selected ERA5-Land grid cell is {ref_temp:.2f}°C. Temperature anomaly is {anomaly:+.2f}°C relative to the historical {month_input} mean. Z-score is {z_score:.2f}.")
                    
                    # STEP 3 - POTENTIAL EFFECTS ON THIS INFRASTRUCTURE
                    st.markdown("---")
                    st.markdown("### POTENTIAL EFFECTS ON THIS INFRASTRUCTURE")
                    
                    impact_text = "No specific condition was detected. General thermal variation applies to the infrastructure."
                    if num_detections > 0:
                        if infra_type == "Road":
                            if "pothole" in detected_classes:
                                if anomaly >= 0.5:
                                    impact_text = f"YOLO detected {detected_str}. Elevated temperature may contribute to asphalt softening, thermal expansion, and increased susceptibility to further deformation/rutting/deterioration around the existing pothole."
                                elif anomaly <= -0.5:
                                    impact_text = f"YOLO detected {detected_str}. Temperature contraction and thermal movement can contribute to material stress and may worsen existing surface cracking/deterioration under suitable conditions."
                                else:
                                    impact_text = f"YOLO detected {detected_str}. The scenario represents relatively small temperature deviation, so temperature-related stress is comparatively lower."
                            elif "crack" in detected_classes:
                                if anomaly >= 0.5:
                                    impact_text = f"YOLO detected {detected_str}. Possible thermal expansion/material movement and potential contribution to further deterioration of the existing crack."
                                elif anomaly <= -0.5:
                                    impact_text = f"YOLO detected {detected_str}. Contraction/thermal movement and possible additional stress around the existing crack."
                                else:
                                    impact_text = f"YOLO detected {detected_str}. The scenario represents relatively small temperature deviation."
                        else:
                            # Railway
                            if anomaly >= 0.5:
                                impact_text = f"YOLO detected {detected_str}. Railway components, particularly continuously welded rail, undergo thermal expansion and high temperatures can increase compressive thermal stress; under unfavorable conditions this can contribute to track deformation/buckling risk."
                            elif anomaly <= -0.5:
                                impact_text = f"YOLO detected {detected_str}. Thermal contraction and increased tensile thermal stress."
                            else:
                                impact_text = f"YOLO detected {detected_str}. The temperature deviation is relatively small."
                                
                    st.info(impact_text)
                    
                    # STEP 4 - ENSO CONTEXT
                    st.markdown("---")
                    st.markdown("### ENSO / EL NIÑO CONTEXT")
                    if enso_phase == "El Niño":
                        enso_text = "El Niño represents a broader climate condition that can influence regional temperature/weather patterns. It is contextual information and is NOT treated as the direct cause of the detected infrastructure condition."
                        st.success(enso_text)
                    elif enso_phase == "La Niña":
                        enso_text = "La Niña represents the opposite ENSO phase and can influence regional climate patterns. It is contextual information and is NOT treated as the direct cause of the detected infrastructure condition."
                        st.info(enso_text)
                    else:
                        enso_text = "No El Niño/La Niña phase is being applied as contextual forcing."
                        st.markdown(enso_text)
                        
                    # STEP 5 - RECOMMENDED PREVENTIVE / MITIGATION MEASURES
                    st.markdown("---")
                    st.markdown("### RECOMMENDED PREVENTIVE / MITIGATION MEASURES")
                    
                    if num_detections == 0:
                        st.markdown("- Conduct routine infrastructure inspection.")
                    else:
                        if infra_type == "Road":
                            if "pothole" in detected_classes:
                                st.markdown("- Inspect and repair the existing pothole\n- Monitor surrounding pavement for rutting/deformation\n- Use appropriate pavement repair/maintenance practices\n- Monitor the condition during periods of significant temperature variation")
                            elif "crack" in detected_classes:
                                st.markdown("- Inspect crack progression\n- Seal/treat cracks using appropriate maintenance practice\n- Monitor surrounding pavement for further deterioration\n- Repeat inspection during significant temperature variation")
                        else:
                            # Railway
                            st.markdown("- Inspect track condition\n- Monitor track geometry/alignment\n- Monitor thermal conditions during high-temperature periods\n- Apply appropriate railway thermal-stress and track-maintenance procedures\n- Investigate abnormal deformation or alignment changes promptly")

                    # STEP 6 - OVERALL INFRASTRUCTURE ASSESSMENT
                    st.markdown("---")
                    st.markdown("### OVERALL INFRASTRUCTURE ASSESSMENT")
                    st.markdown(f"**Detected Condition:** {detected_str.capitalize()}")
                    st.markdown(f"**Temperature Assessment:** {temp_input:.2f}°C ({cat.lower()})")
                    st.markdown(f"**Engineering Context:** {impact_text}")
                    st.markdown(f"**Climate Context:** {enso_text}")
                    
                    # STEP 7 - SCIENTIFIC LIMITATION
                    st.markdown("---")
                    st.markdown("### SCIENTIFIC LIMITATION")
                    st.warning("This is a scenario-based assessment using visible-condition detection and historical 2-m air-temperature context. ERA5-Land temperature is not road-surface or rail temperature. The location-specific climatology and z-score are based on only 2021–2025 data (n=5 for each calendar month), so they should not be interpreted as a standard 30-year climate baseline, failure probability, or structural safety threshold. ENSO is contextual and does not establish that ENSO or temperature caused the detected infrastructure condition.")
                    
                except Exception as e:
                    st.error(f"Error during analysis: {e}")
                finally:
                    try:
                        os.remove(tmp_path)
                    except:
                        pass
                    st.session_state.is_analyzing = False
        else:
            with c2:
                st.info("Click 'Analyze Infrastructure' to begin the combined assessment.")
            try:
                os.remove(tmp_path)
            except:
                pass