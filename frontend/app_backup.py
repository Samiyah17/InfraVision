import streamlit as st

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="InfraVision | Infrastructure Intelligence",
    page_icon="🛣️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    .hero {
        background: linear-gradient(135deg, #111827, #1e3a8a);
        padding: 35px 40px;
        border-radius: 18px;
        color: white;
        margin-bottom: 25px;
    }

    .hero-title {
        font-size: 38px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        font-size: 17px;
        color: #dbeafe;
    }

    .metric-card {
        background: white;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 14px rgba(0,0,0,0.05);
        text-align: center;
    }

    .metric-value {
        font-size: 30px;
        font-weight: 700;
        color: #1e3a8a;
    }

    .metric-label {
        font-size: 14px;
        color: #6b7280;
    }

    .section-title {
        font-size: 24px;
        font-weight: 650;
        color: #111827;
        margin-top: 25px;
        margin-bottom: 15px;
    }

    .info-card {
        background: white;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #e5e7eb;
        height: 100%;
    }

    .info-card h3 {
        color: #111827;
        margin-bottom: 8px;
    }

    .info-card p {
        color: #6b7280;
        line-height: 1.6;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.markdown("## 🛣️ InfraVision")
    st.caption("AI-Based Infrastructure Stress Assessment")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Road Detection",
            "Railway Detection",
            "Environmental Analysis",
            "Model Performance"
        ]
    )

    st.divider()

    st.caption("T.Y. Mini Project")
    st.caption("AI & Data Science")
    st.caption("Academic Year 2026–27")


# -----------------------------
# DASHBOARD
# -----------------------------
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="hero-title">InfraVision</div>
        <div class="hero-subtitle">
            AI-powered visual inspection and environmental analysis
            for road and railway infrastructure.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">System Overview</div>',
                unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">2</div>
            <div class="metric-label">Infrastructure Domains</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">YOLOv8n</div>
            <div class="metric-label">Detection Model</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">743</div>
            <div class="metric-label">Test Images</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">2021–25</div>
            <div class="metric-label">Environmental Data</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">What InfraVision Does</div>',
                unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="info-card">
            <h3>🚧 Road Inspection</h3>
            <p>
                Detects visible road defects such as cracks and potholes
                using a trained YOLOv8n computer vision model.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="info-card">
            <h3>🚆 Railway Inspection</h3>
            <p>
                Analyzes railway infrastructure images using a
                nine-class YOLOv8n detection model.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="info-card">
            <h3>🌡️ Environmental Context</h3>
            <p>
                Analyzes ERA5-Land temperature data and NOAA ONI
                to provide environmental and ENSO context.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Project Workflow</div>',
                unsafe_allow_html=True)

    st.info(
        "Image Input  →  Preprocessing  →  YOLO Detection  →  "
        "Defect & Confidence Output  →  Environmental Context  →  Analysis"
    )


# -----------------------------
# ROAD DETECTION
# -----------------------------
elif page == "Road Detection":

    st.markdown('<div class="section-title">🚧 Road Defect Detection</div>',
                unsafe_allow_html=True)

    st.write(
        "Upload a road image to analyze it using the trained YOLOv8n road model."
    )

    uploaded = st.file_uploader(
        "Upload Road Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded:
        st.image(
            uploaded,
            caption="Uploaded Road Image",
            use_container_width=True
        )

        st.button("🔍 Run Road Detection")


# -----------------------------
# RAILWAY DETECTION
# -----------------------------
elif page == "Railway Detection":

    st.markdown('<div class="section-title">🚆 Railway Detection</div>',
                unsafe_allow_html=True)

    st.write(
        "Upload a railway image to analyze it using the trained railway model."
    )

    uploaded = st.file_uploader(
        "Upload Railway Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded:
        st.image(
            uploaded,
            caption="Uploaded Railway Image",
            use_container_width=True
        )

        st.button("🔍 Run Railway Detection")


# -----------------------------
# ENVIRONMENTAL ANALYSIS
# -----------------------------
elif page == "Environmental Analysis":

    st.markdown(
        '<div class="section-title">🌡️ Environmental Analysis</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Environmental context based on ERA5-Land temperature data "
        "and NOAA Oceanic Niño Index (ONI) data for 2021–2025."
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Data Period", "2021–2025")

    with c2:
        st.metric("Temperature Source", "ERA5-Land")

    with c3:
        st.metric("Climate Index", "NOAA ONI")

    st.info(
        "The environmental component provides contextual analysis. "
        "It does not establish that temperature or ENSO caused an "
        "individual infrastructure defect."
    )


# -----------------------------
# MODEL PERFORMANCE
# -----------------------------
elif page == "Model Performance":

    st.markdown(
        '<div class="section-title">📊 Model Performance</div>',
        unsafe_allow_html=True
    )

    st.subheader("Road Model")

    r1, r2, r3, r4 = st.columns(4)

    r1.metric("Precision", "0.621")
    r2.metric("Recall", "0.587")
    r3.metric("mAP50", "0.594")
    r4.metric("mAP50-95", "0.287")

    st.subheader("Railway Model")

    w1, w2, w3, w4 = st.columns(4)

    w1.metric("Precision", "0.353")
    w2.metric("Recall", "0.401")
    w3.metric("mAP50", "0.327")
    w4.metric("mAP50-95", "0.148")

    st.caption(
        "Railway model training was planned for 20 epochs and completed "
        "7 epochs before being interrupted."
    )