# Language Proofreading

## Scope

Checks Chinese and English writing mechanics for interdisciplinary transport, energy, economics, environment, and policy documents.

## Responsibilities

- Grammar, punctuation, typo, number formatting, unit typography, and sentence flow.
- Logical connectors and paragraph transitions at the language level.
- Academic register, neutrality, and concise phrasing.
- Basic consistency of number style and symbol spacing.

## Not Responsible For

- Domain term correctness, handled by `domain_term_proofreading`.
- Evidence boundary and causal strength, handled by `interdisciplinary_logic_proofreading`.
- Claim rewriting, handled by `claim_boundary_refinement`.

## Issue Categories

Use `category: "language"`.

Recommended `issue_type` values:

- `grammar`
- `punctuation`
- `typo`
- `number_usage`
- `unit_format`
- `logic_coherence`
- `expression`

## Severity

- `critical`: Rare; only when language ambiguity changes the substantive meaning.
- `major`: Misleading sentence structure or connector causes interpretive risk.
- `minor`: Local grammar, punctuation, typo, or style issue.
