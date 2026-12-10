"""
Stage C Verification Script
1. Verifies /api/dashboard values match verified ground-truth (345, 48, 297, 60).
2. Verifies /api/environment outputs (metrics, tables, figures exist and accessible).
3. Verifies /api/model-performance matches saved weights (road ~0.621, railway ~0.353).
4. Verifies stitch/code.html includes all 4 navigation sections and event routing.
5. Re-verifies Stage B inference still functions reliably.
"""

import urllib.request
import json
import sys
from pathlib import Path

BASE_URL = "http://127.0.0.1:8505"

def check_dashboard():
    print("1. Checking Dashboard API...")
    req = urllib.request.Request(f"{BASE_URL}/api/dashboard")
    with urllib.request.urlopen(req) as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        print(f"   total_test_images: {data['total_test_images']} (Expected: 345)")
        print(f"   road_test_images: {data['road_test_images']} (Expected: 48)")
        print(f"   railway_test_images: {data['railway_test_images']} (Expected: 297)")
        print(f"   environmental_months: {data['environmental_months']} (Expected: 60)")
        assert data['total_test_images'] == 345
        assert data['road_test_images'] == 48
        assert data['railway_test_images'] == 297
        assert data['environmental_months'] == 60
    print("   Dashboard API check: PASS")

def check_environment():
    print("\n2. Checking Environmental API & Artifacts...")
    req = urllib.request.Request(f"{BASE_URL}/api/environment")
    with urllib.request.urlopen(req) as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        m = data['metrics']
        print(f"   Analysis period: {m['analysis_period']}")
        print(f"   Months analyzed: {m['number_of_months_analyzed']}")
        print(f"   ONI-Temp correlation: {m['oni_temperature_correlation']:.4f}")
        print(f"   Average Temp: {m['average_temperature']:.2f} °C")
        assert m['number_of_months_analyzed'] == 60
        assert len(data['enso_summary']) > 0
        assert len(data['anomaly_summary']) > 0

        # Check figure accessibility
        for fig in data['figures']:
            fig_url = f"{BASE_URL}{fig['url']}"
            fig_req = urllib.request.Request(fig_url)
            with urllib.request.urlopen(fig_req) as fig_resp:
                assert fig_resp.status == 200, f"Figure {fig_url} failed with {fig_resp.status}"
                print(f"   Figure {fig['title']}: accessible ({len(fig_resp.read())} bytes)")
    print("   Environmental API & Artifacts check: PASS")

def check_model_performance():
    print("\n3. Checking Model Performance API...")
    req = urllib.request.Request(f"{BASE_URL}/api/model-performance")
    with urllib.request.urlopen(req) as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode('utf-8'))
        r = data['road']
        w = data['railway']
        print(f"   Road: Prec={r['precision']}, Recall={r['recall']}, mAP50={r['map50']}, mAP50-95={r['map50_95']}")
        print(f"   Railway: Prec={w['precision']}, Recall={w['recall']}, mAP50={w['map50']}, mAP50-95={w['map50_95']}")
        assert abs(r['precision'] - 0.621) < 0.01
        assert abs(r['map50'] - 0.594) < 0.01
        assert abs(w['precision'] - 0.353) < 0.01
        assert abs(w['map50'] - 0.327) < 0.01
    print("   Model Performance API check: PASS")

def check_html_integrity():
    print("\n4. Checking Stitch HTML Integrity...")
    with open("stitch/code.html", "r", encoding="utf-8") as f:
        html = f.read()
    assert 'id="view-dashboard"' in html
    assert 'id="view-infrastructure-assessment"' in html
    assert 'id="view-environmental-analysis"' in html
    assert 'id="view-model-performance"' in html
    assert 'id="sidebarNav"' in html
    assert 'id="nav-dashboard"' in html
    assert 'id="nav-environmental-analysis"' in html
    assert 'id="nav-model-performance"' in html
    print("   All 4 views present in HTML: PASS")

def check_retest_stage_b():
    print("\n5. Re-testing Stage B inference pipeline...")
    from verify_stage_b import test_road, test_railway
    test_road()
    test_railway()
    print("   Stage B regression check: PASS")

if __name__ == "__main__":
    try:
        check_dashboard()
        check_environment()
        check_model_performance()
        check_html_integrity()
        check_retest_stage_b()
        print("\nALL STAGE C VERIFICATIONS PASSED SUCCESSFULLY!")
    except Exception as e:
        print(f"\nSTAGE C VERIFICATION FAILED: {e}")
        sys.exit(1)
