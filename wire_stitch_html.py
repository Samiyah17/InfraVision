import re

with open('stitch/code.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update form inputs
html = html.replace('<form class="grid grid-cols-1 lg:grid-cols-12 gap-gutter-lg" onsubmit="event.preventDefault();">',
                    '<form id="analysisForm" class="grid grid-cols-1 lg:grid-cols-12 gap-gutter-lg" onsubmit="event.preventDefault();">')

# Infrastructure buttons
old_infra_btn = '''<button class="flex-1 py-1.5 px-space-sm rounded bg-primary text-on-primary font-label-lg text-label-lg font-semibold flex items-center justify-center gap-1.5 transition-all" type="button">
<span class="material-symbols-outlined text-[16px]">add_road</span>
<span>Road</span>
</button>
<button class="flex-1 py-1.5 px-space-sm rounded text-on-surface-variant hover:text-on-surface font-label-lg text-label-lg font-medium flex items-center justify-center gap-1.5 transition-all" type="button">
<span class="material-symbols-outlined text-[16px]">railway_alert</span>
<span>Railway</span>
</button>'''

new_infra_btn = '''<button id="btnInfraRoad" class="flex-1 py-1.5 px-space-sm rounded bg-primary text-on-primary font-label-lg text-label-lg font-semibold flex items-center justify-center gap-1.5 transition-all" type="button">
<span class="material-symbols-outlined text-[16px]">add_road</span>
<span>Road</span>
</button>
<button id="btnInfraRailway" class="flex-1 py-1.5 px-space-sm rounded text-on-surface-variant hover:text-on-surface font-label-lg text-label-lg font-medium flex items-center justify-center gap-1.5 transition-all" type="button">
<span class="material-symbols-outlined text-[16px]">railway_alert</span>
<span>Railway</span>
</button>'''
assert old_infra_btn in html, 'old_infra_btn not found'
html = html.replace(old_infra_btn, new_infra_btn)

# Temp input
old_temp_input = '<input class="w-full h-10 px-space-md pr-12 rounded-lg bg-surface-container-high border border-outline-variant/50 text-on-surface font-body-md text-body-md focus:border-primary focus:outline-none transition-colors" type="text" value="29.50"/>'
new_temp_input = '<input id="inputScenarioTemp" class="w-full h-10 px-space-md pr-12 rounded-lg bg-surface-container-high border border-outline-variant/50 text-on-surface font-body-md text-body-md focus:border-primary focus:outline-none transition-colors" type="number" step="0.1" value="29.50"/>'
assert old_temp_input in html, 'old_temp_input not found'
html = html.replace(old_temp_input, new_temp_input)

# Month select
old_month_select = '<select class="w-full h-10 px-space-md pr-8 rounded-lg bg-surface-container-high border border-outline-variant/50 text-on-surface font-body-md text-body-md appearance-none focus:border-primary focus:outline-none transition-colors cursor-pointer">'
new_month_select = '<select id="selectEvalMonth" class="w-full h-10 px-space-md pr-8 rounded-lg bg-surface-container-high border border-outline-variant/50 text-on-surface font-body-md text-body-md appearance-none focus:border-primary focus:outline-none transition-colors cursor-pointer">'
assert old_month_select in html, 'old_month_select not found'
html = html.replace(old_month_select, new_month_select)

# ENSO buttons
old_enso = '''<button class="flex-1 py-1.5 px-2 rounded bg-tertiary/20 border border-tertiary/40 text-tertiary font-label-md text-label-md font-semibold text-center" type="button">
                El Niño
              </button>
<button class="flex-1 py-1.5 px-2 rounded text-on-surface-variant hover:text-on-surface font-label-md text-label-md font-medium text-center" type="button">
                Neutral
              </button>
<button class="flex-1 py-1.5 px-2 rounded text-on-surface-variant hover:text-on-surface font-label-md text-label-md font-medium text-center" type="button">
                La Niña
              </button>'''

new_enso = '''<button id="btnEnsoElNino" class="flex-1 py-1.5 px-2 rounded bg-tertiary/20 border border-tertiary/40 text-tertiary font-label-md text-label-md font-semibold text-center" type="button">
                El Niño
              </button>
<button id="btnEnsoNeutral" class="flex-1 py-1.5 px-2 rounded text-on-surface-variant hover:text-on-surface font-label-md text-label-md font-medium text-center" type="button">
                Neutral
              </button>
<button id="btnEnsoLaNina" class="flex-1 py-1.5 px-2 rounded text-on-surface-variant hover:text-on-surface font-label-md text-label-md font-medium text-center" type="button">
                La Niña
              </button>'''
assert old_enso in html, 'old_enso not found'
html = html.replace(old_enso, new_enso)

# File upload area & button
old_upload = '''<!-- Drag & Drop Area -->
<div class="border border-dashed border-outline-variant/80 rounded-xl p-space-md bg-surface-container-high/40 flex flex-col items-center justify-center text-center gap-space-sm hover:border-primary/60 transition-colors h-full min-h-[148px]">
<div class="w-10 h-10 rounded-full bg-surface-container flex items-center justify-center border border-outline-variant/40">
<span class="material-symbols-outlined text-primary text-[20px]">cloud_upload</span>
</div>
<div class="flex flex-col">
<span class="font-label-lg text-label-lg text-on-surface font-medium">Upload Infrastructure Image</span>
<span class="font-body-sm text-body-sm text-on-surface-variant">Supported formats: JPG, PNG • Max 15MB</span>
</div>
<button class="px-space-md py-1 rounded border border-primary/50 text-primary hover:bg-primary/10 font-label-md text-label-md transition-colors" type="button">
            Browse Image File
          </button>
</div>'''

new_upload = '''<!-- Drag & Drop Area -->
<input id="fileInput" type="file" accept="image/jpeg,image/png,image/jpg" class="hidden" />
<div id="dropZone" class="border border-dashed border-outline-variant/80 rounded-xl p-space-md bg-surface-container-high/40 flex flex-col items-center justify-center text-center gap-space-sm hover:border-primary/60 transition-colors h-full min-h-[148px] cursor-pointer">
<div class="w-10 h-10 rounded-full bg-surface-container flex items-center justify-center border border-outline-variant/40">
<span class="material-symbols-outlined text-primary text-[20px]">cloud_upload</span>
</div>
<div class="flex flex-col">
<span id="uploadLabel" class="font-label-lg text-label-lg text-on-surface font-medium">Upload Infrastructure Image</span>
<span id="uploadSub" class="font-body-sm text-body-sm text-on-surface-variant">Supported formats: JPG, PNG • Max 15MB</span>
</div>
<button id="btnBrowse" class="px-space-md py-1 rounded border border-primary/50 text-primary hover:bg-primary/10 font-label-md text-label-md transition-colors" type="button">
            Browse Image File
          </button>
</div>'''
assert old_upload in html, 'old_upload not found'
html = html.replace(old_upload, new_upload)

# Submit button & feedback alert container
old_btn = '''<!-- Submit CTA Button -->
<button class="w-full py-3 px-space-lg rounded-xl bg-primary text-on-primary hover:bg-primary-fixed-dim font-headline-sm text-headline-sm font-semibold flex items-center justify-center gap-space-sm transition-all shadow-md" type="button">
<span class="material-symbols-outlined text-[20px]">document_scanner</span>
<span>Analyze Infrastructure</span>
</button>'''

new_btn = '''<!-- Submit CTA Button -->
<div id="statusBanner" class="hidden py-2 px-space-md rounded-lg text-body-sm mb-1"></div>
<button id="btnAnalyze" class="w-full py-3 px-space-lg rounded-xl bg-primary text-on-primary hover:bg-primary-fixed-dim font-headline-sm text-headline-sm font-semibold flex items-center justify-center gap-space-sm transition-all shadow-md disabled:opacity-50 disabled:cursor-not-allowed" type="button">
<span id="analyzeIcon" class="material-symbols-outlined text-[20px]">document_scanner</span>
<span id="analyzeText">Analyze Infrastructure</span>
</button>'''
assert old_btn in html, 'old_btn not found'
html = html.replace(old_btn, new_btn)

# Section 2 Cards:
old_card1 = '''<div class="my-space-sm">
<div class="font-headline-lg text-headline-lg text-on-surface font-semibold tracking-tight">Road</div>
<div class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Flexible Bituminous Surface</div>
</div>
<div class="flex items-center gap-1.5 pt-space-xs border-t border-outline-variant/30">
<span class="font-label-md text-label-md text-on-surface-variant">Segment:</span>
<span class="font-label-md text-label-md text-on-surface font-medium">Road Pavement</span>
</div>'''

new_card1 = '''<div class="my-space-sm">
<div id="cardInfraVal" class="font-headline-lg text-headline-lg text-on-surface font-semibold tracking-tight">Road</div>
<div id="cardInfraSub" class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Flexible Bituminous Surface</div>
</div>
<div class="flex items-center gap-1.5 pt-space-xs border-t border-outline-variant/30">
<span class="font-label-md text-label-md text-on-surface-variant">Segment:</span>
<span id="cardInfraSeg" class="font-label-md text-label-md text-on-surface font-medium">Road Pavement</span>
</div>'''
assert old_card1 in html, 'old_card1 not found'
html = html.replace(old_card1, new_card1)

old_card2 = '''<div class="my-space-sm">
<div class="font-headline-lg text-headline-lg text-on-surface font-semibold tracking-tight">Crack</div>
<div class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Surface Discontinuity</div>
</div>
<div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
<span class="font-label-md text-label-md text-on-surface-variant">Model Confidence</span>
<span class="font-code-md text-code-md text-secondary font-semibold">58% (0.58)</span>
</div>'''

new_card2 = '''<div class="my-space-sm">
<div id="cardCondVal" class="font-headline-lg text-headline-lg text-on-surface font-semibold tracking-tight">Crack</div>
<div id="cardCondSub" class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Surface Discontinuity</div>
</div>
<div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
<span class="font-label-md text-label-md text-on-surface-variant">Model Confidence</span>
<span id="cardCondConf" class="font-code-md text-code-md text-secondary font-semibold">58% (0.58)</span>
</div>'''
assert old_card2 in html, 'old_card2 not found'
html = html.replace(old_card2, new_card2)

old_card3 = '''<div class="my-space-sm">
<div class="font-headline-lg text-headline-lg text-tertiary font-semibold tracking-tight">+6.43 °C</div>
<div class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Significant May Thermal Departure</div>
</div>
<div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
<span class="font-label-md text-label-md text-on-surface-variant">Evaluation Baseline</span>
<span class="px-2 py-0.5 rounded bg-tertiary/15 text-tertiary font-label-sm text-label-sm font-semibold uppercase">Strong Positive</span>
</div>'''

new_card3 = '''<div class="my-space-sm">
<div id="cardAnomalyVal" class="font-headline-lg text-headline-lg text-tertiary font-semibold tracking-tight">+6.43 °C</div>
<div id="cardAnomalySub" class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Significant May Thermal Departure</div>
</div>
<div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
<span class="font-label-md text-label-md text-on-surface-variant">Evaluation Baseline</span>
<span id="cardAnomalyBadge" class="px-2 py-0.5 rounded bg-tertiary/15 text-tertiary font-label-sm text-label-sm font-semibold uppercase">Strong Positive</span>
</div>'''
assert old_card3 in html, 'old_card3 not found'
html = html.replace(old_card3, new_card3)

old_card4 = '''<div class="my-space-sm">
<div class="flex items-baseline gap-1.5">
<span class="font-headline-xl text-headline-xl text-tertiary font-bold tracking-tight">78</span>
<span class="font-headline-sm text-headline-sm text-on-surface-variant">/ 100</span>
</div>
<div class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Project-defined scenario indicator</div>
</div>
<div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
<span class="font-label-md text-label-md text-on-surface-variant">Indicator Range</span>
<span class="px-2 py-0.5 rounded bg-tertiary/20 text-tertiary font-label-sm text-label-sm font-semibold">High Level 4</span>
</div>'''

new_card4 = '''<div class="my-space-sm">
<div class="flex items-baseline gap-1.5">
<span id="cardScoreVal" class="font-headline-xl text-headline-xl text-tertiary font-bold tracking-tight">78</span>
<span class="font-headline-sm text-headline-sm text-on-surface-variant">/ 100</span>
</div>
<div class="font-body-sm text-body-sm text-on-surface-variant mt-0.5">Project-defined scenario indicator</div>
</div>
<div class="flex items-center justify-between pt-space-xs border-t border-outline-variant/30">
<span class="font-label-md text-label-md text-on-surface-variant">Indicator Range</span>
<span id="cardScoreRange" class="px-2 py-0.5 rounded bg-tertiary/20 text-tertiary font-label-sm text-label-sm font-semibold">High Level 4</span>
</div>'''
assert old_card4 in html, 'old_card4 not found'
html = html.replace(old_card4, new_card4)

# Section 3: Visual Detection Images
old_images = '''<!-- Left Panel: Raw Input Image -->
<div class="flex flex-col gap-space-xs">
<div class="flex items-center justify-between px-space-xs">
<span class="font-label-md text-label-md text-on-surface uppercase tracking-wider font-semibold">Input Image</span>
<span class="font-label-sm text-label-sm text-on-surface-variant">Uploaded Pavement Segment</span>
</div>
<div class="relative w-full aspect-video rounded-lg overflow-hidden bg-surface-container-lowest border border-outline-variant/50 group">
<img class="w-full h-full object-cover" data-alt="Close-up photorealistic top-down view of worn asphalt road pavement with rough aggregate texture and a dark visible longitudinal structural crack running through the center, soft diffused natural daylight, muted charcoal tones with subtle purple tint, high civil engineering inspection fidelity" src="https://lh3.googleusercontent.com/aida-public/AB6AXuDaWSJyxV0iZ7rUC0kuXALuBXeDVACKr1StZni8Vnp9VNQafW6U0vk0R1REpMmlFIQNSgdH-njHOB_x5VGrja8H0bPwxtHJB8Sd2eN3fWW0NPtW4o4avZcwWsIVw0uDf9DlROQNkLwkRIanG7yfCFd9Que9wfO1YD7S1eFVu59FO2gToKgcY5xsnyORMLWE8HGiU07o_BtC_ySRUihPXn7uboasX9EtAR5eh_h0BEg"/>
<div class="absolute bottom-3 left-3 px-space-sm py-1 rounded bg-surface-container-lowest/80 backdrop-blur border border-outline-variant/40 flex items-center gap-1.5">
<span class="w-2 h-2 rounded-full bg-secondary"></span>
<span class="font-label-sm text-label-sm text-on-surface">Raw Input Photo</span>
</div>
</div>
</div>
<!-- Right Panel: YOLO Detection Result -->
<div class="flex flex-col gap-space-xs">
<div class="flex items-center justify-between px-space-xs">
<span class="font-label-md text-label-md text-on-surface uppercase tracking-wider font-semibold">YOLO Detection Result</span>
<span class="font-label-sm text-label-sm text-secondary">Annotated Output</span>
</div>
<div class="relative w-full aspect-video rounded-lg overflow-hidden bg-surface-container-lowest border border-outline-variant/50 group">
<img class="w-full h-full object-cover" data-alt="Annotated engineering inspection photo of asphalt road pavement with a single precision bounding box rendered around a structural pavement crack, labeled Crack 0.58 in clean typography, muted atmospheric plum and charcoal styling, high resolution CV validation output" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAB9NxsV3VkauP0DT3bEacwkNy5nBSy2dUe5y3kTtYlGRF1vOxQdMXkfaWwJZcsVjtnaRjmdM7dx5-OJX-gxCWt-2Gg-gBulHLuCioZQEC6stDG7GbsG52lASGFjfk1r9GQjkCvSESh4Hfeohgva8bCr2J3s4szYa5Dewz_wv8k298xcxLrnTCfOC1CFVC4P650JP3_69qBO2FI1D-ibFGkqKVx-w-K1U3r6vROoYI"/>
<!-- Overlaid Clean YOLO Bounding Box & Label -->
<div class="absolute inset-0 pointer-events-none p-6 flex items-center justify-center">
<div class="w-3/5 h-1/2 border-2 border-secondary/90 bg-secondary/10 rounded-sm relative flex flex-col justify-start">
<div class="absolute -top-6 left-0 px-2 py-0.5 bg-secondary text-on-secondary font-code-md text-code-md font-semibold rounded-t-sm flex items-center gap-1">
<span>Crack</span>
<span class="opacity-90">0.58</span>
</div>
</div>
</div>
<!-- Corner Badges -->
<div class="absolute bottom-3 right-3 px-space-sm py-1 rounded bg-surface-container-lowest/80 backdrop-blur border border-secondary/40 flex items-center gap-1.5">
<span class="material-symbols-outlined text-secondary text-[14px]">check_circle</span>
<span class="font-label-sm text-label-sm text-secondary font-medium">1 Detection</span>
</div>
</div>
</div>'''

new_images = '''<!-- Left Panel: Raw Input Image -->
<div class="flex flex-col gap-space-xs">
<div class="flex items-center justify-between px-space-xs">
<span class="font-label-md text-label-md text-on-surface uppercase tracking-wider font-semibold">Input Image</span>
<span id="rawInputSubtitle" class="font-label-sm text-label-sm text-on-surface-variant">Uploaded Pavement Segment</span>
</div>
<div class="relative w-full aspect-video rounded-lg overflow-hidden bg-surface-container-lowest border border-outline-variant/50 group flex items-center justify-center">
<img id="imgRawInput" class="w-full h-full object-cover" data-alt="Input Image" src="https://lh3.googleusercontent.com/aida-public/AB6AXuDaWSJyxV0iZ7rUC0kuXALuBXeDVACKr1StZni8Vnp9VNQafW6U0vk0R1REpMmlFIQNSgdH-njHOB_x5VGrja8H0bPwxtHJB8Sd2eN3fWW0NPtW4o4avZcwWsIVw0uDf9DlROQNkLwkRIanG7yfCFd9Que9wfO1YD7S1eFVu59FO2gToKgcY5xsnyORMLWE8HGiU07o_BtC_ySRUihPXn7uboasX9EtAR5eh_h0BEg"/>
<div class="absolute bottom-3 left-3 px-space-sm py-1 rounded bg-surface-container-lowest/80 backdrop-blur border border-outline-variant/40 flex items-center gap-1.5">
<span class="w-2 h-2 rounded-full bg-secondary"></span>
<span class="font-label-sm text-label-sm text-on-surface">Raw Input Photo</span>
</div>
</div>
</div>
<!-- Right Panel: YOLO Detection Result -->
<div class="flex flex-col gap-space-xs">
<div class="flex items-center justify-between px-space-xs">
<span class="font-label-md text-label-md text-on-surface uppercase tracking-wider font-semibold">YOLO Detection Result</span>
<span class="font-label-sm text-label-sm text-secondary">Annotated Output</span>
</div>
<div class="relative w-full aspect-video rounded-lg overflow-hidden bg-surface-container-lowest border border-outline-variant/50 group flex items-center justify-center">
<img id="imgAnnotated" class="w-full h-full object-cover" data-alt="Annotated YOLO Result" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAB9NxsV3VkauP0DT3bEacwkNy5nBSy2dUe5y3kTtYlGRF1vOxQdMXkfaWwJZcsVjtnaRjmdM7dx5-OJX-gxCWt-2Gg-gBulHLuCioZQEC6stDG7GbsG52lASGFjfk1r9GQjkCvSESh4Hfeohgva8bCr2J3s4szYa5Dewz_wv8k298xcxLrnTCfOC1CFVC4P650JP3_69qBO2FI1D-ibFGkqKVx-w-K1U3r6vROoYI"/>
<!-- Corner Badges -->
<div class="absolute bottom-3 right-3 px-space-sm py-1 rounded bg-surface-container-lowest/80 backdrop-blur border border-secondary/40 flex items-center gap-1.5">
<span class="material-symbols-outlined text-secondary text-[14px]">check_circle</span>
<span id="badgeDetectionCount" class="font-label-sm text-label-sm text-secondary font-medium">1 Detection</span>
</div>
</div>
</div>'''
assert old_images in html, 'old_images not found'
html = html.replace(old_images, new_images)

# Detection metrics readout bar
old_det_bar = '''<!-- Detection Metrics Readout Bar -->
<div class="grid grid-cols-1 md:grid-cols-3 gap-space-md p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40">
<div class="flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Detected Condition</span>
<span class="font-headline-sm text-headline-sm text-on-surface font-semibold">Crack</span>
<span class="font-body-sm text-body-sm text-on-surface-variant">Surface Discontinuity</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Confidence Score</span>
<span class="font-headline-sm text-headline-sm text-secondary font-semibold">58% (0.58)</span>
<span class="font-body-sm text-body-sm text-on-surface-variant">YOLO Model Probability</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Number of Detections</span>
<span class="font-headline-sm text-headline-sm text-primary font-semibold">1 Feature</span>
<span class="font-body-sm text-body-sm text-on-surface-variant">Discrete Feature Bounded</span>
</div>
</div>'''

new_det_bar = '''<!-- Detection Metrics Readout Bar -->
<div class="grid grid-cols-1 md:grid-cols-3 gap-space-md p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40">
<div class="flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Detected Condition</span>
<span id="readoutConditionVal" class="font-headline-sm text-headline-sm text-on-surface font-semibold">Crack</span>
<span id="readoutConditionSub" class="font-body-sm text-body-sm text-on-surface-variant">Surface Discontinuity</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Confidence Score</span>
<span id="readoutConfVal" class="font-headline-sm text-headline-sm text-secondary font-semibold">58% (0.58)</span>
<span class="font-body-sm text-body-sm text-on-surface-variant">YOLO Model Probability</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Number of Detections</span>
<span id="readoutCountVal" class="font-headline-sm text-headline-sm text-primary font-semibold">1 Feature</span>
<span class="font-body-sm text-body-sm text-on-surface-variant">Discrete Feature Bounded</span>
</div>
</div>'''
assert old_det_bar in html, 'old_det_bar not found'
html = html.replace(old_det_bar, new_det_bar)

# Section 4: Environmental Condition
old_env_sec = '''<!-- 4 Metrics Row -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-space-md mb-space-lg">
<!-- Metric 1 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
<span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Scenario Air Temperature</span>
<div class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">29.50 °C</div>
<span class="font-body-sm text-body-sm text-on-surface-variant">Ambient atmospheric input</span>
</div>
<!-- Metric 2 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
<span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Historical Monthly Reference</span>
<div class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">23.07 °C</div>
<span class="font-body-sm text-body-sm text-on-surface-variant">India May baseline 2021–2025</span>
</div>
<!-- Metric 3 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
<span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Temperature Anomaly</span>
<div class="my-space-xs font-headline-md text-headline-md text-tertiary font-semibold tracking-tight">+6.43 °C</div>
<span class="font-body-sm text-body-sm text-on-surface-variant">Positive thermal departure</span>
</div>
<!-- Metric 4 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
<span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Anomaly Category</span>
<div class="my-space-xs flex items-center">
<span class="px-2 py-1 rounded bg-tertiary/20 text-tertiary font-label-lg text-label-lg font-bold">Strong Positive Anomaly</span>
</div>
<span class="font-body-sm text-body-sm text-on-surface-variant">High positive departure</span>
</div>
</div>'''

new_env_sec = '''<!-- 4 Metrics Row -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-space-md mb-space-lg">
<!-- Metric 1 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
<span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Scenario Air Temperature</span>
<div id="envScenarioVal" class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">29.50 °C</div>
<span class="font-body-sm text-body-sm text-on-surface-variant">Ambient atmospheric input</span>
</div>
<!-- Metric 2 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
<span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Historical Monthly Reference</span>
<div id="envRefVal" class="my-space-xs font-headline-md text-headline-md text-on-surface font-semibold tracking-tight">23.07 °C</div>
<span id="envRefSub" class="font-body-sm text-body-sm text-on-surface-variant">India May baseline 2021–2025</span>
</div>
<!-- Metric 3 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
<span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Temperature Anomaly</span>
<div id="envAnomalyVal" class="my-space-xs font-headline-md text-headline-md text-tertiary font-semibold tracking-tight">+6.43 °C</div>
<span id="envAnomalySub" class="font-body-sm text-body-sm text-on-surface-variant">Positive thermal departure</span>
</div>
<!-- Metric 4 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col justify-between">
<span class="font-label-sm text-label-sm uppercase tracking-wider text-on-surface-variant">Anomaly Category</span>
<div class="my-space-xs flex items-center">
<span id="envCategoryBadge" class="px-2 py-1 rounded bg-tertiary/20 text-tertiary font-label-lg text-label-lg font-bold">Strong Positive Anomaly</span>
</div>
<span id="envCategorySub" class="font-body-sm text-body-sm text-on-surface-variant">High positive departure</span>
</div>
</div>'''
assert old_env_sec in html, 'old_env_sec not found'
html = html.replace(old_env_sec, new_env_sec)

# Formula banner
old_formula = '''<code class="font-code-md text-code-md text-on-surface bg-surface-container-high px-2 py-0.5 rounded">
          Scenario Air Temp (29.50°C) − Historical Reference (23.07°C) = Temperature Anomaly (+6.43°C)
        </code>
</div>
<span class="font-label-sm text-label-sm text-secondary font-medium">ΔT = +6.43 °C Recorded</span>'''

new_formula = '''<code id="formulaCode" class="font-code-md text-code-md text-on-surface bg-surface-container-high px-2 py-0.5 rounded">
          Scenario Air Temp (29.50°C) − Historical Reference (23.07°C) = Temperature Anomaly (+6.43°C)
        </code>
</div>
<span id="formulaDeltaBadge" class="font-label-sm text-label-sm text-secondary font-medium">ΔT = +6.43 °C Recorded</span>'''
assert old_formula in html, 'old_formula not found'
html = html.replace(old_formula, new_formula)

# Comparative bar chart
old_chart = '''<!-- Comparative Temperature Visual Bar Chart -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 mb-space-md flex flex-col gap-space-md">
<div class="flex items-center justify-between">
<span class="font-label-md text-label-md text-on-surface font-semibold uppercase tracking-wider">Comparative Thermal Departure (May)</span>
<span class="font-body-sm text-body-sm text-on-surface-variant">Unit: Degrees Celsius (°C)</span>
</div>
<div class="flex flex-col gap-space-sm">
<!-- Baseline Bar -->
<div class="flex flex-col gap-1">
<div class="flex items-center justify-between font-label-sm text-label-sm">
<span class="text-on-surface-variant">Historical Monthly Reference (2021–2025 Baseline)</span>
<span class="text-on-surface font-code-md">23.07 °C</span>
</div>
<div class="w-full h-4 rounded bg-surface-container-lowest overflow-hidden">
<div class="h-full bg-outline-variant rounded transition-all duration-500" style="width: 65%;"></div>
</div>
</div>
<!-- Scenario Bar with Departure Overlay -->
<div class="flex flex-col gap-1">
<div class="flex items-center justify-between font-label-sm text-label-sm">
<span class="text-on-surface">Scenario Air Temperature (Simulated Period)</span>
<span class="text-tertiary font-code-md font-semibold">29.50 °C (+6.43 °C Delta)</span>
</div>
<div class="w-full h-4 rounded bg-surface-container-lowest overflow-hidden flex">
<div class="h-full bg-outline-variant rounded-l transition-all duration-500" style="width: 65%;"></div>
<div class="h-full bg-tertiary rounded-r transition-all duration-500" style="width: 18%;"></div>
</div>
</div>
</div>
</div>'''

new_chart = '''<!-- Comparative Temperature Visual Bar Chart -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 mb-space-md flex flex-col gap-space-md">
<div class="flex items-center justify-between">
<span id="chartTitleMonth" class="font-label-md text-label-md text-on-surface font-semibold uppercase tracking-wider">Comparative Thermal Departure (May)</span>
<span class="font-body-sm text-body-sm text-on-surface-variant">Unit: Degrees Celsius (°C)</span>
</div>
<div class="flex flex-col gap-space-sm">
<!-- Baseline Bar -->
<div class="flex flex-col gap-1">
<div class="flex items-center justify-between font-label-sm text-label-sm">
<span>Historical Monthly Reference (2021–2025 Baseline)</span>
<span id="chartRefVal" class="text-on-surface font-code-md">23.07 °C</span>
</div>
<div class="w-full h-4 rounded bg-surface-container-lowest overflow-hidden">
<div id="chartRefBar" class="h-full bg-outline-variant rounded transition-all duration-500" style="width: 65%;"></div>
</div>
</div>
<!-- Scenario Bar with Departure Overlay -->
<div class="flex flex-col gap-1">
<div class="flex items-center justify-between font-label-sm text-label-sm">
<span class="text-on-surface">Scenario Air Temperature (Simulated Period)</span>
<span id="chartScenVal" class="text-tertiary font-code-md font-semibold">29.50 °C (+6.43 °C Delta)</span>
</div>
<div class="w-full h-4 rounded bg-surface-container-lowest overflow-hidden flex">
<div id="chartScenBaseBar" class="h-full bg-outline-variant rounded-l transition-all duration-500" style="width: 65%;"></div>
<div id="chartScenDeltaBar" class="h-full bg-tertiary rounded-r transition-all duration-500" style="width: 18%;"></div>
</div>
</div>
</div>
</div>'''
assert old_chart in html, 'old_chart not found'
html = html.replace(old_chart, new_chart)

# Section 5: Score Header & Big Readout
old_score_sec = '''<div class="flex items-center gap-space-sm">
<span class="px-space-md py-1 rounded-full bg-tertiary/20 border border-tertiary/40 text-tertiary font-label-lg text-label-lg font-bold">
          Score: 78 / 100
        </span>
</div>
</div>
<div class="grid grid-cols-1 lg:grid-cols-12 gap-gutter-lg mb-space-lg">
<!-- Left Big Metric Block -->
<div class="lg:col-span-4 p-space-lg rounded-xl bg-surface-container-high border border-outline-variant/50 flex flex-col items-center justify-center text-center">
<span class="font-label-md text-label-md text-on-surface-variant uppercase tracking-wider mb-space-xs">Scenario Indicator Score</span>
<div class="font-headline-xl text-[48px] leading-tight text-tertiary font-bold tracking-tight mb-space-xs">
          78<span class="text-headline-md text-on-surface-variant font-normal"> / 100</span>
</div>
<span class="px-space-md py-1 rounded bg-tertiary text-on-tertiary font-label-md text-label-md font-semibold mb-space-sm">
          High Scenario Indicator Level 4
        </span>
<span class="font-body-sm text-body-sm text-on-surface-variant">Synthesized Environmental Stress Load</span>
</div>'''

new_score_sec = '''<div class="flex items-center gap-space-sm">
<span id="scoreHeaderBadge" class="px-space-md py-1 rounded-full bg-tertiary/20 border border-tertiary/40 text-tertiary font-label-lg text-label-lg font-bold">
          Score: 78 / 100
        </span>
</div>
</div>
<div class="grid grid-cols-1 lg:grid-cols-12 gap-gutter-lg mb-space-lg">
<!-- Left Big Metric Block -->
<div class="lg:col-span-4 p-space-lg rounded-xl bg-surface-container-high border border-outline-variant/50 flex flex-col items-center justify-center text-center">
<span class="font-label-md text-label-md text-on-surface-variant uppercase tracking-wider mb-space-xs">Scenario Indicator Score</span>
<div id="scoreBigVal" class="font-headline-xl text-[48px] leading-tight text-tertiary font-bold tracking-tight mb-space-xs">
          78<span class="text-headline-md text-on-surface-variant font-normal"> / 100</span>
</div>
<span id="scoreBigLabelBadge" class="px-space-md py-1 rounded bg-tertiary text-on-tertiary font-label-md text-label-md font-semibold mb-space-sm">
          High Scenario Indicator Level 4
        </span>
<span class="font-body-sm text-body-sm text-on-surface-variant">Synthesized Environmental Stress Load</span>
</div>'''
assert old_score_sec in html, 'old_score_sec not found'
html = html.replace(old_score_sec, new_score_sec)

# Scale segment ranges bar
old_scale_bar = '''<div class="grid grid-cols-4 gap-1.5 h-7">
<div class="rounded-l bg-surface-container-highest border border-outline-variant/40 flex items-center justify-center font-label-sm text-label-sm text-on-surface-variant">
              0–24 Low
            </div>
<div class="bg-surface-container-highest border border-outline-variant/40 flex items-center justify-center font-label-sm text-label-sm text-on-surface-variant">
              25–49 Moderate
            </div>
<div class="bg-surface-container-highest border border-outline-variant/40 flex items-center justify-center font-label-sm text-label-sm text-on-surface-variant">
              50–74 Elevated
            </div>
<div class="rounded-r bg-tertiary text-on-tertiary font-semibold flex items-center justify-center font-label-sm text-label-sm shadow-sm">
              75–100 High (78)
            </div>
</div>'''

new_scale_bar = '''<div id="scaleRangeBar" class="grid grid-cols-4 gap-1.5 h-7">
<div id="seg0" class="rounded-l bg-surface-container-highest border border-outline-variant/40 flex items-center justify-center font-label-sm text-label-sm text-on-surface-variant">0–24 Low</div>
<div id="seg1" class="bg-surface-container-highest border border-outline-variant/40 flex items-center justify-center font-label-sm text-label-sm text-on-surface-variant">25–49 Moderate</div>
<div id="seg2" class="bg-surface-container-highest border border-outline-variant/40 flex items-center justify-center font-label-sm text-label-sm text-on-surface-variant">50–74 Elevated</div>
<div id="seg3" class="rounded-r bg-tertiary text-on-tertiary font-semibold flex items-center justify-center font-label-sm text-label-sm shadow-sm">75–100 High (78)</div>
</div>'''
assert old_scale_bar in html, 'old_scale_bar not found'
html = html.replace(old_scale_bar, new_scale_bar)

old_scale_title = '''<div class="flex items-center justify-between font-label-sm text-label-sm text-on-surface-variant mb-1">
<span>Assessment Scale Ranges</span>
<span class="text-tertiary font-semibold">Current Value: 78 (High Segment)</span>
</div>'''
new_scale_title = '''<div class="flex items-center justify-between font-label-sm text-label-sm text-on-surface-variant mb-1">
<span>Assessment Scale Ranges</span>
<span id="scaleRangeCurrentVal" class="text-tertiary font-semibold">Current Value: 78 (High Segment)</span>
</div>'''
assert old_scale_title in html, 'old_scale_title not found'
html = html.replace(old_scale_title, new_scale_title)

# Contributing factors breakdown
old_factors = '''<!-- Contributing Factors Breakdown -->
<div class="grid grid-cols-1 md:grid-cols-3 gap-space-sm pt-space-xs">
<div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant">Visible Condition</span>
<span class="font-label-lg text-label-lg text-primary font-semibold">Detected Crack</span>
<span class="font-code-md text-code-md text-on-surface-variant">Discontinuity (Conf: 58%)</span>
</div>
<div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant">Temperature Anomaly</span>
<span class="font-label-lg text-label-lg text-tertiary font-semibold">+6.43 °C Departure</span>
<span class="font-code-md text-code-md text-on-surface-variant">Strong Positive Range</span>
</div>
<div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant">ENSO Macro Context</span>
<span class="font-label-lg text-label-lg text-secondary font-semibold">El Niño Phase Active</span>
<span class="font-code-md text-code-md text-on-surface-variant">Macro Thermal Overlay</span>
</div>
</div>'''

new_factors = '''<!-- Contributing Factors Breakdown -->
<div class="grid grid-cols-1 md:grid-cols-3 gap-space-sm pt-space-xs">
<div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant">Visible Condition</span>
<span id="factorVisVal" class="font-label-lg text-label-lg text-primary font-semibold">Detected Crack</span>
<span id="factorVisSub" class="font-code-md text-code-md text-on-surface-variant">Discontinuity (Conf: 58%)</span>
</div>
<div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant">Temperature Anomaly</span>
<span id="factorAnomalyVal" class="font-label-lg text-label-lg text-tertiary font-semibold">+6.43 °C Departure</span>
<span id="factorAnomalySub" class="font-code-md text-code-md text-on-surface-variant">Strong Positive Range</span>
</div>
<div class="p-space-sm rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-0.5">
<span class="font-label-sm text-label-sm text-on-surface-variant">ENSO Macro Context</span>
<span id="factorEnsoVal" class="font-label-lg text-label-lg text-secondary font-semibold">El Niño Phase Active</span>
<span id="factorEnsoSub" class="font-code-md text-code-md text-on-surface-variant">Macro Thermal Overlay</span>
</div>
</div>'''
assert old_factors in html, 'old_factors not found'
html = html.replace(old_factors, new_factors)

# Section 6: Effects & ENSO Context
old_effects = '''<div class="flex flex-col gap-space-md">
<!-- Active Defect Effect: Road Crack -->
<div class="p-space-md rounded-lg bg-surface-container-high border-l-2 border-primary border-outline-variant/40 flex flex-col gap-space-xs">
<div class="flex items-center gap-space-xs text-primary font-label-md text-label-md uppercase tracking-wider font-semibold">
<span class="material-symbols-outlined text-[16px]">emergency</span>
<span>Road — Crack (Active Detected Condition)</span>
</div>
<p class="font-body-sm text-body-sm text-on-surface leading-relaxed">
              Temperature variation can contribute to thermal expansion and contraction of pavement materials and may influence further crack development depending on material and environmental conditions.
            </p>
</div>
<!-- Reference Defect: Road Pothole -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex flex-col gap-space-xs opacity-90">
<div class="flex items-center gap-space-xs text-on-surface-variant font-label-md text-label-md uppercase tracking-wider font-semibold">
<span class="material-symbols-outlined text-[16px]">history_edu</span>
<span>Road — Pothole (Contextual Reference)</span>
</div>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
              Elevated temperature may contribute to asphalt softening and thermal expansion, potentially increasing susceptibility to further surface deformation, rutting or deterioration around existing damage.
            </p>
</div>
</div>'''

new_effects = '''<div id="effectsContainer" class="flex flex-col gap-space-md">
<!-- Active Defect Effect: Road Crack -->
<div class="p-space-md rounded-lg bg-surface-container-high border-l-2 border-primary border-outline-variant/40 flex flex-col gap-space-xs">
<div class="flex items-center gap-space-xs text-primary font-label-md text-label-md uppercase tracking-wider font-semibold">
<span class="material-symbols-outlined text-[16px]">emergency</span>
<span id="effectsActiveHeader">Road — Crack (Active Detected Condition)</span>
</div>
<p id="effectsActiveText" class="font-body-sm text-body-sm text-on-surface leading-relaxed">
              Temperature variation can contribute to thermal expansion and contraction of pavement materials and may influence further crack development depending on material and environmental conditions.
            </p>
</div>
</div>'''
assert old_effects in html, 'old_effects not found'
html = html.replace(old_effects, new_effects)

# ENSO Context block
old_enso_block = '''<div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg flex flex-col justify-between shadow-md">
<div>
<div class="flex items-center justify-between pb-space-md border-b border-outline-variant/40 mb-space-md">
<div class="flex items-center gap-space-sm">
<span class="material-symbols-outlined text-secondary text-[20px]">public</span>
<h2 class="font-headline-sm text-headline-sm text-on-surface font-semibold">ENSO / El Niño Context</h2>
</div>
<span class="px-2 py-0.5 rounded bg-tertiary/20 text-tertiary font-label-sm text-label-sm font-semibold uppercase">
            Active Phase: El Niño
          </span>
</div>
<p class="font-body-sm text-body-sm text-on-surface leading-relaxed mb-space-md">
          El Niño provides broader climate context that may influence regional temperature and weather patterns. It is not treated as the direct cause of the detected infrastructure condition.
        </p>'''

new_enso_block = '''<div class="bg-surface-container rounded-xl border border-outline-variant/60 p-space-lg flex flex-col justify-between shadow-md">
<div>
<div class="flex items-center justify-between pb-space-md border-b border-outline-variant/40 mb-space-md">
<div class="flex items-center gap-space-sm">
<span class="material-symbols-outlined text-secondary text-[20px]">public</span>
<h2 class="font-headline-sm text-headline-sm text-on-surface font-semibold">ENSO / El Niño Context</h2>
</div>
<span id="ensoActiveBadge" class="px-2 py-0.5 rounded bg-tertiary/20 text-tertiary font-label-sm text-label-sm font-semibold uppercase">
            Active Phase: El Niño
          </span>
</div>
<p id="ensoBodyText" class="font-body-sm text-body-sm text-on-surface leading-relaxed mb-space-md">
          El Niño provides broader climate context that may influence regional temperature and weather patterns. It is not treated as the direct cause of the detected infrastructure condition.
        </p>'''
assert old_enso_block in html, 'old_enso_block not found'
html = html.replace(old_enso_block, new_enso_block)

# Section 7: Recommended Checklist Cards
old_checklist = '''<!-- 4 Checklist Cards Grid -->
<div class="grid grid-cols-1 md:grid-cols-2 gap-space-md mb-space-md">
<!-- Item 1 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors">
<div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
<span class="material-symbols-outlined text-secondary text-[18px]">check</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-headline-sm text-headline-sm text-on-surface font-medium">Inspect crack progression</span>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
            Inspect and monitor crack progression along wheel paths and high-shear pavement transitions.
          </p>
</div>
</div>
<!-- Item 2 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors">
<div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
<span class="material-symbols-outlined text-secondary text-[18px]">check</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-headline-sm text-headline-sm text-on-surface font-medium">Apply crack sealing or pavement repair</span>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
            Apply appropriate crack sealing or pavement repair practices using elastomer or polymeric crack sealant.
          </p>
</div>
</div>
<!-- Item 3 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors">
<div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
<span class="material-symbols-outlined text-secondary text-[18px]">check</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-headline-sm text-headline-sm text-on-surface font-medium">Monitor surrounding pavement deterioration</span>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
            Check for localized raveling, micro-cracking, or early-stage rutting under sustained heavy traffic.
          </p>
</div>
</div>
<!-- Item 4 -->
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors">
<div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
<span class="material-symbols-outlined text-secondary text-[18px]">check</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-headline-sm text-headline-sm text-on-surface font-medium">Continue monitoring under temperature variation</span>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
            Maintain systematic visual inspection frequency during warm periods and post-monsoon thermal cycles.
          </p>
</div>
</div>
</div>'''

new_checklist = '''<div id="measuresContainer" class="grid grid-cols-1 md:grid-cols-2 gap-space-md mb-space-md">
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors">
<div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
<span class="material-symbols-outlined text-secondary text-[18px]">check</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-headline-sm text-headline-sm text-on-surface font-medium">Inspect crack progression</span>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
            Inspect and monitor crack progression along wheel paths and high-shear pavement transitions.
          </p>
</div>
</div>
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors">
<div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
<span class="material-symbols-outlined text-secondary text-[18px]">check</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-headline-sm text-headline-sm text-on-surface font-medium">Apply crack sealing or pavement repair</span>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
            Apply appropriate crack sealing or pavement repair practices using elastomer or polymeric crack sealant.
          </p>
</div>
</div>
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors">
<div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
<span class="material-symbols-outlined text-secondary text-[18px]">check</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-headline-sm text-headline-sm text-on-surface font-medium">Monitor surrounding pavement deterioration</span>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
            Check for localized raveling, micro-cracking, or early-stage rutting under sustained heavy traffic.
          </p>
</div>
</div>
<div class="p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors">
<div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
<span class="material-symbols-outlined text-secondary text-[18px]">check</span>
</div>
<div class="flex flex-col gap-0.5">
<span class="font-headline-sm text-headline-sm text-on-surface font-medium">Continue monitoring under temperature variation</span>
<p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">
            Maintain systematic visual inspection frequency during warm periods and post-monsoon thermal cycles.
          </p>
</div>
</div>
</div>'''
assert old_checklist in html, 'old_checklist not found'
html = html.replace(old_checklist, new_checklist)

# Add Client JS Script before </body>
script_tag = '''
<script>
(function() {
  // State
  let currentInfra = 'Road';
  let currentEnso = 'El Niño';
  let selectedFile = null;

  // DOM Elements
  const btnRoad = document.getElementById('btnInfraRoad');
  const btnRailway = document.getElementById('btnInfraRailway');
  const inputTemp = document.getElementById('inputScenarioTemp');
  const selectMonth = document.getElementById('selectEvalMonth');
  const btnElNino = document.getElementById('btnEnsoElNino');
  const btnNeutral = document.getElementById('btnEnsoNeutral');
  const btnLaNina = document.getElementById('btnEnsoLaNina');
  const fileInput = document.getElementById('fileInput');
  const dropZone = document.getElementById('dropZone');
  const btnBrowse = document.getElementById('btnBrowse');
  const uploadLabel = document.getElementById('uploadLabel');
  const uploadSub = document.getElementById('uploadSub');
  const btnAnalyze = document.getElementById('btnAnalyze');
  const analyzeIcon = document.getElementById('analyzeIcon');
  const analyzeText = document.getElementById('analyzeText');
  const statusBanner = document.getElementById('statusBanner');

  // Result Elements
  const cardInfraVal = document.getElementById('cardInfraVal');
  const cardInfraSub = document.getElementById('cardInfraSub');
  const cardInfraSeg = document.getElementById('cardInfraSeg');
  const cardCondVal = document.getElementById('cardCondVal');
  const cardCondSub = document.getElementById('cardCondSub');
  const cardCondConf = document.getElementById('cardCondConf');
  const cardAnomalyVal = document.getElementById('cardAnomalyVal');
  const cardAnomalySub = document.getElementById('cardAnomalySub');
  const cardAnomalyBadge = document.getElementById('cardAnomalyBadge');
  const cardScoreVal = document.getElementById('cardScoreVal');
  const cardScoreRange = document.getElementById('cardScoreRange');

  const imgRawInput = document.getElementById('imgRawInput');
  const rawInputSubtitle = document.getElementById('rawInputSubtitle');
  const imgAnnotated = document.getElementById('imgAnnotated');
  const badgeDetectionCount = document.getElementById('badgeDetectionCount');
  const readoutConditionVal = document.getElementById('readoutConditionVal');
  const readoutConditionSub = document.getElementById('readoutConditionSub');
  const readoutConfVal = document.getElementById('readoutConfVal');
  const readoutCountVal = document.getElementById('readoutCountVal');

  const envScenarioVal = document.getElementById('envScenarioVal');
  const envRefVal = document.getElementById('envRefVal');
  const envRefSub = document.getElementById('envRefSub');
  const envAnomalyVal = document.getElementById('envAnomalyVal');
  const envAnomalySub = document.getElementById('envAnomalySub');
  const envCategoryBadge = document.getElementById('envCategoryBadge');
  const envCategorySub = document.getElementById('envCategorySub');
  const formulaCode = document.getElementById('formulaCode');
  const formulaDeltaBadge = document.getElementById('formulaDeltaBadge');
  const chartTitleMonth = document.getElementById('chartTitleMonth');
  const chartRefVal = document.getElementById('chartRefVal');
  const chartRefBar = document.getElementById('chartRefBar');
  const chartScenVal = document.getElementById('chartScenVal');
  const chartScenBaseBar = document.getElementById('chartScenBaseBar');
  const chartScenDeltaBar = document.getElementById('chartScenDeltaBar');

  const scoreHeaderBadge = document.getElementById('scoreHeaderBadge');
  const scoreBigVal = document.getElementById('scoreBigVal');
  const scoreBigLabelBadge = document.getElementById('scoreBigLabelBadge');
  const scaleRangeCurrentVal = document.getElementById('scaleRangeCurrentVal');
  const factorVisVal = document.getElementById('factorVisVal');
  const factorVisSub = document.getElementById('factorVisSub');
  const factorAnomalyVal = document.getElementById('factorAnomalyVal');
  const factorAnomalySub = document.getElementById('factorAnomalySub');
  const factorEnsoVal = document.getElementById('factorEnsoVal');
  const factorEnsoSub = document.getElementById('factorEnsoSub');

  const effectsActiveHeader = document.getElementById('effectsActiveHeader');
  const effectsActiveText = document.getElementById('effectsActiveText');
  const ensoActiveBadge = document.getElementById('ensoActiveBadge');
  const ensoBodyText = document.getElementById('ensoBodyText');
  const measuresContainer = document.getElementById('measuresContainer');

  // Toggle Infra Type Buttons
  function setInfra(type) {
    currentInfra = type;
    if (type === 'Road') {
      btnRoad.className = 'flex-1 py-1.5 px-space-sm rounded bg-primary text-on-primary font-label-lg text-label-lg font-semibold flex items-center justify-center gap-1.5 transition-all';
      btnRailway.className = 'flex-1 py-1.5 px-space-sm rounded text-on-surface-variant hover:text-on-surface font-label-lg text-label-lg font-medium flex items-center justify-center gap-1.5 transition-all';
    } else {
      btnRailway.className = 'flex-1 py-1.5 px-space-sm rounded bg-primary text-on-primary font-label-lg text-label-lg font-semibold flex items-center justify-center gap-1.5 transition-all';
      btnRoad.className = 'flex-1 py-1.5 px-space-sm rounded text-on-surface-variant hover:text-on-surface font-label-lg text-label-lg font-medium flex items-center justify-center gap-1.5 transition-all';
    }
  }

  btnRoad.addEventListener('click', () => setInfra('Road'));
  btnRailway.addEventListener('click', () => setInfra('Railway'));

  // Toggle ENSO Phase Buttons
  function setEnso(phase) {
    currentEnso = phase;
    const activeClass = 'flex-1 py-1.5 px-2 rounded bg-tertiary/20 border border-tertiary/40 text-tertiary font-label-md text-label-md font-semibold text-center';
    const inactiveClass = 'flex-1 py-1.5 px-2 rounded text-on-surface-variant hover:text-on-surface font-label-md text-label-md font-medium text-center';
    btnElNino.className = phase === 'El Niño' ? activeClass : inactiveClass;
    btnNeutral.className = phase === 'Neutral' ? activeClass : inactiveClass;
    btnLaNina.className = phase === 'La Niña' ? activeClass : inactiveClass;
  }

  btnElNino.addEventListener('click', () => setEnso('El Niño'));
  btnNeutral.addEventListener('click', () => setEnso('Neutral'));
  btnLaNina.addEventListener('click', () => setEnso('La Niña'));

  // File Upload Handling
  btnBrowse.addEventListener('click', (e) => {
    e.stopPropagation();
    fileInput.click();
  });
  dropZone.addEventListener('click', () => fileInput.click());

  dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('border-primary');
  });
  dropZone.addEventListener('dragleave', () => dropZone.classList.remove('border-primary'));
  dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('border-primary');
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFileSelected(e.dataTransfer.files[0]);
    }
  });

  fileInput.addEventListener('change', () => {
    if (fileInput.files && fileInput.files[0]) {
      handleFileSelected(fileInput.files[0]);
    }
  });

  function handleFileSelected(file) {
    const valid = ['image/jpeg', 'image/png', 'image/jpg'];
    if (!valid.includes(file.type)) {
      showStatus('Unsupported format. Please select a JPG or PNG image.', true);
      return;
    }
    if (file.size > 15 * 1024 * 1024) {
      showStatus('File size exceeds 15MB limit.', true);
      return;
    }
    selectedFile = file;
    uploadLabel.textContent = file.name;
    uploadSub.textContent = (file.size / 1024).toFixed(1) + ' KB • Ready for analysis';
    hideStatus();

    // Preview raw image locally
    const reader = new FileReader();
    reader.onload = (e) => {
      imgRawInput.src = e.target.result;
    };
    reader.readAsDataURL(file);
  }

  function showStatus(msg, isError) {
    statusBanner.className = isError 
      ? 'py-2 px-space-md rounded-lg text-body-sm mb-2 bg-error-container/30 border border-error/40 text-error'
      : 'py-2 px-space-md rounded-lg text-body-sm mb-2 bg-secondary-container/30 border border-secondary/40 text-secondary';
    statusBanner.textContent = msg;
    statusBanner.classList.remove('hidden');
  }

  function hideStatus() {
    statusBanner.classList.add('hidden');
    statusBanner.textContent = '';
  }

  // Update Score Scale Visual Segments
  function updateScaleSegments(segIdx, score) {
    for (let i = 0; i < 4; i++) {
      const seg = document.getElementById('seg' + i);
      const isFirst = (i === 0);
      const isLast = (i === 3);
      const radius = isFirst ? 'rounded-l' : (isLast ? 'rounded-r' : '');
      const defaultLabels = ['0–24 Low', '25–49 Moderate', '50–74 Elevated', '75–100 High'];

      if (i === segIdx) {
        seg.className = radius + ' bg-tertiary text-on-tertiary font-semibold flex items-center justify-center font-label-sm text-label-sm shadow-sm';
        seg.textContent = defaultLabels[i] + ' (' + score + ')';
      } else {
        seg.className = radius + ' bg-surface-container-highest border border-outline-variant/40 flex items-center justify-center font-label-sm text-label-sm text-on-surface-variant';
        seg.textContent = defaultLabels[i];
      }
    }
  }

  // Submit & Analysis Trigger
  btnAnalyze.addEventListener('click', async () => {
    if (!selectedFile) {
      showStatus('Please upload an infrastructure image before analyzing.', true);
      return;
    }

    const tempVal = parseFloat(inputTemp.value);
    if (isNaN(tempVal)) {
      showStatus('Please specify a valid numeric temperature value.', true);
      return;
    }

    const monthVal = selectMonth.value;

    // Loading State
    btnAnalyze.disabled = true;
    analyzeIcon.textContent = 'hourglass_top';
    analyzeIcon.classList.add('animate-spin');
    analyzeText.textContent = 'Running YOLO Inference & Analysis...';
    showStatus('Processing image and evaluating environmental indicators...', false);

    const formData = new FormData();
    formData.append('image', selectedFile);
    formData.append('infra_type', currentInfra);
    formData.append('scenario_temp', tempVal.toString());
    formData.append('evaluation_month', monthVal);
    formData.append('enso_phase', currentEnso);

    try {
      const response = await fetch('/api/analyze', {
        method: 'POST',
        body: formData
      });

      if (!response.ok) {
        const errJson = await response.json().catch(() => ({}));
        throw new Error(errJson.error || ('Server returned HTTP ' + response.status));
      }

      const res = await response.json();
      hideStatus();

      // 1. Populate Summary Cards
      cardInfraVal.textContent = res.infra_type;
      cardInfraSub.textContent = res.infra_type === 'Road' ? 'Flexible Bituminous Surface' : 'Railway Track Components';
      cardInfraSeg.textContent = res.infra_type === 'Road' ? 'Road Pavement' : 'Track Corridor';

      const condTitle = res.num_detections > 0 ? res.detected_str.toUpperCase() : 'None';
      cardCondVal.textContent = condTitle;
      cardCondSub.textContent = res.num_detections > 0 ? (res.num_detections === 1 ? '1 Discrete Feature Bounded' : res.num_detections + ' Features Bounded') : 'No Condition Detected';
      cardCondConf.textContent = res.num_detections > 0 ? Math.round(res.max_confidence * 100) + '% (' + res.max_confidence.toFixed(2) + ')' : 'N/A';

      const sign = res.anomaly >= 0 ? '+' : '';
      cardAnomalyVal.textContent = sign + res.anomaly.toFixed(2) + ' °C';
      cardAnomalySub.textContent = res.evaluation_month + ' Thermal Departure';
      cardAnomalyBadge.textContent = res.anomaly_category;

      cardScoreVal.textContent = res.score;
      cardScoreRange.textContent = res.score_label;

      // 2. Populate Visual Panels & Readouts
      if (res.orig_image) imgRawInput.src = res.orig_image;
      if (res.annotated_image) imgAnnotated.src = res.annotated_image;
      rawInputSubtitle.textContent = selectedFile.name;
      badgeDetectionCount.textContent = res.num_detections + (res.num_detections === 1 ? ' Detection' : ' Detections');

      readoutConditionVal.textContent = condTitle;
      readoutConditionSub.textContent = res.num_detections > 0 ? res.detected_str : 'Surface Inspection Clear';
      readoutConfVal.textContent = res.num_detections > 0 ? Math.round(res.max_confidence * 100) + '% (' + res.max_confidence.toFixed(2) + ')' : 'Below Threshold';
      readoutCountVal.textContent = res.num_detections + (res.num_detections === 1 ? ' Feature' : ' Features');

      // 3. Populate Environmental Section
      envScenarioVal.textContent = res.scenario_temp.toFixed(2) + ' °C';
      envRefVal.textContent = res.ref_temp.toFixed(2) + ' °C';
      envRefSub.textContent = 'India ' + res.evaluation_month + ' baseline 2021–2025';
      envAnomalyVal.textContent = sign + res.anomaly.toFixed(2) + ' °C';
      envAnomalySub.textContent = (res.anomaly >= 0 ? 'Positive' : 'Negative') + ' thermal departure';
      envCategoryBadge.textContent = res.anomaly_category;
      envCategorySub.textContent = res.anomaly_category;

      formulaCode.textContent = 'Scenario Air Temp (' + res.scenario_temp.toFixed(2) + '°C) − Historical Reference (' + res.ref_temp.toFixed(2) + '°C) = Temperature Anomaly (' + sign + res.anomaly.toFixed(2) + '°C)';
      formulaDeltaBadge.textContent = 'ΔT = ' + sign + res.anomaly.toFixed(2) + ' °C Recorded';

      chartTitleMonth.textContent = 'Comparative Thermal Departure (' + res.evaluation_month + ')';
      chartRefVal.textContent = res.ref_temp.toFixed(2) + ' °C';
      chartScenVal.textContent = res.scenario_temp.toFixed(2) + ' °C (' + sign + res.anomaly.toFixed(2) + ' °C Delta)';

      const maxScale = Math.max(res.scenario_temp, res.ref_temp, 40);
      const refPct = Math.min(Math.round((res.ref_temp / maxScale) * 100), 100);
      const scenPct = Math.min(Math.round((res.scenario_temp / maxScale) * 100), 100);
      const deltaPct = Math.max(scenPct - refPct, 0);

      chartRefBar.style.width = refPct + '%';
      chartScenBaseBar.style.width = refPct + '%';
      chartScenDeltaBar.style.width = deltaPct + '%';

      // 4. Populate Score & Breakdown
      scoreHeaderBadge.textContent = 'Score: ' + res.score + ' / 100';
      scoreBigVal.innerHTML = res.score + '<span class="text-headline-md text-on-surface-variant font-normal"> / 100</span>';
      scoreBigLabelBadge.textContent = res.score_label;
      scaleRangeCurrentVal.textContent = 'Current Value: ' + res.score + ' (' + res.score_label + ')';
      updateScaleSegments(res.scale_segment, res.score);

      factorVisVal.textContent = res.num_detections > 0 ? res.detected_str.toUpperCase() : 'None';
      factorVisSub.textContent = 'Score: ' + res.score_breakdown.visible_condition_score + ' / 50';
      factorAnomalyVal.textContent = sign + res.anomaly.toFixed(2) + ' °C Departure';
      factorAnomalySub.textContent = 'Score: ' + res.score_breakdown.temperature_anomaly_score + ' / 30';
      factorEnsoVal.textContent = res.enso_phase + ' Phase';
      factorEnsoSub.textContent = 'Score: ' + res.score_breakdown.enso_score + ' / 20';

      // 5. Potential Effects & ENSO Context
      effectsActiveHeader.textContent = res.infra_type + ' — ' + res.detected_str + (res.num_detections > 0 ? ' (Active Detected Condition)' : '');
      effectsActiveText.textContent = res.impact_text;
      ensoActiveBadge.textContent = 'Active Phase: ' + res.enso_phase;
      ensoBodyText.textContent = res.enso_text;

      // 6. Preventive & Mitigation Measures Checklist
      measuresContainer.innerHTML = '';
      (res.measures || []).forEach(item => {
        const card = document.createElement('div');
        card.className = 'p-space-md rounded-lg bg-surface-container-high border border-outline-variant/40 flex items-start gap-space-md hover:border-secondary/50 transition-colors';
        card.innerHTML = `
          <div class="w-8 h-8 rounded-full bg-secondary-container/30 border border-secondary/40 flex items-center justify-center shrink-0 mt-0.5">
            <span class="material-symbols-outlined text-secondary text-[18px]">check</span>
          </div>
          <div class="flex flex-col gap-0.5">
            <span class="font-headline-sm text-headline-sm text-on-surface font-medium">${item.title}</span>
            <p class="font-body-sm text-body-sm text-on-surface-variant leading-relaxed">${item.desc}</p>
          </div>
        `;
        measuresContainer.appendChild(card);
      });

    } catch (err) {
      showStatus('Analysis failed: ' + err.message, true);
    } finally {
      btnAnalyze.disabled = false;
      analyzeIcon.textContent = 'document_scanner';
      analyzeIcon.classList.remove('animate-spin');
      analyzeText.textContent = 'Analyze Infrastructure';
    }
  });

})();
</script>
</body>
'''
assert '</body>' in html, '</body> not found'
html = html.replace('</body>', script_tag)

with open('stitch/code.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Successfully integrated Stitch UI with client-side script!')
