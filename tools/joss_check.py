#!/usr/bin/env python3
"""tools/joss_check.py -- keep a repository up to the Journal of Open Source Software's submission spec, and make a release carry its licence.

    python3 tools/joss_check.py [REPO ...]              # audit (default: the repository this file is in); exit 1 if a REQUIRED check fails
    python3 tools/joss_check.py REPO --scaffold         # write the missing CITATION.cff, CODE_OF_CONDUCT.md, CONTRIBUTING.md, AI_USE.md, CHANGELOG.md (never overwrites)
    python3 tools/joss_check.py REPO --release TAG|HEAD # the tree at TAG must carry the licence, the citation file, the notice and a changelog; exit 1 if not

The gates are those on https://joss.readthedocs.io/en/latest/submitting.html and review_criteria.html, read 2026-12-18:
an OSI-approved licence file; more than six months of public history with commits spread over time; tests and CI; documentation with installation
instructions; a CONTRIBUTING file; tagged releases or a changelog; an AI-usage disclosure; and (not checkable from files) demonstrated research impact.
CITATION.cff is not a JOSS gate; it is the standard way to make software citable and is kept with the rest. Checks marked "info" never fail the run.

The scaffold writes only facts it can count (commit trailers, the README's first paragraph) and leaves the author's attestation blank.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

OSI_MARKERS = ("GNU GENERAL PUBLIC LICENSE", "GNU LESSER GENERAL PUBLIC LICENSE", "MIT License", "Permission is hereby granted, free of charge",
               "Apache License", "Redistribution and use in source and binary forms", "Mozilla Public License")
CODE_OF_CONDUCT = """# Code of Conduct

This project is a place to argue about mathematics and engineering, and the arguments should be about the work.

**Expected:** be specific and be kind; assume good faith and ask before assuming otherwise; criticise code, claims and evidence, not
people; credit others' work; say plainly when you are unsure or wrong; welcome newcomers and questions.

**Not acceptable:** harassment, personal attacks, and presenting a claim as established when it is not.

Reports go to the maintainer by email (see CITATION.cff). The maintainer may edit or remove contributions that break these rules.
"""


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def first_file(repo, names):
    for n in names:
        if (repo / n).exists():
            return repo / n
    return None


def history(repo):
    dates = [datetime.date.fromisoformat(d) for d in git(repo, "log", "--format=%as").split()]
    if not dates:
        return None
    weeks = len({(d - dates[-1]).days // 7 for d in dates})
    return dict(first=min(dates).isoformat(), last=max(dates).isoformat(), commits=len(dates), weeks_with_commits=weeks,
                months=(datetime.date.today() - min(dates)).days / 30.44)


def citation_ok(path):
    text = path.read_text(encoding="utf-8")
    try:
        import yaml
        d = yaml.safe_load(text)
        return all(k in d for k in ("cff-version", "message", "title", "authors")), None
    except ImportError:
        return all(re.search(rf"^{k}:", text, re.M) for k in ("cff-version", "message", "title", "authors")), None
    except Exception as e:  # a CITATION.cff that does not parse is a failure with a reason
        return False, str(e)


def audit(repo):
    repo = Path(repo).resolve()
    lic = first_file(repo, ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"))
    lic_text = lic.read_text(errors="ignore")[:4000] if lic else ""
    cit = repo / "CITATION.cff"
    cit_ok, cit_err = citation_ok(cit) if cit.exists() else (False, "missing")
    hist = history(repo)
    readme = first_file(repo, ("README.md", "README.rst", "README.txt"))
    rtext = readme.read_text(errors="ignore").lower() if readme else ""
    tags = [t for t in git(repo, "tag").split() if t]
    checks = [
        ("osi_licence", True, bool(lic) and any(m in lic_text for m in OSI_MARKERS), lic.name if lic else "no LICENSE / COPYING file"),
        ("history_over_6_months", True, bool(hist) and hist["months"] > 6, f"{hist['months']:.1f} months, {hist['commits']} commits in {hist['weeks_with_commits']} weeks" if hist else "no history"),
        ("tests", True, any((repo / d).is_dir() for d in ("tests", "Testing", "test")) or bool(list(repo.glob("test_*.py"))), "tests/ or Testing/ or test_*.py"),
        ("ci", True, bool(list((repo / ".github" / "workflows").glob("*.y*ml"))) if (repo / ".github" / "workflows").is_dir() else False, ".github/workflows"),
        ("documentation_with_install", True, bool(readme) and ("install" in rtext or (repo / "INSTALL.md").exists()), readme.name if readme else "no README"),
        ("contributing", True, (repo / "CONTRIBUTING.md").exists(), "CONTRIBUTING.md"),
        ("changelog_or_tags", True, bool(first_file(repo, ("CHANGELOG.md", "CHANGELOG", "CHANGES.md"))) or bool(tags), f"{len(tags)} tags" + ("; changelog present" if first_file(repo, ("CHANGELOG.md", "CHANGELOG", "CHANGES.md")) else "")),
        ("ai_usage_disclosure", True, (repo / "AI_USE.md").exists(), "AI_USE.md"),
        ("citation_file", False, cit_ok, "CITATION.cff" + (f" ({cit_err})" if cit_err else "")),
        ("code_of_conduct", False, (repo / "CODE_OF_CONDUCT.md").exists(), "CODE_OF_CONDUCT.md"),
        ("notice_if_third_party", False, (repo / "NOTICE").exists() or not any((repo / f).exists() for f in ("requirements.txt", "pyproject.toml", "setup.py")), "NOTICE"),
    ]
    return [dict(check=n, required=req, ok=bool(ok), detail=d) for n, req, ok, d in checks]


def release_check(repo, ref):
    repo = Path(repo).resolve()
    files = set(git(repo, "ls-tree", "-r", "--name-only", ref).split("\n"))
    if not files - {""}:
        return [dict(check="ref_exists", required=True, ok=False, detail=f"{ref} not found")]
    res = [dict(check="licence_in_release", required=True, ok=any(f in files for f in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")), detail="LICENSE / COPYING at the tag"),
           dict(check="citation_in_release", required=True, ok="CITATION.cff" in files, detail="CITATION.cff at the tag"),
           dict(check="changelog_in_release", required=True, ok=any(f in files for f in ("CHANGELOG.md", "CHANGELOG", "CHANGES.md")), detail="CHANGELOG at the tag"),
           dict(check="ai_use_in_release", required=True, ok="AI_USE.md" in files, detail="AI_USE.md at the tag")]
    if (repo / "NOTICE").exists():
        res.append(dict(check="notice_in_release", required=True, ok="NOTICE" in files, detail="NOTICE at the tag"))
    cff = git(repo, "show", f"{ref}:CITATION.cff")
    m = re.search(r'^version:\s*"?([^"\n]+)"?', cff, re.M)
    tag = ref.lstrip("v")
    if ref != "HEAD" and m:
        res.append(dict(check="citation_version_matches_tag", required=True, ok=m.group(1).strip() == tag, detail=f"CITATION.cff version {m.group(1).strip()} against tag {tag}"))
    return res


def readme_blurb(repo):
    r = first_file(repo, ("README.md",))
    if not r:
        return repo.name
    for para in re.split(r"\n\s*\n", r.read_text(errors="ignore")):
        p = " ".join(para.split())
        if p and not p.startswith(("#", "!", "[", "<", ">", "|", "```", "-", "*")) and len(p) > 40:
            return p[:400]
    return repo.name


def changelog(repo):
    """CHANGELOG text built only from the git log: the date and first line of every commit, grouped by month, newest first. No tags means one 'Unreleased' series."""
    rows = [l.split("\t", 1) for l in git(repo, "log", "--format=%as%x09%s").splitlines() if "\t" in l]
    tags = git(repo, "tag").split()
    out = [f"# Changelog\n\nGenerated from the git history of {Path(repo).name} by `tools/joss_check.py --scaffold` on {datetime.date.today().isoformat()}; "
           f"every entry is a commit's date and first line. {'Tagged releases: ' + ', '.join(tags) + '.' if tags else 'There are no tagged releases yet: everything below is unreleased.'}\n"]
    month = None
    for d, subj in rows:
        if d[:7] != month:
            month = d[:7]
            out.append(f"\n## {month}\n")
        out.append(f"- {d} {subj[:160]}")
    return "\n".join(out) + "\n"


def scaffold(repo):
    repo = Path(repo).resolve()
    wrote = []
    name = repo.name
    if not first_file(repo, ("CHANGELOG.md", "CHANGELOG", "CHANGES.md")) and git(repo, "log", "-1", "--format=%H").strip():
        (repo / "CHANGELOG.md").write_text(changelog(repo)); wrote.append("CHANGELOG.md")
    if not (repo / "CODE_OF_CONDUCT.md").exists():
        (repo / "CODE_OF_CONDUCT.md").write_text(CODE_OF_CONDUCT); wrote.append("CODE_OF_CONDUCT.md")
    if not (repo / "CITATION.cff").exists():
        abstract = readme_blurb(repo).replace('"', "'")
        (repo / "CITATION.cff").write_text(
            f'cff-version: 1.2.0\nmessage: "If you use this software, please cite it as below."\ntype: software\ntitle: "{name}"\nlicense: GPL-3.0-only\n'
            f'repository-code: "https://github.com/michaelrendier/{name}"\nauthors:\n  - family-names: Allison\n    given-names: Cody Michael\n    alias: Michael Rendier\n'
            f'    email: the.wandering.god@gmail.com\n    orcid: "https://orcid.org/0009-0007-7239-6760"\nabstract: >-\n  {abstract}\n'); wrote.append("CITATION.cff")
    if not (repo / "AI_USE.md").exists():
        trailers = Counter(re.sub(r"\s*<.*", "", l.split(":", 1)[1]).strip() for l in git(repo, "log", "--format=%B").splitlines() if l.lower().startswith("co-authored-by:"))
        hist = history(repo)
        total = hist["commits"] if hist else 0
        lines = "\n".join(f"- {n}: {c} commits" for n, c in trailers.most_common()) or "- (no Co-Authored-By trailers)"
        (repo / "AI_USE.md").write_text(
            f"# AI use in this repository\n\n*Written {datetime.date.today().isoformat()} from the git history of this repository. The counts are counted; the attestation is the author's to write.*\n\n"
            f"**Tools and models.** Claude (Anthropic), run through Claude Code. Of {total} commits ({hist['first'] if hist else '-'} to {hist['last'] if hist else '-'}), the trailers record:\n\n{lines}\n\n"
            "**Where and how.** This repository was produced in working sessions between the author and Claude: code, tests, documentation and drafts, with the author setting the problems, the definitions and the rules "
            "(no fitted parameters; failures kept with their diagnosis; no target in the inputs; every anomaly chased to its source: `ContextPlease/README.md`, `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`).\n\n"
            "**Attestation (author).** `[ To be written and signed by the author before any submission to a journal. JOSS asks the authors to assert that they reviewed, edited and validated all AI-assisted "
            "output and made the core design decisions; that statement is not made here on the author's behalf. ]`\n"); wrote.append("AI_USE.md")
    if not (repo / "CONTRIBUTING.md").exists():
        tests = "`python3 -m pytest -q`" if any((repo / d).is_dir() for d in ("tests", "Testing")) else "the checks described in the README"
        (repo / "CONTRIBUTING.md").write_text(
            f"# Contributing to {name}\n\nContributions are judged on whether they keep the work *checkable*: every claim tied to code that produces it, a failure recorded with its diagnosis, and no number chosen because it makes the output look right.\n\n"
            f"## Licence of contributions\n\nThe project is under the GNU GPL v3.0 only (`LICENSE`). By submitting a contribution you agree it is licensed under the same terms. Third-party software and its licences go in `NOTICE` before they enter the code.\n\n"
            f"## Set up and check\n\nFollow the installation instructions in the README, then run {tests}; it must pass before and after your change. Never use the system Python; use the repository's `.venv`.\n\n"
            "## House rules\n\nNo fitted parameters; failures stay with their diagnosis; no target in the inputs; chase every anomaly to its source (`ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`). "
            "Label results `ESTABLISHED`, `OURS`, `THEORETICAL` or `OPEN`, with `:CALCULATED` where this repository's code produced them. Superseding wording is dated; nothing is silently deleted.\n\n"
            "## Reporting\n\nOpen an issue with the command you ran and the output. A wrong result is the most useful kind of issue.\n"); wrote.append("CONTRIBUTING.md")
    return wrote


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("repos", nargs="*", default=[str(Path(__file__).resolve().parents[1])])
    ap.add_argument("--scaffold", action="store_true")
    ap.add_argument("--release", metavar="TAG")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    failed = False
    out = {}
    for r in a.repos:
        if a.scaffold:
            print(f"{Path(r).name}: wrote {scaffold(r) or 'nothing (all present)'}")
        res = release_check(r, a.release) if a.release else audit(r)
        out[Path(r).resolve().name] = res
        bad = [c for c in res if c["required"] and not c["ok"]]
        failed |= bool(bad)
        if not a.json:
            print(f"== {Path(r).resolve().name}: {'OK' if not bad else 'FAILS ' + ', '.join(c['check'] for c in bad)}")
            for c in res:
                print(f"   {'ok  ' if c['ok'] else ('FAIL' if c['required'] else 'info')} {c['check']:<28} {c['detail']}")
    if a.json:
        print(json.dumps(out, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
