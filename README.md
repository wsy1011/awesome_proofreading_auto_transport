# Awesome Proofreading Auto - Transport, Energy, Economics, Environment, Policy Fork

AI-assisted proofreading and review skill for interdisciplinary research documents across transport, energy, economics, environment, and policy.

This fork adapts the original proofreading-agent architecture from a single-domain workflow into a research-review assistant for papers, policy briefs, project reports, proposals, and technical documentation.

## What It Checks

The skill is designed for work where transport systems, energy transition, environmental accounting, economic analysis, and policy interpretation meet.

It checks:

- Domain terms and abbreviations: AIS, TEU, WTW, TTW, CO2e, ETS, NPV, MAC, LCA.
- Data and unit consistency: tonne-km, TEU, vessel call, voyage, kWh, tCO2, tCO2e, USD/tCO2e.
- Research logic: causal claims, scope boundaries, sample/time/geography limits.
- Model assumptions: optimization, simulation, forecasting, econometrics, LCA, scenario analysis.
- Economic and emissions accounting: CAPEX/OPEX, annualized cost, NPV, MAC, CO2/CO2e, WTW/TTW.
- Policy interpretation: whether recommendations exceed the evidence base.
- Tables, figures, maps, references, policy sources, bilingual text, and claim wording.

The core review chain is:

```text
research question -> data boundary -> method/model -> results -> interpretation -> policy implication
```

## The 10 Review Skills

| # | Skill | Main responsibility |
|---|---|---|
| 1 | `language_proofreading` | Grammar, punctuation, academic language, number/unit formatting |
| 2 | `domain_term_proofreading` | Cross-domain terminology and abbreviations |
| 3 | `interdisciplinary_logic_proofreading` | Research logic, evidence strength, scope and policy interpretation |
| 4 | `data_method_consistency_proofreading` | Variables, units, baselines, functional units, economic/emissions accounting |
| 5 | `model_assumption_proofreading` | Model assumptions, constraints, scenarios, uncertainty, reproducibility |
| 6 | `table_proofreading` | Table values, titles, units, notes, cross-references |
| 7 | `figure_map_proofreading` | Figures, charts, maps, diagrams, legends, spatial boundaries |
| 8 | `reference_policy_source_proofreading` | Academic references, policy sources, standards, datasets |
| 9 | `translation_proofreading` | Chinese-English term and claim-strength consistency |
| 10 | `claim_boundary_refinement` | Causality, scope, readiness, and policy-strength wording |

## Knowledge Bases

The repository includes a complete first-version knowledge-base file set for this fork. It is not a universal ontology for every term in every discipline, but it is a real, queryable, bilingual terminology and review-rule package that covers the core transport, energy, economics, environment, policy, and methods concepts used by this skill.

```text
proofread/references/knowledge_base/
  abbreviations.json
  domain_terms.json
  units_and_dimensions.json
  transport_indicators.json
  energy_indicators.json
  economic_indicators.json
  environment_indicators.json
  policy_terms.json
  methods.json
  claim_boundaries.json
```

Use the lookup tool directly:

```bash
python proofread/scripts/lookup_knowledge.py WTW --kb all
python proofread/scripts/lookup_knowledge.py --ambiguous ETS
python proofread/scripts/lookup_knowledge.py --issue-pattern causal
python proofread/scripts/lookup_knowledge.py --stats
```

Each record is designed for review work, not only glossary display. Entries include canonical English wording, Chinese translation where relevant, aliases, non-preferred wording, usage boundaries, common misuse patterns, units, required context, or claim-boundary rules.
`lookup_term.py` remains as a backward-compatible entry point for existing prompts and tests.

## Severity

| Severity | Meaning | Action |
|---|---|---|
| `critical` | Could invalidate a core result, causal interpretation, accounting boundary, or policy/investment implication. | Must fix. |
| `major` | Affects credibility, consistency, comparability, or interpretability. | Strongly recommended. |
| `minor` | Local wording, formatting, clarity, citation, or consistency issue. | Optional but useful. |

## Usage

Install the `proofread/` directory into the skills directory used by your agent platform, or load it directly from this repository if your platform supports project-local skills.

```bash
/proofread path/to/document.docx --mode=medium --lang=en --report-lang=zh
/proofread path/to/article.pdf --layout=double --mode=hard --lang=en --report-lang=en
/proofread path/to/policy_brief.md --mode=easy --lang=zh --report-lang=zh
/proofread path/to/translated_article.docx --mode=medium --lang=bilingual --report-lang=zh
```

Language modes:

- `--lang=en`: default mode for English journal manuscripts and reports.
- `--lang=zh`: Chinese manuscripts, policy reports, and project documents.
- `--lang=bilingual`: Chinese-English translation, bilingual terminology, and claim-strength consistency.

Report language:

- `--lang` describes the manuscript language.
- `--report-lang=zh|en` describes the generated report language.
- For Chinese-speaking authors reviewing English journal manuscripts, use `--lang=en --report-lang=zh`.
- Existing JSON findings can be rendered as a UTF-8 Chinese report with:

```bash
python proofread/scripts/render_chinese_report.py output_document_proofread
```

Run modes:

- `hard`: each skill runs separately; best for final review.
- `medium`: four grouped passes; default balanced mode.
- `easy`: all skills in one pass; quick screening.

## External Sources

`proofread/references/external_sources/` can hold raw vocabulary downloads and source manifests for resources such as TRT, OEO, STW, GEMET, GCMD, EuroVoc, UN/UNESCO vocabularies, and related thesauri.

Large raw downloads are intentionally ignored by Git:

```text
proofread/references/external_sources/raw/
proofread/references/external_sources/pages/
```

Keep only lightweight source inventories or extracted, curated JSON records in the repository.

## What This Tool Does Not Do

- It does not prove factual correctness of datasets or policy claims.
- It does not replace expert review in transport, energy, economics, environment, or policy.
- It does not automatically validate causal identification.
- It does not make deployment-ready policy recommendations.
- It flags risks and inconsistencies for human review.

## Examples and Regression Fixtures

The `examples/` directory contains small review fixtures for checking whether the skill catches the intended issue types:

```text
examples/sample_transport_energy_policy_en.md
examples/sample_bilingual_terms.md
examples/expected_issues.json
```

These fixtures cover causal overclaim, scope overclaim, CO2/CO2e confusion, WTW/TTW confusion, MILP interpretation, economic functional-unit mismatch, DID identification gaps, policy-strength mismatch, and bilingual terminology errors.

## License

This fork keeps the upstream project license: CC BY-NC-SA 4.0.
