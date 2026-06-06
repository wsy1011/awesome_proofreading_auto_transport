import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "proofread" / "scripts" / "lookup_term.py"


def run_lookup(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=ROOT,
        check=False,
        text=True,
        encoding="utf-8",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def test_stats_lists_interdisciplinary_knowledge_bases():
    result = run_lookup("--stats")

    assert result.returncode == 0, result.stderr
    assert "domain_terms" in result.stdout
    assert "claim_boundaries" in result.stdout
    assert "nhc_clinical_terms" not in result.stdout


def test_lookup_finds_domain_term_alias_across_all_bases():
    result = run_lookup("WTW", "--kb", "all")

    assert result.returncode == 0, result.stderr
    assert "well-to-wake emissions" in result.stdout
    assert "井到尾迹排放" in result.stdout


def test_lookup_reports_ambiguous_abbreviation():
    result = run_lookup("--ambiguous", "ETS")

    assert result.returncode == 0, result.stderr
    assert "Emissions Trading System" in result.stdout
    assert "estimated time of sailing" in result.stdout


def test_lookup_claim_boundary_pattern():
    result = run_lookup("--issue-pattern", "causal")

    assert result.returncode == 0, result.stderr
    assert "causal_overclaim" in result.stdout
    assert "associated with" in result.stdout.lower()
