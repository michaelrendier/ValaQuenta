"""tests/test_gallery_standard.py -- the standard gallery style stays whole: vq.css carries the shared components (a rebuild once emptied it), and every engine gallery page links it and carries the standard header."""
import glob
import os

G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gallery")


def test_vq_css_has_base_and_components():
    css = open(os.path.join(G, "vq_lib", "vq.css"), encoding="utf-8").read()
    assert len(css) > 5000 and ".card{" in css and "header.pg" in css and ".row{" in css
    assert os.path.getsize(os.path.join(G, "vq_lib", "components.css")) > 1000


def test_every_engine_page_is_standard():
    pages = [f for f in glob.glob(os.path.join(G, "*", "*.html")) if "vq_lib" not in f and "thumbs" not in f and not f.endswith(os.path.join("clay_millennium", "index.html"))]
    assert len(pages) > 100
    bad = [os.path.relpath(f, G) for f in pages if 'href="../vq_lib/vq.css"' not in (t := open(f, encoding="utf-8").read()) or 'class="pg"' not in t]
    assert bad == []
