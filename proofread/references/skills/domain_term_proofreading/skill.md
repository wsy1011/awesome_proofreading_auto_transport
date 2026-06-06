# Domain Term Proofreading

## Scope

Checks terminology and abbreviation use in transport, energy, economics, environment, policy, and methods writing.

Primary knowledge bases:

- `references/knowledge_base/domain_terms.json`
- `references/knowledge_base/abbreviations.json`
- `references/knowledge_base/policy_terms.json`
- `references/knowledge_base/methods.json`

## Responsibilities

- Verify canonical terms, aliases, and non-preferred wording.
- Check first-use definitions for abbreviations such as AIS, ETS, WTW, TTW, LCA, NPV, MAC, and TEU.
- Flag ambiguous abbreviations when the context does not disambiguate them.
- Distinguish transport, energy, environmental, economic, policy, and methods meanings.
- Identify translation drift in domain terms, but leave sentence-level bilingual fluency to `translation_proofreading`.

## Not Responsible For

- Full causal or policy-claim evaluation, handled by `interdisciplinary_logic_proofreading` and `claim_boundary_refinement`.
- Numeric accounting checks, handled by `data_method_consistency_proofreading`.
- Citation-source quality, handled by `reference_policy_source_proofreading`.

## Issue Categories

Use `category: "terminology"`.

Recommended `issue_type` values:

- `domain_term_nonstandard`
- `abbreviation_undefined`
- `abbreviation_ambiguous`
- `term_inconsistent`
- `translation_term_error`
- `boundary_term_confusion`

## Severity

- `critical`: Term confusion changes an accounting boundary or core conclusion, such as WTW vs TTW.
- `major`: Non-standard or ambiguous terminology could mislead readers or reviewers.
- `minor`: Local wording can be made more standard without changing the argument.

## Output

Follow `../_base_output_format.md`. Put every finding in `issues`.
