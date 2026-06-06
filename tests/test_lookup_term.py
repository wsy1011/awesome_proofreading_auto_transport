import subprocess
import sys
from pathlib import Path
import os


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "proofread" / "scripts" / "lookup_term.py"


def run_lookup(*args):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=ROOT,
        env=env,
        text=True,
        encoding="utf-8",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def test_stats_reports_interdisciplinary_knowledge_bases():
    result = run_lookup("--stats")
    assert result.returncode == 0
    assert "domain_terms" in result.stdout
    assert "claim_boundaries" in result.stdout
    assert "NHC" not in result.stdout


def test_lookup_finds_alias_across_all_knowledge_bases():
    result = run_lookup("WTW", "--all")
    assert result.returncode == 0
    assert "well-to-wake emissions" in result.stdout
    assert "井到尾迹排放" in result.stdout
