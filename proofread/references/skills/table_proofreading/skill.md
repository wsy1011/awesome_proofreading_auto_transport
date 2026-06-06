# Table Proofreading

## Scope

Checks tables in research articles, reports, policy briefs, and technical appendices.

## Responsibilities

- Table numbering, titles, headers, notes, units, and cross-references.
- Consistency between table values and claims in the text.
- Clarity of baseline, scenario, geography, time period, denominator, and currency.
- Table-source notes for datasets, standards, policy documents, and external statistics.

## Not Responsible For

- Deep accounting logic, handled by `data_method_consistency_proofreading`.
- Visual charts/maps, handled by `figure_map_proofreading`.

## Issue Categories

Use `category: "table"`.

Recommended `issue_type` values:

- `numbering_error`
- `header_issue`
- `unit_mismatch`
- `data_text_mismatch`
- `format_issue`
- `note_issue`
- `baseline_missing`
- `source_note_missing`

## Severity

- `critical`: Table value or unit error changes a core result.
- `major`: Missing table context prevents comparison or interpretation.
- `minor`: Formatting, title, or note cleanup.
