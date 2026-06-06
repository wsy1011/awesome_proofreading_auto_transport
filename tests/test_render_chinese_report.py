import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "proofread" / "scripts" / "render_chinese_report.py"


def test_render_chinese_report_writes_utf8_markdown_and_html(tmp_path):
    output_dir = tmp_path / "output_sample_proofread"
    results_dir = output_dir / "results"
    results_dir.mkdir(parents=True)

    summary = {
        "source": r"D:\paper\sample.pdf",
        "layout": "single",
        "mode": "medium",
        "lang": "en",
        "total_issues": 1,
        "severity_counts": {"critical": 0, "major": 1, "minor": 0},
    }
    result = {
        "skill_name": "claim_boundary_refinement",
        "issues": [
            {
                "category": "claim_boundary",
                "severity": "major",
                "issue_type": "transferability_claim",
                "location": "Abstract",
                "current": "transferable across lock systems",
                "suggested": "may be transferable to comparable lock systems",
                "reason": "Local evidence does not prove general transferability.",
                "rule": "claim_boundaries/scope_transferability",
            }
        ],
    }
    (output_dir / "proofread_summary.json").write_text(
        json.dumps(summary), encoding="utf-8"
    )
    (results_dir / "claim_boundary_refinement.json").write_text(
        json.dumps(result), encoding="utf-8"
    )

    completed = subprocess.run(
        [sys.executable, str(SCRIPT), str(output_dir)],
        cwd=ROOT,
        check=False,
        text=True,
        encoding="utf-8",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    assert completed.returncode == 0, completed.stderr
    html = (output_dir / "proofread_report.html").read_text(encoding="utf-8")
    markdown = (output_dir / "proofread_report_zh.md").read_text(encoding="utf-8")
    assert "中文审校报告" in html
    assert "transferable 表述偏强" in markdown
    assert "????" not in html
    assert "????" not in markdown
