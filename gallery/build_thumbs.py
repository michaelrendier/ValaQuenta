#!/usr/bin/env python3
"""build_thumbs.py -- writes the small header images of the engine gallery index: for each engine one screenshot of a representative interactive page (headless Firefox, the page below its
title bar) and one thumbnail of the engine's code flow chart (docs/flowcharts/<engine>_flow.png). Needs firefox and ImageMagick (`convert`); the images are committed, so the index
page needs neither. The Clay Millennium Problems gallery is not part of this index.   Run:  python3 build_thumbs.py"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_index as bi  # noqa: E402

PICK = {"hrb": "canvas2d_tilt_axis.html"}        # the representative page where the first one is not the best picture
PROFILE = os.path.join(tempfile.gettempdir(), "vq_thumb_profile")


def main():
    os.makedirs(os.path.join(HERE, "thumbs"), exist_ok=True)
    os.makedirs(PROFILE, exist_ok=True)
    for d, n, name in bi.ENGINES:
        page = PICK.get(d) or bi.read(d)[2][0][0]
        raw = os.path.join(tempfile.gettempdir(), f"vq_thumb_{d}.png")
        subprocess.run(["timeout", "90", "firefox", "--headless", "--no-remote", "--profile", PROFILE, "--screenshot", raw, "--window-size=1100,900", f"file://{os.path.join(HERE, d, page)}"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        out = os.path.join(HERE, "thumbs", f"{d}.jpg")
        subprocess.run(["convert", raw, "-crop", "1100x600+0+215", "+repage", "-resize", "560x", "-quality", "82", out], check=True)
        flow = os.path.join(HERE, "..", "docs", "flowcharts", f"{name}_flow.png")
        fo = os.path.join(HERE, "thumbs", f"{d}_flow.png")
        if os.path.exists(flow):
            subprocess.run(["convert", flow, "-background", "white", "-resize", "560x340", "-gravity", "center", "-extent", "560x340", "-strip", fo], check=True)
        print(d, page, "ok" if os.path.exists(out) else "missing")


if __name__ == "__main__":
    main()
