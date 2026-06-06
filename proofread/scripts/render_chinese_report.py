"""Render an existing proofread result folder as a Chinese report.

This helper is intentionally small: it does not rerun proofreading, it only
turns saved JSON findings into UTF-8 Markdown and HTML for local review.
"""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path


SEVERITY_ZH = {
    "critical": "严重",
    "major": "主要",
    "minor": "次要",
}

CATEGORY_ZH = {
    "language": "语言与期刊表达",
    "data_method": "数据与方法一致性",
    "claim_boundary": "结论边界",
    "interdisciplinary_logic": "跨学科逻辑",
    "model_assumption": "模型假设",
}

SKILL_ZH = {
    "language_proofreading": "语言审校",
    "data_method_consistency_proofreading": "数据-方法一致性审校",
    "claim_boundary_refinement": "结论边界收敛",
    "interdisciplinary_logic_proofreading": "跨学科逻辑审校",
    "model_assumption_proofreading": "模型假设审校",
}

ISSUE_ZH = {
    "pdf_text_encoding": {
        "title": "PDF 文本层存在编码/复制粘贴乱码",
        "description": "PDF 抽取文本中，作者标记、所有格撇号、连接号、日期范围等位置出现乱码。",
        "impact": "视觉版 PDF 可能看起来正常，但投稿系统、检索、无障碍工具、查重与索引依赖嵌入文本层。",
        "suggestion": "建议重新生成 PDF，并检查 Unicode/ToUnicode 映射；必要时检查 hyperref 的 unicode 设置和字体编码。",
    },
    "grammar": {
        "title": "Data availability 句子的期刊表达可调整",
        "description": "数据可得性声明中，data 的单复数搭配需要与目标期刊风格保持一致。",
        "impact": "这是语言层面的细节问题，不影响主结论，但会影响英文期刊文本的规范感。",
        "suggestion": "可改为 Data are available upon reasonable request. 如果期刊指南偏好单数集合名词用法，则保留原句并与作者指南一致。",
    },
    "temporal_evidence_boundary": {
        "title": "摘要未充分说明多来源证据层的非同期时间窗",
        "description": "摘要把 AIS、行政处置和通行/交通数据放在同一叙述链条中，但没有明确说明这些证据层的时间窗并不完全同步。",
        "impact": "读者可能误以为所有证据层来自同一时期，从而高估识别链条的同步性。",
        "suggestion": "建议在摘要中加入 using non-contemporaneous but role-separated AIS, administrative, and traffic evidence layers 之类的限定。",
    },
    "transferability_claim": {
        "title": "transferable 表述偏强",
        "description": "当前表述容易让读者理解为方法已经被证明可跨船闸系统迁移。",
        "impact": "本文证据主要来自一个局部内河走廊案例，迁移性应表述为有条件的可能性，而不是已验证的一般结论。",
        "suggestion": "建议改为 This logic may be transferable to lock systems with comparable connected infrastructure, dispatch timestamps, directional-flow information, and AIS or similar behavioral observations.",
    },
    "causal_language": {
        "title": "identifies institutional timing relationships 的识别力度偏强",
        "description": "该句与 limitations 中的 reduced-form diagnostic 定位存在张力。",
        "impact": "如果使用 identifies，读者可能期待更强的因果识别或制度机制识别设计。",
        "suggestion": "建议把 estimates institutional timing relationships 改为 supports interpretation of institutional timing relationships。",
    },
    "benchmark_assumption_boundary": {
        "title": "摘要中的 fixed-capacity benchmark 需要更清楚说明假设边界",
        "description": "摘要提到 top-10、10% burden reduction 与 corridor pressure reduction，但对 benchmark 的假设属性交代不够充分。",
        "impact": "读者可能把该 benchmark 理解为实际政策效果，而不是在共享响应假设下的反事实场景。",
        "suggestion": "建议加入 under a hypothetical top-10, 10% burden-reduction benchmark scenario 和 conditional on the shared response assumption 等限定。",
    },
    "policy_strength_mismatch": {
        "title": "should be observed 的政策语气可以更柔和",
        "description": "该表述总体合理，但对一个诊断型研究来说略显指令化。",
        "impact": "更柔和的措辞能让政策建议更贴合当前证据强度。",
        "suggestion": "建议改为 should be monitored as distinct operational objects，或 the evidence supports monitoring local backlog and connected corridor pressure as distinct operational objects。",
    },
}


def load_findings(output_dir: Path) -> tuple[dict, list[dict]]:
    summary_path = output_dir / "proofread_summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    findings: list[dict] = []
    for path in sorted((output_dir / "results").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for issue in data.get("issues", []):
            issue = dict(issue)
            issue.setdefault("skill_name", data.get("skill_name"))
            findings.append(issue)
    severity_order = {"critical": 0, "major": 1, "minor": 2}
    findings.sort(key=lambda x: (severity_order.get(x.get("severity"), 9), x.get("location", "")))
    return summary, findings


def issue_text(issue: dict) -> dict:
    fallback = {
        "title": issue.get("issue_type", "未命名问题"),
        "description": issue.get("description", ""),
        "impact": issue.get("reason", ""),
        "suggestion": issue.get("suggested", ""),
    }
    return ISSUE_ZH.get(issue.get("issue_type"), fallback)


def render_markdown(summary: dict, findings: list[dict]) -> str:
    source = Path(summary["source"]).name
    counts = summary.get("severity_counts", {})
    lines = [
        f"# 中文审校报告：{source}",
        "",
        "## 概览",
        "",
        f"- 审校对象：`{summary['source']}`",
        f"- 版式参数：`layout={summary.get('layout')}`，`mode={summary.get('mode')}`，稿件语言 `lang={summary.get('lang')}`",
        f"- 问题总数：{summary.get('total_issues', len(findings))}",
        f"- 严重/主要/次要：{counts.get('critical', 0)} / {counts.get('major', 0)} / {counts.get('minor', 0)}",
        "- 说明：本报告使用 proofread skill 的跨学科英文期刊审校规则生成；本次 trial 同时参考了 LaTeX 源文件，以避免 PDF 文本层乱码造成误判。",
        "",
        "## 审校发现",
        "",
    ]
    for index, issue in enumerate(findings, start=1):
        text = issue_text(issue)
        severity = SEVERITY_ZH.get(issue.get("severity"), issue.get("severity", ""))
        category = CATEGORY_ZH.get(issue.get("category"), issue.get("category", ""))
        skill = SKILL_ZH.get(issue.get("skill_name"), issue.get("skill_name", ""))
        lines.extend(
            [
                f"### {index}. [{severity}] {text['title']}",
                "",
                f"- 子技能：{skill}",
                f"- 类别：{category}",
                f"- 位置：{issue.get('location', '')}",
                f"- 当前文本/证据：{issue.get('current', '')}",
                f"- 问题说明：{text['description']}",
                f"- 影响：{text['impact']}",
                f"- 修改建议：{text['suggestion']}",
                "",
            ]
        )
    return "\n".join(lines)


def render_html(summary: dict, findings: list[dict], markdown_path: Path) -> str:
    source = html.escape(Path(summary["source"]).name)
    counts = summary.get("severity_counts", {})
    rows = []
    for index, issue in enumerate(findings, start=1):
        text = issue_text(issue)
        rows.append(
            "<tr>"
            f"<td>{index}</td>"
            f"<td>{html.escape(SEVERITY_ZH.get(issue.get('severity'), issue.get('severity', '')))}</td>"
            f"<td>{html.escape(CATEGORY_ZH.get(issue.get('category'), issue.get('category', '')))}</td>"
            f"<td>{html.escape(text['title'])}</td>"
            f"<td>{html.escape(issue.get('location', ''))}</td>"
            f"<td>{html.escape(text['description'])}<br><strong>影响：</strong>{html.escape(text['impact'])}</td>"
            f"<td>{html.escape(text['suggestion'])}</td>"
            "</tr>"
        )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>中文审校报告 - {source}</title>
<style>
body{{font-family:"Microsoft YaHei","Noto Sans SC",Arial,sans-serif;margin:28px;line-height:1.65;color:#1f2933;background:#ffffff}}
h1{{font-size:26px;margin-bottom:8px}}
.meta{{background:#f8fafc;border:1px solid #e5e7eb;padding:12px;border-radius:6px;margin:0 0 18px}}
table{{border-collapse:collapse;width:100%;font-size:14px}}
td,th{{border:1px solid #ddd;padding:8px;vertical-align:top}}
th{{background:#f3f4f6;text-align:left}}
td:nth-child(1){{width:36px}}
td:nth-child(2){{width:56px}}
td:nth-child(3){{width:120px}}
td:nth-child(4){{width:190px}}
.note{{color:#52606d;font-size:13px}}
</style>
</head>
<body>
<h1>中文审校报告：{source}</h1>
<div class="meta">
<p><strong>版式参数：</strong>layout={html.escape(str(summary.get('layout')))}；mode={html.escape(str(summary.get('mode')))}；稿件语言 lang={html.escape(str(summary.get('lang')))}</p>
<p><strong>问题统计：</strong>共 {summary.get('total_issues', len(findings))} 项；严重 {counts.get('critical', 0)} 项，主要 {counts.get('major', 0)} 项，次要 {counts.get('minor', 0)} 项。</p>
<p class="note">说明：本报告使用 proofread skill 的跨学科英文期刊审校规则生成；本次 trial 同时参考了 LaTeX 源文件，以避免 PDF 文本层乱码造成误判。Markdown 版本：{html.escape(markdown_path.name)}</p>
</div>
<table>
<thead><tr><th>#</th><th>等级</th><th>类别</th><th>问题</th><th>位置</th><th>说明</th><th>建议</th></tr></thead>
<tbody>
{''.join(rows)}
</tbody>
</table>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()

    summary, findings = load_findings(args.output_dir)
    md_path = args.output_dir / "proofread_report_zh.md"
    html_path = args.output_dir / "proofread_report.html"
    html_zh_path = args.output_dir / "proofread_report_zh.html"

    markdown = render_markdown(summary, findings)
    html_report = render_html(summary, findings, md_path)
    md_path.write_text(markdown, encoding="utf-8", newline="\n")
    html_path.write_text(html_report, encoding="utf-8", newline="\n")
    html_zh_path.write_text(html_report, encoding="utf-8", newline="\n")
    print(f"Wrote {md_path}")
    print(f"Wrote {html_path}")
    print(f"Wrote {html_zh_path}")


if __name__ == "__main__":
    main()
