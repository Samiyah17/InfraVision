import re

with open('stitch/code.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Navigation links with IDs
old_nav = '''<nav class="flex flex-col gap-space-xs" data-active-classes="bg-primary-container text-on-primary-container font-semibold rounded-lg"><a class="flex items-center gap-space-sm px-space-md py-space-sm rounded-lg text-on-surface-variant hover:bg-surface-container-highest hover:text-on-surface transition-colors font-label-lg text-label-lg" data-path="dashboard" href="#"><span class="material-symbols-outlined text-[18px]">grid_view</span><span>Dashboard</span></a><a aria-current="page" class="flex items-center gap-space-sm px-space-md py-space-sm transition-colors bg-primary-container text-on-primary-container font-semibold rounded-lg" data-path="infrastructure-assessment" href="#"><span class="material-symbols-outlined text-[18px]">troubleshoot</span><span>Infrastructure Assessment</span></a><a class="flex items-center gap-space-sm px-space-md py-space-sm rounded-lg text-on-surface-variant hover:bg-surface-container-highest hover:text-on-surface transition-colors font-label-lg text-label-lg" data-path="environmental-analysis" href="#"><span class="material-symbols-outlined text-[18px]">thermostat</span><span>Environmental Analysis</span></a><a class="flex items-center gap-space-sm px-space-md py-space-sm rounded-lg text-on-surface-variant hover:bg-surface-container-highest hover:text-on-surface transition-colors font-label-lg text-label-lg" data-path="model-performance" href="#"><span class="material-symbols-outlined text-[18px]">query_stats</span><span>Model Performance</span></a></nav>'''

new_nav = '''<nav id="sidebarNav" class="flex flex-col gap-space-xs" data-active-classes="bg-primary-container text-on-primary-container font-semibold rounded-lg">
<a id="nav-dashboard" class="flex items-center gap-space-sm px-space-md py-space-sm rounded-lg text-on-surface-variant hover:bg-surface-container-highest hover:text-on-surface transition-colors font-label-lg text-label-lg cursor-pointer" data-path="dashboard"><span class="material-symbols-outlined text-[18px]">grid_view</span><span>Dashboard</span></a>
<a id="nav-infrastructure-assessment" aria-current="page" class="flex items-center gap-space-sm px-space-md py-space-sm transition-colors bg-primary-container text-on-primary-container font-semibold rounded-lg cursor-pointer" data-path="infrastructure-assessment"><span class="material-symbols-outlined text-[18px]">troubleshoot</span><span>Infrastructure Assessment</span></a>
<a id="nav-environmental-analysis" class="flex items-center gap-space-sm px-space-md py-space-sm rounded-lg text-on-surface-variant hover:bg-surface-container-highest hover:text-on-surface transition-colors font-label-lg text-label-lg cursor-pointer" data-path="environmental-analysis"><span class="material-symbols-outlined text-[18px]">thermostat</span><span>Environmental Analysis</span></a>
<a id="nav-model-performance" class="flex items-center gap-space-sm px-space-md py-space-sm rounded-lg text-on-surface-variant hover:bg-surface-container-highest hover:text-on-surface transition-colors font-label-lg text-label-lg cursor-pointer" data-path="model-performance"><span class="material-symbols-outlined text-[18px]">query_stats</span><span>Model Performance</span></a>
</nav>'''
assert old_nav in html, "old_nav not found"
html = html.replace(old_nav, new_nav)

# 2. Update Header dynamic titles
old_top_header = '''<div class="flex flex-col gap-0.5 max-w-3xl"><div class="flex items-center gap-space-sm"><span class="font-headline-sm text-headline-sm text-on-surface font-semibold">Integrated Infrastructure Assessment</span><span class="px-space-sm py-0.5 rounded-full bg-secondary-container/30 border border-secondary/30 text-secondary font-label-sm text-label-sm tracking-tight">Computer Vision based Infrastructure Stress Assessment (Railways/Roads) during El Niño Temperature Variations using YOLO</span></div><p class="font-body-sm text-body-sm text-on-surface-variant truncate">Analyze visible infrastructure conditions together with temperature variation and ENSO context.</p></div>'''

new_top_header = '''<div class="flex flex-col gap-0.5 max-w-3xl"><div class="flex items-center gap-space-sm"><span id="topHeaderTitle" class="font-headline-sm text-headline-sm text-on-surface font-semibold">Integrated Infrastructure Assessment</span><span id="topHeaderBadge" class="px-space-sm py-0.5 rounded-full bg-secondary-container/30 border border-secondary/30 text-secondary font-label-sm text-label-sm tracking-tight">Computer Vision based Infrastructure Stress Assessment (Railways/Roads) during El Niño Temperature Variations using YOLO</span></div><p id="topHeaderSub" class="font-body-sm text-body-sm text-on-surface-variant truncate">Analyze visible infrastructure conditions together with temperature variation and ENSO context.</p></div>'''
assert old_top_header in html, "old_top_header not found"
html = html.replace(old_top_header, new_top_header)

# 3. Wrap current infrastructure assessment view in a container div: <div id="view-infrastructure-assessment">
old_view_start = '<main class="relative pt-20 w-full px-gutter-lg py-space-lg bg-surface min-h-screen"><div class="flex flex-col w-full">\n<!-- Top Operational Banner & View Header -->'

new_view_start = '<main class="relative pt-20 w-full px-gutter-lg py-space-lg bg-surface min-h-screen"><div class="flex flex-col w-full">\n<div id="view-infrastructure-assessment" class="flex flex-col w-full">\n<!-- Top Operational Banner & View Header -->'
assert old_view_start in html, "old_view_start not found"
html = html.replace(old_view_start, new_view_start)

# Close #view-infrastructure-assessment and add Dashboard, Environmental Analysis, and Model Performance views
# Look for the disclaimers end:
old_view_end = '''<!-- Right Disclaimer -->
<div class="p-space-md rounded-xl bg-surface-container border border-outline-variant/50 flex flex-col gap-space-xs shadow-sm">
<div class="flex items-center gap-space-xs text-on-surface font-label-md text-label-md font-semibold uppercase tracking-wider">
<span class="material-symbols-outlined text-primary text-[18px]">verified_user</span>
<span>Scenario Stress Indicator Definition</span>
</div>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
        The 0–100 Scenario Stress Assessment is a project-defined indicator based on visible-condition evidence, temperature anomaly and ENSO context. It is not a measured physical stress value or failure probability.
      </p>
</div>
</section>
</div></main></div>'''

views_injection = '''<!-- Right Disclaimer -->
<div class="p-space-md rounded-xl bg-surface-container border border-outline-variant/50 flex flex-col gap-space-xs shadow-sm">
<div class="flex items-center gap-space-xs text-on-surface font-label-md text-label-md font-semibold uppercase tracking-wider">
<span class="material-symbols-outlined text-primary text-[18px]">verified_user</span>
<span>Scenario Stress Indicator Definition</span>
</div>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
        The 0–100 Scenario Stress Assessment is a project-defined indicator based on visible-condition evidence, temperature anomaly and ENSO context. It is not a measured physical stress value or failure probability.
      </p>
</div>
</section>
</div>
<!-- End view-infrastructure-assessment -->

<!-- VIEW: DASHBOARD -->
<div id="view-dashboard" class="hidden flex-col w-full">
  <header class="flex flex-col gap-space-xs mb-space-lg">
    <div class="flex flex-wrap items-center justify-between gap-space-md">
      <div class="flex flex-col gap-0.5">
        <h1 class="font-headline-lg text-headline-lg text-on-surface tracking-tight font-semibold">InfraVision Executive Dashboard</h1>
        <p class="font-body-md text-body-md text-on-surface-variant max-w-4xl">System overview of YOLOv8 computer vision detection datasets, model checkpoints, and ERA5-Land environmental telemetry.</p>
      </div>
      <div class="flex items-center gap-space-sm px-space-md py-1.5 rounded-lg bg-surface-container border border-outline-variant/50 shadow-sm">
        <span class="w-2.5 h-2.5 rounded-full bg-secondary"></span>
        <span class="font-label-lg text-label-lg text-on-surface font-medium">Dataset Telemetry Ready</span>
        <span class="text-outline-variant font-code-md text-code-md mx-0.5">•</span>
        <span class="font-code-md text-code-md text-on-surface-variant">ERA5 + ONI</span>
      </div>
    </div>
  </header>

  <!-- Dashboard 4 Top Metric Cards -->
  <section class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-gutter-lg mb-space-lg">
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-md flex flex-col justify-between shadow-sm">
      <div class="flex items-center justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Total Test Images</span>
        <span class="material-symbols-outlined text-primary text-[18px]">perm_media</span>
      </div>
      <div class="my-space-sm">
        <div id="dashTotalImages" class="font-headline-xl text-headline-xl text-primary font-bold tracking-tight">345</div>
        <div class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Road + Railway combined</div>
      </div>
      <div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
        <span class="font-label-md text-label-md text-on-surface-variant">Evaluation Pipeline</span>
        <span class="font-label-sm text-label-sm text-secondary font-medium">Verified Holdout</span>
      </div>
    </div>

    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-md flex flex-col justify-between shadow-sm">
      <div class="flex items-center justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Road Test Images</span>
        <span class="material-symbols-outlined text-secondary text-[18px]">add_road</span>
      </div>
      <div class="my-space-sm">
        <div id="dashRoadImages" class="font-headline-xl text-headline-xl text-secondary font-bold tracking-tight">48</div>
        <div class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Crack &amp; Pothole classes</div>
      </div>
      <div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
        <span class="font-label-md text-label-md text-on-surface-variant">Model Checkpoint</span>
        <span class="font-label-sm text-label-sm text-primary font-semibold">20 Epochs Complete</span>
      </div>
    </div>

    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-md flex flex-col justify-between shadow-sm">
      <div class="flex items-center justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Railway Test Images</span>
        <span class="material-symbols-outlined text-secondary text-[18px]">railway_alert</span>
      </div>
      <div class="my-space-sm">
        <div id="dashRailwayImages" class="font-headline-xl text-headline-xl text-secondary font-bold tracking-tight">297</div>
        <div class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">9 generic railway classes</div>
      </div>
      <div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
        <span class="font-label-md text-label-md text-on-surface-variant">Model Checkpoint</span>
        <span class="font-label-sm text-label-sm text-tertiary font-semibold">Epoch 8 Interrupted</span>
      </div>
    </div>

    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-md flex flex-col justify-between shadow-sm">
      <div class="flex items-center justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Environmental Months</span>
        <span class="material-symbols-outlined text-tertiary text-[18px]">calendar_month</span>
      </div>
      <div class="my-space-sm">
        <div id="dashEnvMonths" class="font-headline-xl text-headline-xl text-tertiary font-bold tracking-tight">60</div>
        <div id="dashEnvPeriod" class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">ERA5-Land 2021–2025</div>
      </div>
      <div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
        <span class="font-label-md text-label-md text-on-surface-variant">Climate Baseline</span>
        <span class="font-label-sm text-label-sm text-tertiary font-medium">India Bounding Box</span>
      </div>
    </div>
  </section>

  <!-- Dashboard Workflow Pipeline Architecture -->
  <section class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg mb-space-lg shadow-md">
    <div class="flex items-center justify-between pb-space-md border-b border-outline-variant/40 mb-space-lg">
      <div class="flex items-center gap-space-sm">
        <span class="material-symbols-outlined text-primary text-[22px]">account_tree</span>
        <h2 class="font-headline-sm text-headline-sm text-on-surface font-semibold">End-to-End Infrastructure Stress Pipeline</h2>
      </div>
      <span class="font-code-md text-code-md text-on-surface-variant">Active Multimodal Flow</span>
    </div>
    <div class="grid grid-cols-2 md:grid-cols-6 gap-space-sm">
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-1 text-center items-center">
        <span class="material-symbols-outlined text-primary text-[24px]">cloud_upload</span>
        <span class="font-label-md text-label-md text-on-surface font-semibold mt-1">1. Image Upload</span>
        <span class="font-body-sm text-body-sm text-on-surface-variant">JPG/PNG Civil Asset</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-1 text-center items-center">
        <span class="material-symbols-outlined text-primary text-[24px]">document_scanner</span>
        <span class="font-label-md text-label-md text-on-surface font-semibold mt-1">2. YOLOv8n</span>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Road / Railway Inference</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-1 text-center items-center">
        <span class="material-symbols-outlined text-tertiary text-[24px]">thermostat</span>
        <span class="font-label-md text-label-md text-on-surface font-semibold mt-1">3. Temp Anomaly</span>
        <span class="font-body-sm text-body-sm text-on-surface-variant">ERA5-Land Monthly Mean</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-1 text-center items-center">
        <span class="material-symbols-outlined text-secondary text-[24px]">public</span>
        <span class="font-label-md text-label-md text-on-surface font-semibold mt-1">4. ENSO Context</span>
        <span class="font-body-sm text-body-sm text-on-surface-variant">NOAA ONI Macro Phase</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-1 text-center items-center">
        <span class="material-symbols-outlined text-tertiary text-[24px]">speed</span>
        <span class="font-label-md text-label-md text-on-surface font-semibold mt-1">5. Stress Score</span>
        <span class="font-body-sm text-body-sm text-on-surface-variant">0–100 Indicator Indicator</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-1 text-center items-center">
        <span class="material-symbols-outlined text-secondary text-[24px]">health_and_safety</span>
        <span class="font-label-md text-label-md text-on-surface font-semibold mt-1">6. Mitigation</span>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Advisory Action Protocol</span>
      </div>
    </div>
  </section>

  <!-- Project Summary Cards -->
  <section class="grid grid-cols-1 md:grid-cols-2 gap-gutter-lg pb-space-lg">
    <div class="p-space-lg rounded-xl bg-surface-container border border-outline-variant/60 flex flex-col justify-between shadow-md">
      <div>
        <div class="flex items-center gap-space-sm pb-space-md border-b border-outline-variant/40 mb-space-md">
          <span class="material-symbols-outlined text-primary text-[20px]">dataset</span>
          <h3 class="font-headline-sm text-headline-sm text-on-surface font-semibold">Trained YOLOv8 Models</h3>
        </div>
        <p class="font-body-sm text-body-sm text-on-surface leading-relaxed mb-space-md">
          High-resolution visual detection models specialized for infrastructure inspection:
        </p>
        <div class="flex flex-col gap-space-sm">
          <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-center justify-between">
            <span class="font-label-md text-label-md text-on-surface font-medium">Road YOLOv8n (Crack, Pothole)</span>
            <span class="font-code-md text-code-md text-primary font-semibold">mAP50: 0.594 (20 Epochs)</span>
          </div>
          <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-center justify-between">
            <span class="font-label-md text-label-md text-on-surface font-medium">Railway YOLOv8n (9 Generic Classes)</span>
            <span class="font-code-md text-code-md text-secondary font-semibold">mAP50: 0.327 (Epoch 8 Interrupted)</span>
          </div>
        </div>
      </div>
    </div>

    <div class="p-space-lg rounded-xl bg-surface-container border border-outline-variant/60 flex flex-col justify-between shadow-md">
      <div>
        <div class="flex items-center gap-space-sm pb-space-md border-b border-outline-variant/40 mb-space-md">
          <span class="material-symbols-outlined text-tertiary text-[20px]">device_thermostat</span>
          <h3 class="font-headline-sm text-headline-sm text-on-surface font-semibold">ERA5-Land Climate Context</h3>
        </div>
        <p class="font-body-sm text-body-sm text-on-surface leading-relaxed mb-space-md">
          Continuous 2-meter air temperature and NOAA Oceanic Niño Index monthly telemetry:
        </p>
        <div class="flex flex-col gap-space-sm">
          <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-center justify-between">
            <span class="font-label-md text-label-md text-on-surface font-medium">Historical Baseline Interval</span>
            <span class="font-code-md text-code-md text-on-surface font-semibold">2021 – 2025 (60 Months)</span>
          </div>
          <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-center justify-between">
            <span class="font-label-md text-label-md text-on-surface font-medium">Spatial Coverage</span>
            <span class="font-code-md text-code-md text-secondary font-semibold">India Regional Bounding Box</span>
          </div>
        </div>
      </div>
    </div>
  </section>
</div>
<!-- End view-dashboard -->

<!-- VIEW: ENVIRONMENTAL ANALYSIS -->
<div id="view-environmental-analysis" class="hidden flex-col w-full">
  <header class="flex flex-col gap-space-xs mb-space-lg">
    <div class="flex flex-wrap items-center justify-between gap-space-md">
      <div class="flex flex-col gap-0.5">
        <h1 class="font-headline-lg text-headline-lg text-on-surface tracking-tight font-semibold">Climate &amp; Environmental Context</h1>
        <p class="font-body-md text-body-md text-on-surface-variant max-w-4xl">Environmental context utilizing ERA5-Land monthly 2-meter temperature reanalysis and NOAA Oceanic Niño Index (ONI).</p>
      </div>
      <div class="flex items-center gap-space-sm px-space-md py-1.5 rounded-lg bg-surface-container border border-outline-variant/50 shadow-sm">
        <span class="w-2.5 h-2.5 rounded-full bg-tertiary"></span>
        <span class="font-label-lg text-label-lg text-on-surface font-medium">ERA5-Land Baseline</span>
        <span class="text-outline-variant font-code-md text-code-md mx-0.5">•</span>
        <span class="font-code-md text-code-md text-on-surface-variant">2021–2025</span>
      </div>
    </div>
  </header>

  <!-- Environmental Limitation Notice -->
  <div class="p-space-md rounded-xl bg-surface-container-high border border-tertiary/30 mb-space-lg flex items-start gap-space-sm">
    <span class="material-symbols-outlined text-tertiary text-[20px] shrink-0 mt-0.5">info</span>
    <p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
      <strong class="text-on-surface">Scientific Context:</strong> The analysis is purely contextual and does not establish causation for individual defects. El Niño provides climate context for examining temperature variations. Temperature variation may contribute to potential infrastructure stress.
    </p>
  </div>

  <!-- Key Environmental Metrics Row (4 Cards) -->
  <section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-gutter-lg mb-space-lg">
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-md flex flex-col justify-between shadow-sm">
      <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Analysis Period</span>
      <div id="envAnalysisPeriod" class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">2021 - 2025</div>
      <span class="font-body-sm text-body-sm text-on-surface-variant">ERA5-Land Monthly</span>
    </div>
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-md flex flex-col justify-between shadow-sm">
      <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Months Analyzed</span>
      <div id="envMonthsAnalyzed" class="my-space-xs font-headline-md text-headline-md text-primary font-semibold tracking-tight">60</div>
      <span class="font-body-sm text-body-sm text-on-surface-variant">Complete temporal series</span>
    </div>
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-md flex flex-col justify-between shadow-sm">
      <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">ONI-Temp Correlation</span>
      <div id="envCorrelation" class="my-space-xs font-headline-md text-headline-md text-secondary font-semibold tracking-tight">0.1837</div>
      <span class="font-body-sm text-body-sm text-on-surface-variant">Pearson correlation coefficient</span>
    </div>
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-md flex flex-col justify-between shadow-sm">
      <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Average Temperature</span>
      <div id="envAvgTemp" class="my-space-xs font-headline-md text-headline-md text-tertiary font-semibold tracking-tight">24.12 °C</div>
      <span class="font-body-sm text-body-sm text-on-surface-variant">India regional spatial mean</span>
    </div>
  </section>

  <!-- ENSO Phase Distribution & Temp Extremes -->
  <section class="grid grid-cols-1 md:grid-cols-2 gap-gutter-lg mb-space-lg">
    <!-- ENSO Phase Distribution -->
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg shadow-md">
      <div class="flex items-center gap-space-sm pb-space-md border-b border-outline-variant/40 mb-space-md">
        <span class="material-symbols-outlined text-secondary text-[20px]">public</span>
        <h3 class="font-headline-sm text-headline-sm text-on-surface font-semibold">ENSO Phase Distribution (Months)</h3>
      </div>
      <div class="grid grid-cols-3 gap-space-sm">
        <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5 text-center">
          <span class="font-label-sm text-label-sm text-on-surface-variant uppercase">El Niño</span>
          <span id="envElNinoMonths" class="font-headline-md text-headline-md text-tertiary font-semibold">12</span>
          <span class="font-body-sm text-body-sm text-on-surface-variant">Positive anomaly</span>
        </div>
        <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5 text-center">
          <span class="font-label-sm text-label-sm text-on-surface-variant uppercase">La Niña</span>
          <span id="envLaNinaMonths" class="font-headline-md text-headline-md text-secondary font-semibold">30</span>
          <span class="font-body-sm text-body-sm text-on-surface-variant">Cooling phase</span>
        </div>
        <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5 text-center">
          <span class="font-label-sm text-label-sm text-on-surface-variant uppercase">Neutral</span>
          <span id="envNeutralMonths" class="font-headline-md text-headline-md text-on-surface font-semibold">18</span>
          <span class="font-body-sm text-body-sm text-on-surface-variant">Baseline range</span>
        </div>
      </div>
    </div>

    <!-- Temperature Extremes -->
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg shadow-md">
      <div class="flex items-center gap-space-sm pb-space-md border-b border-outline-variant/40 mb-space-md">
        <span class="material-symbols-outlined text-tertiary text-[20px]">device_thermostat</span>
        <h3 class="font-headline-sm text-headline-sm text-on-surface font-semibold">Temperature &amp; Anomalies Range (°C)</h3>
      </div>
      <div class="grid grid-cols-2 gap-space-sm">
        <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5">
          <span class="font-label-sm text-label-sm text-on-surface-variant uppercase">Min / Max Temp</span>
          <span id="envTempMinMax" class="font-headline-sm text-headline-sm text-on-surface font-semibold">14.15°C / 30.73°C</span>
          <span class="font-body-sm text-body-sm text-on-surface-variant">Observed range</span>
        </div>
        <div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5">
          <span class="font-label-sm text-label-sm text-on-surface-variant uppercase">Min / Max Anomaly</span>
          <span id="envAnomalyMinMax" class="font-headline-sm text-headline-sm text-tertiary font-semibold">-2.11°C / +2.45°C</span>
          <span class="font-body-sm text-body-sm text-on-surface-variant">Departure bounds</span>
        </div>
      </div>
    </div>
  </section>

  <!-- Environmental Visualizations (Figures from backend) -->
  <section class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg mb-space-lg shadow-md">
    <div class="flex items-center justify-between pb-space-md border-b border-outline-variant/40 mb-space-lg">
      <div class="flex items-center gap-space-sm">
        <span class="material-symbols-outlined text-secondary text-[22px]">monitoring</span>
        <h2 class="font-headline-sm text-headline-sm text-on-surface font-semibold">Environmental Telemetry Visualizations</h2>
      </div>
      <span class="font-code-md text-code-md text-on-surface-variant">ERA5-Land &amp; NOAA ONI Visual Data</span>
    </div>
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-gutter-lg mb-space-lg">
      <div class="flex flex-col gap-space-xs">
        <span class="font-label-md text-label-md text-on-surface font-semibold">ERA5-Land India Temperature Trend (2021–2025)</span>
        <div class="rounded-lg overflow-hidden border border-outline-variant/40 bg-surface-container-lowest">
          <img src="/environmental/results/figures/india_temperature_trend_2021_2025.png" alt="India Temperature Trend" class="w-full h-auto object-contain" />
        </div>
      </div>
      <div class="flex flex-col gap-space-xs">
        <span class="font-label-md text-label-md text-on-surface font-semibold">NOAA Oceanic Niño Index (ONI) Trend (2021–2025)</span>
        <div class="rounded-lg overflow-hidden border border-outline-variant/40 bg-surface-container-lowest">
          <img src="/environmental/results/figures/noaa_oni_trend_2021_2025.png" alt="NOAA ONI Trend" class="w-full h-auto object-contain" />
        </div>
      </div>
    </div>
    <div class="flex flex-col gap-space-xs">
      <span class="font-label-md text-label-md text-on-surface font-semibold">Temperature Anomaly vs. Oceanic Niño Index Relationship</span>
      <div class="rounded-lg overflow-hidden border border-outline-variant/40 bg-surface-container-lowest">
        <img src="/environmental/results/figures/temperature_anomaly_vs_oni_2021_2025.png" alt="Anomaly vs ONI Relationship" class="w-full h-auto object-contain" />
      </div>
    </div>
  </section>

  <!-- Processed Summary Tables -->
  <section class="grid grid-cols-1 lg:grid-cols-2 gap-gutter-lg pb-space-lg">
    <!-- ENSO Infrastructure Summary Table -->
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg shadow-md flex flex-col justify-between">
      <div>
        <div class="flex items-center gap-space-sm pb-space-md border-b border-outline-variant/40 mb-space-md">
          <span class="material-symbols-outlined text-secondary text-[20px]">table_chart</span>
          <h3 class="font-headline-sm text-headline-sm text-on-surface font-semibold">ENSO Infrastructure Summary</h3>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left font-body-sm text-body-sm">
            <thead>
              <tr class="border-b border-outline-variant/40 text-on-surface-variant font-label-md text-label-md uppercase">
                <th class="py-2 px-2">Phase</th>
                <th class="py-2 px-2">Months</th>
                <th class="py-2 px-2">Avg Temp</th>
                <th class="py-2 px-2">Avg Anomaly</th>
              </tr>
            </thead>
            <tbody id="tableEnsoSummaryBody" class="divide-y divide-outline-variant/20">
              <tr><td colspan="4" class="py-2 px-2 text-on-surface-variant">Loading ENSO summary...</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- Anomaly Category Summary Table -->
    <div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg shadow-md flex flex-col justify-between">
      <div>
        <div class="flex items-center gap-space-sm pb-space-md border-b border-outline-variant/40 mb-space-md">
          <span class="material-symbols-outlined text-tertiary text-[20px]">table_view</span>
          <h3 class="font-headline-sm text-headline-sm text-on-surface font-semibold">Temperature Anomaly Summary</h3>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-left font-body-sm text-body-sm">
            <thead>
              <tr class="border-b border-outline-variant/40 text-on-surface-variant font-label-md text-label-md uppercase">
                <th class="py-2 px-2">Category</th>
                <th class="py-2 px-2">Months</th>
                <th class="py-2 px-2">Avg Temp</th>
                <th class="py-2 px-2">Avg Anomaly</th>
              </tr>
            </thead>
            <tbody id="tableAnomalySummaryBody" class="divide-y divide-outline-variant/20">
              <tr><td colspan="4" class="py-2 px-2 text-on-surface-variant">Loading Anomaly summary...</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>
</div>
<!-- End view-environmental-analysis -->

<!-- VIEW: MODEL PERFORMANCE -->
<div id="view-model-performance" class="hidden flex-col w-full">
  <header class="flex flex-col gap-space-xs mb-space-lg">
    <div class="flex flex-wrap items-center justify-between gap-space-md">
      <div class="flex flex-col gap-0.5">
        <h1 class="font-headline-lg text-headline-lg text-on-surface tracking-tight font-semibold">Detection Model Evaluation</h1>
        <p class="font-body-md text-body-md text-on-surface-variant max-w-4xl">Ground-truth evaluation metrics on test datasets using the YOLOv8n convolutional architecture.</p>
      </div>
      <div class="flex items-center gap-space-sm px-space-md py-1.5 rounded-lg bg-surface-container border border-outline-variant/50 shadow-sm">
        <span class="w-2.5 h-2.5 rounded-full bg-primary"></span>
        <span class="font-label-lg text-label-lg text-on-surface font-medium">YOLOv8n Evaluator</span>
        <span class="text-outline-variant font-code-md text-code-md mx-0.5">•</span>
        <span class="font-code-md text-code-md text-on-surface-variant">Holdout Benchmark</span>
      </div>
    </div>
  </header>

  <!-- Road Model Card -->
  <section class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg mb-space-lg shadow-md">
    <div class="flex flex-wrap items-center justify-between gap-space-sm pb-space-md border-b border-outline-variant/40 mb-space-lg">
      <div class="flex items-center gap-space-sm">
        <span class="material-symbols-outlined text-primary text-[22px]">add_road</span>
        <div>
          <h2 class="font-headline-sm text-headline-sm text-on-surface font-semibold">Road Detection Model (YOLOv8n)</h2>
          <p class="font-body-sm text-body-sm text-on-surface-variant">2 Classes: Crack, Pothole • 48 Test Images • best.pt weights</p>
        </div>
      </div>
      <span class="px-space-sm py-0.5 rounded bg-secondary-container/30 border border-secondary/30 text-secondary font-label-md text-label-md font-medium">
        Training: 20 Epochs Completed
      </span>
    </div>
    <div class="grid grid-cols-2 md:grid-cols-4 gap-space-md">
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Precision</span>
        <div id="perfRoadPrec" class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">0.621</div>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Exact detection fidelity</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Recall</span>
        <div id="perfRoadRecall" class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">0.587</div>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Feature discovery rate</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">mAP@50</span>
        <div id="perfRoadMap50" class="my-space-xs font-headline-md text-headline-md text-primary font-semibold tracking-tight">0.594</div>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Mean Average Precision (0.50)</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">mAP@50-95</span>
        <div id="perfRoadMap5095" class="my-space-xs font-headline-md text-headline-md text-secondary font-semibold tracking-tight">0.287</div>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Strict IoU threshold</span>
      </div>
    </div>
  </section>

  <!-- Railway Model Card -->
  <section class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg mb-space-lg shadow-md">
    <div class="flex flex-wrap items-center justify-between gap-space-sm pb-space-md border-b border-outline-variant/40 mb-space-lg">
      <div class="flex items-center gap-space-sm">
        <span class="material-symbols-outlined text-secondary text-[22px]">railway_alert</span>
        <div>
          <h2 class="font-headline-sm text-headline-sm text-on-surface font-semibold">Railway Detection Model (YOLOv8n)</h2>
          <p class="font-body-sm text-body-sm text-on-surface-variant">9 Generic Classes (railway_class_1 to 9) • 297 Test Images • best.pt weights</p>
        </div>
      </div>
      <span id="perfRailwayStatusBadge" class="px-space-sm py-0.5 rounded bg-tertiary/20 border border-tertiary/40 text-tertiary font-label-md text-label-md font-semibold">
        Training: 20 Epochs Recorded (Epoch 7 best.pt recovered)
      </span>
    </div>
    <div class="grid grid-cols-2 md:grid-cols-4 gap-space-md mb-space-md">
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Precision</span>
        <div id="perfRailwayPrec" class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">0.353</div>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Exact detection fidelity</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Recall</span>
        <div id="perfRailwayRecall" class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">0.401</div>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Feature discovery rate</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">mAP@50</span>
        <div id="perfRailwayMap50" class="my-space-xs font-headline-md text-headline-md text-primary font-semibold tracking-tight">0.327</div>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Mean Average Precision (0.50)</span>
      </div>
      <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
        <span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">mAP@50-95</span>
        <div id="perfRailwayMap5095" class="my-space-xs font-headline-md text-headline-md text-secondary font-semibold tracking-tight">0.148</div>
        <span class="font-body-sm text-body-sm text-on-surface-variant">Strict IoU threshold</span>
      </div>
    </div>
    <!-- Model Limitation Alert -->
    <div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-sm">
      <span class="material-symbols-outlined text-secondary text-[20px] shrink-0 mt-0.5">info</span>
      <p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
        <strong class="text-on-surface">Scientific Limitation &amp; Classes:</strong> Railway classes represent 9 generic numbered detection labels (railway_class_1 to railway_class_9). The model evaluates track and rail components visually but does not infer specific internal metallurgical defects or failure probability.
      </p>
    </div>
  </section>
</div>
<!-- End view-model-performance -->
</div></main></div>'''

assert old_view_end in html, "old_view_end not found"
html = html.replace(old_view_end, views_injection)

# 4. Update the JavaScript script to handle Navigation tabs & fetching dashboard/environment/model-performance data
old_script_block_start = '<script>\n(function() {\n  // State'
assert old_script_block_start in html, "old_script_block_start not found"

new_script_addition = '''<script>
(function() {
  // Navigation Routing State
  const views = ['dashboard', 'infrastructure-assessment', 'environmental-analysis', 'model-performance'];
  let currentView = 'infrastructure-assessment';

  function switchView(target) {
    if (!views.includes(target)) return;
    currentView = target;

    // Toggle active link styling
    views.forEach(v => {
      const link = document.getElementById('nav-' + v);
      const viewEl = document.getElementById('view-' + v);
      if (link && viewEl) {
        if (v === target) {
          link.className = 'flex items-center gap-space-sm px-space-md py-space-sm transition-colors bg-primary-container text-on-primary-container font-semibold rounded-lg cursor-pointer';
          link.setAttribute('aria-current', 'page');
          viewEl.classList.remove('hidden');
          viewEl.classList.add('flex');
        } else {
          link.className = 'flex items-center gap-space-sm px-space-md py-space-sm rounded-lg text-on-surface-variant hover:bg-surface-container-highest hover:text-on-surface transition-colors font-label-lg text-label-lg cursor-pointer';
          link.removeAttribute('aria-current');
          viewEl.classList.add('hidden');
          viewEl.classList.remove('flex');
        }
      }
    });

    // Update Top Header titles dynamically
    const headerTitle = document.getElementById('topHeaderTitle');
    const headerBadge = document.getElementById('topHeaderBadge');
    const headerSub = document.getElementById('topHeaderSub');

    if (target === 'dashboard') {
      headerTitle.textContent = 'InfraVision Executive Dashboard';
      headerBadge.textContent = 'System & Holdout Dataset Telemetry';
      headerSub.textContent = 'Dataset volumes, model training checkpoints, and ERA5-Land environmental telemetry.';
      fetchDashboardData();
    } else if (target === 'infrastructure-assessment') {
      headerTitle.textContent = 'Integrated Infrastructure Assessment';
      headerBadge.textContent = 'Computer Vision based Infrastructure Stress Assessment (Railways/Roads) during El Niño Temperature Variations using YOLO';
      headerSub.textContent = 'Analyze visible infrastructure conditions together with temperature variation and ENSO context.';
    } else if (target === 'environmental-analysis') {
      headerTitle.textContent = 'Climate & Environmental Context';
      headerBadge.textContent = 'ERA5-Land & NOAA Oceanic Niño Index (2021–2025)';
      headerSub.textContent = 'Environmental context utilizing ERA5-Land temperature data and NOAA Oceanic Niño Index (ONI).';
      fetchEnvironmentData();
    } else if (target === 'model-performance') {
      headerTitle.textContent = 'Detection Model Evaluation';
      headerBadge.textContent = 'YOLOv8n Validation & Holdout Benchmark';
      headerSub.textContent = 'Ground-truth evaluation metrics on test datasets using the YOLOv8n convolutional architecture.';
      fetchModelPerformanceData();
    }
  }

  // Wire sidebar click events
  views.forEach(v => {
    const link = document.getElementById('nav-' + v);
    if (link) {
      link.addEventListener('click', (e) => {
        e.preventDefault();
        switchView(v);
      });
    }
  });

  // Data fetchers for non-assessment views
  let dashboardLoaded = false;
  async function fetchDashboardData() {
    if (dashboardLoaded) return;
    try {
      const res = await fetch('/api/dashboard');
      if (res.ok) {
        const d = await res.json();
        document.getElementById('dashTotalImages').textContent = d.total_test_images;
        document.getElementById('dashRoadImages').textContent = d.road_test_images;
        document.getElementById('dashRailwayImages').textContent = d.railway_test_images;
        document.getElementById('dashEnvMonths').textContent = d.environmental_months;
        document.getElementById('dashEnvPeriod').textContent = 'ERA5-Land ' + d.environmental_period;
        dashboardLoaded = true;
      }
    } catch(e) {
      console.warn('Dashboard fetch failed:', e);
    }
  }

  let environmentLoaded = false;
  async function fetchEnvironmentData() {
    if (environmentLoaded) return;
    try {
      const res = await fetch('/api/environment');
      if (res.ok) {
        const data = await res.json();
        const m = data.metrics || {};
        document.getElementById('envAnalysisPeriod').textContent = m.analysis_period || '2021 - 2025';
        document.getElementById('envMonthsAnalyzed').textContent = m.number_of_months_analyzed || 60;
        document.getElementById('envCorrelation').textContent = m.oni_temperature_correlation ? m.oni_temperature_correlation.toFixed(4) : '0.1837';
        document.getElementById('envAvgTemp').textContent = m.average_temperature ? m.average_temperature.toFixed(2) + ' °C' : '24.12 °C';

        document.getElementById('envElNinoMonths').textContent = m.el_nino_month_count || 12;
        document.getElementById('envLaNinaMonths').textContent = m.la_nina_month_count || 30;
        document.getElementById('envNeutralMonths').textContent = m.neutral_month_count || 18;

        if (m.minimum_temperature !== undefined && m.maximum_temperature !== undefined) {
          document.getElementById('envTempMinMax').textContent = m.minimum_temperature.toFixed(2) + '°C / ' + m.maximum_temperature.toFixed(2) + '°C';
        }
        if (m.minimum_temperature_anomaly !== undefined && m.maximum_temperature_anomaly !== undefined) {
          document.getElementById('envAnomalyMinMax').textContent = (m.minimum_temperature_anomaly > 0 ? '+' : '') + m.minimum_temperature_anomaly.toFixed(2) + '°C / ' + (m.maximum_temperature_anomaly > 0 ? '+' : '') + m.maximum_temperature_anomaly.toFixed(2) + '°C';
        }

        // Render ENSO Table
        const ensoBody = document.getElementById('tableEnsoSummaryBody');
        if (ensoBody && data.enso_summary) {
          ensoBody.innerHTML = '';
          data.enso_summary.forEach(row => {
            const tr = document.createElement('tr');
            tr.className = 'hover:bg-surface-container-high transition-colors';
            tr.innerHTML = `
              <td class="py-2.5 px-2 font-medium text-on-surface">${row.enso_phase || ''}</td>
              <td class="py-2.5 px-2 text-on-surface-variant">${row.months || ''}</td>
              <td class="py-2.5 px-2 text-on-surface font-code-md">${row.avg_temperature_c !== undefined ? Number(row.avg_temperature_c).toFixed(2) + ' °C' : ''}</td>
              <td class="py-2.5 px-2 text-tertiary font-code-md">${row.avg_temperature_anomaly_c !== undefined ? (Number(row.avg_temperature_anomaly_c) > 0 ? '+' : '') + Number(row.avg_temperature_anomaly_c).toFixed(2) + ' °C' : ''}</td>
            `;
            ensoBody.appendChild(tr);
          });
        }

        // Render Anomaly Table
        const anomalyBody = document.getElementById('tableAnomalySummaryBody');
        if (anomalyBody && data.anomaly_summary) {
          anomalyBody.innerHTML = '';
          data.anomaly_summary.forEach(row => {
            const tr = document.createElement('tr');
            tr.className = 'hover:bg-surface-container-high transition-colors';
            tr.innerHTML = `
              <td class="py-2.5 px-2 font-medium text-on-surface">${row.temperature_anomaly_category || row.category || ''}</td>
              <td class="py-2.5 px-2 text-on-surface-variant">${row.months || ''}</td>
              <td class="py-2.5 px-2 text-on-surface font-code-md">${row.avg_temperature_c !== undefined ? Number(row.avg_temperature_c).toFixed(2) + ' °C' : ''}</td>
              <td class="py-2.5 px-2 text-tertiary font-code-md">${row.avg_temperature_anomaly_c !== undefined ? (Number(row.avg_temperature_anomaly_c) > 0 ? '+' : '') + Number(row.avg_temperature_anomaly_c).toFixed(2) + ' °C' : ''}</td>
            `;
            anomalyBody.appendChild(tr);
          });
        }

        environmentLoaded = true;
      }
    } catch(e) {
      console.warn('Environment fetch failed:', e);
    }
  }

  let modelPerformanceLoaded = false;
  async function fetchModelPerformanceData() {
    if (modelPerformanceLoaded) return;
    try {
      const res = await fetch('/api/model-performance');
      if (res.ok) {
        const d = await res.json();
        if (d.road) {
          document.getElementById('perfRoadPrec').textContent = Number(d.road.precision).toFixed(3);
          document.getElementById('perfRoadRecall').textContent = Number(d.road.recall).toFixed(3);
          document.getElementById('perfRoadMap50').textContent = Number(d.road.map50).toFixed(3);
          document.getElementById('perfRoadMap5095').textContent = Number(d.road.map50_95).toFixed(3);
        }
        if (d.railway) {
          document.getElementById('perfRailwayPrec').textContent = Number(d.railway.precision).toFixed(3);
          document.getElementById('perfRailwayRecall').textContent = Number(d.railway.recall).toFixed(3);
          document.getElementById('perfRailwayMap50').textContent = Number(d.railway.map50).toFixed(3);
          document.getElementById('perfRailwayMap5095').textContent = Number(d.railway.map50_95).toFixed(3);
        }
        modelPerformanceLoaded = true;
      }
    } catch(e) {
      console.warn('Model performance fetch failed:', e);
    }
  }

  // State for Infrastructure Assessment'''

html = html.replace(old_script_block_start, new_script_addition)

with open('stitch/code.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Stage C navigation views and backend connections successfully added to stitch/code.html!')
