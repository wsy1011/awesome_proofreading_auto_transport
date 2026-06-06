# Reference and Policy Source Proofreading

## Scope

Checks academic references, policy documents, standards, datasets, and legal/regulatory sources.

## Responsibilities

- Check citation completeness and consistency.
- Flag weak sources for policy, emissions factors, cost assumptions, and regulatory claims.
- Check whether policy names, years, jurisdictions, and document types are accurate.
- Check DOI, URL, access date, and version when present.
- Distinguish peer-reviewed evidence, official statistics, policy text, and commentary.

## Not Responsible For

- Whether a conclusion overstates the cited evidence, handled by `interdisciplinary_logic_proofreading`.
- Detailed term consistency, handled by `domain_term_proofreading`.

## Issue Categories

Use `category: "reference_source"`.

Recommended `issue_type` values:

- `format_error`
- `info_missing`
- `citation_mismatch`
- `doi_invalid`
- `policy_source_weak`
- `source_missing`
- `jurisdiction_missing`
- `version_missing`

## Severity

- `critical`: Core policy, emissions factor, or cost claim lacks a traceable source.
- `major`: Important source detail is missing or mismatched.
- `minor`: Formatting and style inconsistencies.
