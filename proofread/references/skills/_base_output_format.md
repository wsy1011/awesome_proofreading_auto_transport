# Standardized Base Output Format

All proofreading agents must return valid JSON. Use UTF-8, do not wrap the JSON in Markdown fences, and put every finding in the top-level `issues` array.

```json
{
  "skill_name": "domain_term_proofreading",
  "segment_id": "S2_5",
  "page_number": 12,
  "issues": [
    {
      "category": "terminology",
      "severity": "major",
      "issue_type": "term_inconsistent",
      "location": "P42",
      "description": "Boundary term is inconsistent",
      "current": "WTW emissions are described as onboard fuel combustion.",
      "suggested": "Use TTW for onboard fuel combustion, or expand the calculation to WTW.",
      "reason": "WTW includes upstream fuel production; TTW is onboard use only.",
      "rule": "knowledge_base/domain_terms.json"
    }
  ],
  "summary": {
    "total_issues": 1,
    "critical_count": 0,
    "major_count": 1,
    "minor_count": 0
  },
  "status": "warning"
}
```

## Required Fields

| Field | Type | Required | Notes |
|---|---|---|---|
| `skill_name` | string | yes | Must match the skill directory name. |
| `segment_id` | string | yes | Paragraph, table, figure, or reference identifier. |
| `page_number` | int/string/null | yes | Use `null` if unavailable. |
| `issues` | array | yes | Empty array when no issue is found. |
| `summary` | object | yes | Count by severity. |
| `status` | string | yes | `pass`, `warning`, or `fail`. |

## Issue Fields

| Field | Required | Notes |
|---|---|---|
| `category` | yes | One of the category values below. |
| `severity` | yes | `critical`, `major`, or `minor`. |
| `issue_type` | yes | Specific machine-readable issue type. |
| `location` | yes | Paragraph ID, table cell, figure ID, or reference ID. |
| `description` | yes | Concise issue description. |
| `current` | yes | Original text or value. |
| `suggested` | yes | Replacement, correction, or concrete action. |
| `reason` | recommended | Evidence, rule, or boundary explanation. |
| `rule` | optional | Knowledge-base file, style rule, or source standard. |

## Severity

| Severity | Definition | Action |
|---|---|---|
| `critical` | Could invalidate a core result, causal interpretation, accounting boundary, or policy/investment implication. | Must fix. |
| `major` | Affects credibility, consistency, comparability, or interpretability but may not overturn the whole argument. | Strongly recommended. |
| `minor` | Local wording, format, clarity, citation, or consistency issue that does not change the main conclusion. | Optional but useful. |

## Categories and Issue Types

| Category | Typical issue types | Main owner |
|---|---|---|
| `language` | `grammar`, `punctuation`, `number_usage`, `unit_format`, `logic_coherence`, `typo` | `language_proofreading` |
| `terminology` | `domain_term_nonstandard`, `abbreviation_undefined`, `abbreviation_ambiguous`, `term_inconsistent`, `translation_term_error` | `domain_term_proofreading`, `translation_proofreading` |
| `research_logic` | `causal_overclaim`, `evidence_mismatch`, `method_result_mismatch`, `scope_overclaim`, `policy_overreach` | `interdisciplinary_logic_proofreading` |
| `data_boundary` | `sample_scope_mismatch`, `temporal_scope_mismatch`, `spatial_scope_mismatch`, `system_boundary_confusion`, `indicator_definition_missing` | `data_method_consistency_proofreading` |
| `emission_accounting` | `co2_co2e_confusion`, `wtw_ttw_confusion`, `functional_unit_mismatch`, `baseline_mismatch` | `data_method_consistency_proofreading` |
| `economic_accounting` | `capex_opex_confusion`, `annualized_npv_confusion`, `mac_misinterpretation`, `discount_rate_missing` | `data_method_consistency_proofreading` |
| `model_assumption` | `assumption_missing`, `constraint_missing`, `scenario_baseline_unclear`, `uncertainty_omitted`, `optimization_interpretation_error` | `model_assumption_proofreading` |
| `table` | `numbering_error`, `header_issue`, `unit_mismatch`, `data_text_mismatch`, `note_issue` | `table_proofreading` |
| `figure_map` | `caption_issue`, `map_scale_missing`, `legend_mismatch`, `axis_unit_missing`, `visual_text_mismatch` | `figure_map_proofreading` |
| `reference_source` | `format_error`, `policy_source_weak`, `source_missing`, `citation_mismatch`, `doi_invalid` | `reference_policy_source_proofreading` |
| `translation` | `term_error`, `omission`, `over_translation`, `bilingual_error`, `policy_term_mistranslation` | `translation_proofreading` |
| `claim_boundary` | `scope_overclaim`, `causal_overclaim`, `readiness_overclaim`, `normative_overclaim`, `policy_strength_mismatch` | `claim_boundary_refinement` |

## Legacy Compatibility

Merging scripts may still encounter skill-specific arrays from older generated outputs. Normalize recognized `*_issues` arrays to `issues`.

For this fork, new outputs should use only the categories listed above. Do not introduce upstream single-domain category names in new results.
