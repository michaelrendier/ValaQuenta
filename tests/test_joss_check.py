"""tools/joss_check.py: the JOSS gates are checked from files, and a release must carry its licence."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import joss_check as J  # noqa: E402


def test_this_repository_passes_the_file_based_gates():
    res = {c["check"]: c for c in J.audit(ROOT)}
    for name in ("osi_licence", "history_over_6_months", "tests", "ci", "documentation_with_install", "contributing", "ai_usage_disclosure", "citation_file", "code_of_conduct", "notice_if_third_party"):
        assert res[name]["ok"], (name, res[name]["detail"])


def _repo(tmp_path, files):
    r = tmp_path / "r"
    r.mkdir()
    for name, text in files.items():
        (r / name).write_text(text)
    for cmd in (["init", "-q"], ["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x"], ["tag", "v1.0"]):
        subprocess.run(["git", "-C", str(r), *cmd], check=True, capture_output=True)
    return r


def test_a_release_without_its_licence_fails(tmp_path):
    r = _repo(tmp_path, {"README.md": "x"})
    bad = {c["check"] for c in J.release_check(r, "v1.0") if not c["ok"]}
    assert {"licence_in_release", "citation_in_release", "changelog_in_release", "ai_use_in_release"} <= bad


def test_a_release_with_everything_passes_and_the_version_must_match(tmp_path):
    files = {"LICENSE": "GNU GENERAL PUBLIC LICENSE", "CITATION.cff": 'cff-version: 1.2.0\nversion: "1.0"\n', "CHANGELOG.md": "1.0", "AI_USE.md": "x"}
    assert all(c["ok"] for c in J.release_check(_repo(tmp_path, files), "v1.0"))


def test_a_mismatched_citation_version_fails(tmp_path):
    files = {"LICENSE": "GNU GENERAL PUBLIC LICENSE", "CITATION.cff": 'cff-version: 1.2.0\nversion: "0.9"\n', "CHANGELOG.md": "1", "AI_USE.md": "x"}
    assert not {c["check"]: c["ok"] for c in J.release_check(_repo(tmp_path, files), "v1.0")}["citation_version_matches_tag"]


def test_scaffold_writes_only_what_is_missing_and_never_overwrites(tmp_path):
    r = _repo(tmp_path, {"README.md": "# Thing\n\nA package that does a particular and useful thing for testing purposes only.\n", "CONTRIBUTING.md": "mine"})
    wrote = J.scaffold(r)
    assert "CONTRIBUTING.md" not in wrote and {"CITATION.cff", "AI_USE.md", "CODE_OF_CONDUCT.md", "CHANGELOG.md"} <= set(wrote)
    assert (r / "CONTRIBUTING.md").read_text() == "mine" and J.scaffold(r) == []
    assert "[ To be written and signed by the author" in (r / "AI_USE.md").read_text()


def test_the_release_workflow_runs_the_release_check_and_checks_the_archive():
    text = (ROOT / ".github" / "workflows" / "release.yml").read_text()
    assert "joss_check.py . --release" in text and "build --sdist" in text and "LICENSE NOTICE CITATION.cff" in text
    assert (ROOT / "MANIFEST.in").read_text().count("LICENSE") == 1
