# Figure, Map, and Diagram Proofreading

## Scope

Checks figures, maps, charts, flow diagrams, and visual annotations in interdisciplinary research documents.

## Responsibilities

- Check figure numbering, captions, legends, units, axis labels, and source notes.
- Check map scale, projection/CRS, north arrow when needed, study-boundary labels, and legend consistency.
- Check chart text against body-text claims.
- Check whether visual scope implies a broader geography or system than the data support.

## Not Responsible For

- Table-specific structure, handled by `table_proofreading`.
- Source credibility, handled by `reference_policy_source_proofreading`.

## Issue Categories

Use `category: "figure_map"`.

Recommended `issue_type` values:

- `numbering_error`
- `caption_issue`
- `map_scale_missing`
- `legend_mismatch`
- `axis_unit_missing`
- `visual_text_mismatch`
- `source_note_missing`
- `boundary_label_missing`

## Severity

- `critical`: Visual misrepresentation changes the interpreted result or spatial boundary.
- `major`: Missing units, legends, or scope labels reduce interpretability.
- `minor`: Local formatting or caption polish.
