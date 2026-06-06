---
name: proofread
description: Interdisciplinary proofreading and review skill for transport, energy, economics, environment, and policy research documents. Runs 10 specialized proofreading checks with parallel agents and generates structured JSON/HTML review reports. Triggered by /proofread.
---

# Interdisciplinary Proofreading Skill

This skill reviews research manuscripts, reports, policy briefs, proposals, and technical documents across:

- Transport and maritime/logistics systems
- Energy transition and infrastructure
- Economics and cost-benefit analysis
- Environmental accounting and impact assessment
- Policy, governance, and regulation

The core review logic is:

`research question -> data boundary -> method/model -> results -> interpretation -> policy implication`

It is not a general fact verifier and does not replace expert judgment. It flags wording, consistency, boundary, evidence, and reporting risks that a human author or reviewer should inspect.

## Resource Paths

All resources are relative to `{SKILL_DIR}`.

| Resource | Path | Purpose |
|---|---|---|
| Skill definitions | `references/skills/{skill_name}/skill.md` | Agent task rules |
| Checklists | `references/skills/{skill_name}/checklist.md` | Step-by-step checks |
| Base output schema | `references/skills/_base_output_format.md` | JSON output contract |
| Knowledge bases | `references/knowledge_base/*.json` | Terms, units, indicators, methods, claim boundaries |
| Knowledge lookup | `scripts/lookup_knowledge.py` (`lookup_term.py` compatible) | Term, abbreviation, unit, method, and claim-boundary query |
| Chinese report renderer | `scripts/render_chinese_report.py` | Render saved JSON findings as UTF-8 Chinese Markdown/HTML |
| HTML template | `assets/report_template.html` | Report rendering template |

## Usage

```bash
/proofread <file_path> [--layout single|double] [--mode hard|medium|easy] [--lang en|zh|bilingual] [--report-lang zh|en]
```

Examples:

```bash
/proofread paper.docx --mode=medium --lang=en --report-lang=zh
/proofread article.pdf --layout=double --mode=hard --lang=en --report-lang=en
/proofread policy_brief.md --mode=easy --lang=zh --report-lang=zh
/proofread translated_article.docx --mode=medium --lang=bilingual --report-lang=zh
```

If `--layout` is omitted for a PDF, ask whether the document is single-column or double-column.

If `--lang` is omitted, default to `en` for journal manuscripts and technical papers. Use `zh` for Chinese-only reports and `bilingual` when the document contains parallel Chinese-English text or translation review is requested.

`--lang` is the manuscript language, not the report language. Use `--report-lang=zh` when an English manuscript should produce a Chinese review report. If `--report-lang` is omitted, default to `zh` for Chinese-speaking local review contexts and `en` for English-only publishing workflows.

## The 10 Skills

| # | Directory | Purpose |
|---|---|---|
| 1 | `language_proofreading` | Grammar, punctuation, number style, academic language |
| 2 | `domain_term_proofreading` | Cross-domain terminology and abbreviations |
| 3 | `interdisciplinary_logic_proofreading` | Evidence, methods, results, interpretation, policy logic |
| 4 | `data_method_consistency_proofreading` | Variables, units, baselines, boundaries, economic/emissions accounting |
| 5 | `model_assumption_proofreading` | Model assumptions, scenarios, constraints, uncertainty |
| 6 | `table_proofreading` | Table titles, units, values, notes, source alignment |
| 7 | `figure_map_proofreading` | Figures, charts, maps, diagrams, legends, spatial boundaries |
| 8 | `reference_policy_source_proofreading` | References, policy sources, datasets, standards |
| 9 | `translation_proofreading` | Chinese-English bilingual accuracy and claim-strength preservation |
| 10 | `claim_boundary_refinement` | Scope, causality, readiness, and policy-strength refinement |

## Run Modes

| Mode | Grouping | Use |
|---|---|---|
| `hard` | Each skill runs separately | Final manuscript/report review |
| `medium` | Four complementary groups | Default balanced review |
| `easy` | All skills in one group | Quick screening |

### Medium Groups

| Group | Skills | Rationale |
|---|---|---|
| A | `language_proofreading`, `claim_boundary_refinement` | Text clarity and conclusion wording |
| B | `domain_term_proofreading`, `translation_proofreading` | Terms and bilingual consistency |
| C | `interdisciplinary_logic_proofreading`, `data_method_consistency_proofreading`, `model_assumption_proofreading` | Research logic, data/method consistency, assumptions |
| D | `reference_policy_source_proofreading`, `table_proofreading`, `figure_map_proofreading` | Document evidence objects |

Do not run more than 3 proofreading agents concurrently.

## Knowledge Lookup

Use the lookup tool when a term, abbreviation, unit, method, or claim-boundary pattern needs support:

```bash
python {SKILL_DIR}/scripts/lookup_knowledge.py WTW --kb all
python {SKILL_DIR}/scripts/lookup_knowledge.py --ambiguous ETS
python {SKILL_DIR}/scripts/lookup_knowledge.py --issue-pattern causal
python {SKILL_DIR}/scripts/lookup_knowledge.py --stats
```

Available knowledge bases:

- `domain_terms.json`
- `abbreviations.json`
- `units_and_dimensions.json`
- `transport_indicators.json`
- `energy_indicators.json`
- `economic_indicators.json`
- `environment_indicators.json`
- `policy_terms.json`
- `methods.json`
- `claim_boundaries.json`

## Output Requirements

Every skill must follow `references/skills/_base_output_format.md`.

Required issue fields:

- `category`
- `severity`
- `issue_type`
- `location`
- `description`
- `current`
- `suggested`
- `reason`
- `rule`

Severity definitions:

- `critical`: may invalidate a core result, causal interpretation, accounting boundary, or policy/investment implication.
- `major`: affects credibility, consistency, comparability, or interpretability.
- `minor`: local wording, formatting, clarity, citation, or consistency issue.

## Execution Outline

1. Extract document text, tables, images, and figures into `output_{docname}/`.
2. Split text into numbered chunks such as `[P0]`, `[P1]`.
3. Dispatch skill groups according to `--mode`, with at most 3 concurrent agents.
4. Each agent reads only the chunk and relevant auxiliary data.
5. Each agent writes valid JSON under `output_{docname}/chunks/`.
6. Merge chunk JSON files by skill into `output_{docname}/results/`.
7. Generate the HTML report using `assets/report_template.html` or render saved JSON findings with `scripts/render_chinese_report.py` when `--report-lang=zh`.
8. Report issue counts, severity counts, and final report path.

## Merge Compatibility

New skill names:

```python
SKILLS = [
    "language_proofreading",
    "domain_term_proofreading",
    "interdisciplinary_logic_proofreading",
    "data_method_consistency_proofreading",
    "model_assumption_proofreading",
    "table_proofreading",
    "figure_map_proofreading",
    "reference_policy_source_proofreading",
    "translation_proofreading",
    "claim_boundary_refinement",
]
```

Older outputs may use skill-specific arrays instead of the standard top-level `issues` array. Normalize any recognized `*_issues` array to `issues` before report generation.

## Evidence Boundaries

Always flag:

- Causal language unsupported by causal design.
- Local sample findings generalized beyond spatial, temporal, or sample scope.
- CO2/CO2e, WTW/TTW, unit, or functional-unit confusion.
- CAPEX/OPEX/annualized cost/NPV/MAC confusion.
- Optimization or scenario results framed as observed behavior or mandatory policy.
- Policy recommendations stronger than the evidence base.
