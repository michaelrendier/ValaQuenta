"""The H_RB gallery: every page is generated and has its About panel and self-check; the JavaScript ports agree with the engine's data.

The browser-side self-checks run when a page loads; node runs the same ports here (gallery/hrb/test_hrb_math.js), so a change to an engine
or to a port that moves the numbers fails this test instead of a page.
"""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

HRB = Path(__file__).resolve().parents[1] / "gallery" / "hrb"
PAGES = sorted(p for p in HRB.glob("*.html") if p.name != "index.html")


def test_every_page_is_listed_on_the_index():
    index = (HRB / "index.html").read_text(encoding="utf-8")
    missing = [p.name for p in PAGES if p.name not in index]
    assert not missing, missing


def test_pages_have_about_panel_selfcheck_and_the_math_ports():
    for p in PAGES:
        if "flowchart" in p.name:
            continue
        t = p.read_text(encoding="utf-8")
        assert 'class="about"' in t and 'id="sc"' in t, p.name
        assert "hrb_math.js" in t and "L.report()" in t, p.name


def test_retired_pages_are_gone():
    assert not (HRB / "canvas2d_pending.html").exists() and not (HRB / "canvas2d_gauge_lift_a.html").exists()
    assert (HRB / "PENDING.md").exists()


@pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")
def test_javascript_ports_agree_with_the_engine_data():
    r = subprocess.run(["node", str(HRB / "test_hrb_math.js")], capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stdout[-1500:] + r.stderr[-500:]
    assert len(re.findall(r"^PASS", r.stdout, re.M)) >= 25
