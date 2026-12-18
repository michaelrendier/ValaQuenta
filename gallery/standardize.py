#!/usr/bin/env python3
"""gallery/standardize.py -- brings every page of the ValaQuenta galleries to the one standard style (the VAPMIP gallery page): vq_lib/vq.css is the standard (tokens, header, navigation, contact bar,
cards, controls) and each engine keeps only the rules that are its own; every page gets the standard header (favicon, title, back links, theme toggle), the standard contact bar and footer, and the
page's own content, scripts and data are left as written. Idempotent (a page carrying <!--vq-std--> is skipped unless --force).  Run:  python3 gallery/standardize.py [--force]"""
import glob, html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FORCE = "--force" in sys.argv
LIB = os.path.join(HERE, "vq_lib"); MARK = "<!--vq-std-->"
REPO_PAGE = "https://michaelrendier.github.io/gallery/ValaQuenta.html"; SITE = "https://michaelrendier.github.io/"
def rules(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S); out, depth, cur = [], 0, ""
    for ch in css:
        cur += ch
        if ch == "{": depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0: out.append(cur.strip()); cur = ""
    return [r for r in out if r]
norm = lambda r: re.sub(r"\s+", "", r)
SKIP = re.compile(r"^(:root|@media\(prefers-color-scheme|\*\{|\*,|html,body|body\{|header,main,footer|header,main|\.ct\b|\.ct\{|\.ct a|footer\{|footer[,{]|h1\{|\.sub\{|a\{|\.sub,|\.ct-)")
def engine_css():
    files = {f: rules(open(f, encoding="utf-8").read()) for f in sorted(glob.glob(os.path.join(HERE, "*", "*.css"))) if "vq_lib" not in f}
    count = {}
    for rs in files.values():
        for r in {norm(x) for x in rs}: count[r] = count.get(r, 0) + 1
    shared, seen = [], set()
    for rs in files.values():
        for r in rs:
            n = norm(r)
            if SKIP.match(n) or n in seen or count[n] < 2: continue
            seen.add(n); shared.append(r)
    return files, shared, count
def write_css():
    """vq.css = base_head.css + components.css. components.css is derived once from the engines' own stylesheets (rules present in two or more of them); after that the engine stylesheets hold only their
    own rules (marked), and this function leaves them alone (idempotent)."""
    comp = os.path.join(LIB, "components.css"); base = open(os.path.join(LIB, "base_head.css"), encoding="utf-8").read()
    marked = all("the standard style is ../vq_lib/vq.css" in open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(HERE, "*", "*.css")) if "vq_lib" not in f)
    if os.path.exists(comp) and os.path.getsize(comp) > 100 and (marked or True):      # components.css is never recomputed once it exists (an empty result would destroy the standard)
        open(os.path.join(LIB, "vq.css"), "w", encoding="utf-8").write(base + "\n/* components shared by the engine galleries */\n" + open(comp, encoding="utf-8").read()); return {}
    files, shared, count = engine_css()
    open(comp, "w", encoding="utf-8").write("\n".join(shared) + "\n")
    open(os.path.join(LIB, "vq.css"), "w", encoding="utf-8").write(base + "\n/* components shared by the engine galleries */\n" + "\n".join(shared) + "\n")
    shn = {norm(r) for r in shared}
    for f, rs in files.items():
        res = [r for r in rs if not SKIP.match(norm(r)) and norm(r) not in shn]
        open(f, "w", encoding="utf-8").write("/* SPDX-License-Identifier: GPL-3.0-only. The rules of this engine gallery only; the standard style is ../vq_lib/vq.css. */\n" + "\n".join(res) + "\n")
    return {f: len(rs) for f, rs in files.items()}
CT_BAR = ('<div class="ct-bar"><b>Michael Rendier</b><a href="mailto:the.wandering.god@gmail.com">✉ the.wandering.god@gmail.com</a><span class="ct-sep">·</span><a href="https://facebook.com/rendier" target="_blank" rel="noopener">Facebook</a>'
          '<span class="ct-sep">·</span><a href="https://orcid.org/0009-0007-7239-6760" target="_blank" rel="noopener"><span class="ct-orcid">iD</span>ORCID 0009-0007-7239-6760</a></div>')
CT_FOOT = ('<div class="ct-foot"><div><b>Cody Michael Allison (Michael Rendier)</b></div><div>All repositories: <a href="https://github.com/michaelrendier" target="_blank" rel="noopener">github.com/michaelrendier</a> · '
           '<a href="https://michaelrendier.github.io/" target="_blank" rel="noopener">michaelrendier.github.io</a> · License GPL-3.0-only</div></div>')
def page(f, base=None, extra_nav=None, d=None):
    s = open(f, encoding="utf-8").read()
    if MARK in s and not FORCE: return False
    d = d or os.path.basename(os.path.dirname(f)); isidx = os.path.basename(f) == "index.html"
    m = re.search(r"<header[^>]*>(.*?)</header>", s, re.S)
    if not m or "<h1" not in m.group(1): return False
    if "<head>" not in s: return False   # pages with no <head> element (demarrais_boxkite) have their own standard header
    hd = m.group(1); h1 = re.search(r"<h1[^>]*>(.*?)</h1>", hd, re.S).group(1).strip()
    sub = " ".join(re.findall(r'<(?:div class="sub"|p class="lead")[^>]*>(.*?)</(?:div|p)>', hd, re.S))
    backs = [(h, t) for h, t in re.findall(r'<a href="([^"#]*index\.html[^"]*)"[^>]*>(.*?)</a>', hd, re.S) if "←" in t or "gallery" in t.lower()][:1]
    back = backs[0] if backs else None
    # head: replace stylesheets and inline style
    head = re.search(r"<head>(.*?)</head>", s, re.S).group(1)
    eng_css = re.findall(r'<link[^>]*stylesheet[^>]*href="([^"]+)"', head)
    keep = [c for c in eng_css if "vq_lib" not in c]
    if not eng_css and re.search(r"<style", head) and os.path.exists(os.path.join(HERE, d, d + ".css")): keep = [d + ".css"]
    head2 = re.sub(r'<link[^>]*stylesheet[^>]*>', "", head); head2 = re.sub(r"<style[^>]*>.*?</style>", "", head2, flags=re.S)
    head2 = re.sub(r'<link rel="icon"[^>]*>', "", head2)
    base = base if base is not None else ("../vq_lib/" if os.path.dirname(os.path.relpath(f, HERE)) else "vq_lib/")
    links = f'<link rel="icon" type="image/png" href="{base}favicon.png"><link rel="stylesheet" href="{base}vq.css">' + "".join(f'<link rel="stylesheet" href="{c}">' for c in keep) + f'<script src="{base}page.js"></script>'
    nav = (f'<a href="{back[0]}">{back[1] if "←" in back[1] else "← " + re.sub(r"<[^>]+>", "", back[1])}</a>' if back else "") if not isidx else ""
    nav += extra_nav if extra_nav is not None else f'<a href="../index.html">Engine gallery</a><a href="{REPO_PAGE}">← ValaQuenta (repository page)</a><a href="{SITE}">All galleries</a>' 
    header = f'<header class="pg"><img src="{base}favicon.png" alt=""><div><h1>{h1}</h1></div><span class="sp"></span><nav>{nav}</nav><button id="th" title="light / dark">☾ / ☀</button></header>'
    body_start = s.index("<body")
    pre = s[:body_start]; rest = s[s.index(">", body_start) + 1:]
    rest = re.sub(r"^\s*<div class=\"ct(?:-bar)?\">.*?</div>\s*", "", rest, count=1, flags=re.S)
    rest = re.sub(r"<header[^>]*>.*?</header>", "", rest, count=1, flags=re.S)
    lead = f'<p class="lead">{sub}</p>' if sub else ""
    rest = re.sub(r"<main([^>]*)>", lambda mm: f"<main{mm.group(1)}>{lead}", rest, count=1)
    rest = re.sub(r'<footer class="ct-foot">.*?</footer>', "", rest, flags=re.S)
    rest = re.sub(r"<footer(?![^>]*pgfoot)([^>]*)>", r'<footer class="pgfoot"\1>', rest)
    rest = rest.replace('class="pgfoot" class="', 'class="pgfoot ')
    out_head = re.sub(r"<head>.*?</head>", "<head>" + head2 + links + "</head>", pre + "<body>", flags=re.S) if "<head>" in pre else pre
    # the standard footer after the page's own footer (before the first <script src or <script>)
    parts = re.split(r"(</footer>)", rest, maxsplit=1)
    if len(parts) == 3: rest = parts[0] + parts[1] + CT_FOOT + parts[2]
    else: rest = rest.replace("<script", CT_FOOT + "<script", 1)
    s2 = out_head.replace("<body>", f"<body class=\"vq-page\" data-eng=\"{d}\">{MARK}") + CT_BAR + header + rest
    open(f, "w", encoding="utf-8").write(s2); return True
def inline_css():
    """Directories whose pages carry their own <style> (hrb): their rules become <dir>/<dir>.css, deduplicated, minus what the standard already provides."""
    std = {norm(r) for r in rules(open(os.path.join(LIB, "vq.css"), encoding="utf-8").read())}
    for d in sorted(glob.glob(os.path.join(HERE, "*", ""))):
        pages = [f for f in glob.glob(os.path.join(d, "*.html"))]; acc, seen = [], set()
        for f in pages:
            t = open(f, encoding="utf-8").read()
            if MARK in t or re.search(r'<link[^>]*stylesheet', t): continue
            for st in re.findall(r"<style[^>]*>(.*?)</style>", t, re.S):
                for r in rules(st):
                    n = norm(r)
                    if SKIP.match(n) or n in std or n in seen: continue
                    seen.add(n); acc.append(r)
        if acc:
            name = os.path.basename(os.path.dirname(d)); open(os.path.join(d, name + ".css"), "w", encoding="utf-8").write("/* SPDX-License-Identifier: GPL-3.0-only. The rules of this gallery only; the standard style is ../vq_lib/vq.css. */\n" + "\n".join(acc) + "\n")
def main():
    stats = write_css(); inline_css(); n = 0
    for f in sorted(glob.glob(os.path.join(HERE, "*", "*.html"))):
        if "thumbs" in f or os.path.basename(os.path.dirname(f)) in ("vq_lib",) or f.endswith(os.path.join("clay_millennium", "index.html")): continue
        n += page(f)
    print("css rule counts per engine:", stats and len(stats), "files; pages standardized:", n)
if __name__ == "__main__": main()
