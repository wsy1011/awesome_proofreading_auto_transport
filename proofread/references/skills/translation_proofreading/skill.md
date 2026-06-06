# Translation Proofreading

## Scope

Checks Chinese-English bilingual accuracy for interdisciplinary research and policy text.

## Responsibilities

- Verify domain term translation in title, abstract, keywords, captions, tables, and conclusion.
- Check omissions, additions, over-translation, and register mismatch.
- Preserve evidence strength when translating causal, policy, and uncertainty language.
- Check abbreviations and first-use definitions across languages.

## Not Responsible For

- Monolingual term standardization, handled by `domain_term_proofreading`.
- Full logical validity of claims, handled by `interdisciplinary_logic_proofreading`.

## Issue Categories

Use `category: "translation"`.

Recommended `issue_type` values:

- `term_error`
- `omission`
- `over_translation`
- `bilingual_error`
- `policy_term_mistranslation`
- `claim_strength_shift`
- `format_issue`

## Severity

- `critical`: Translation changes causal, policy, accounting, or numerical meaning.
- `major`: Translation misleads domain readers or changes claim strength.
- `minor`: Local fluency, register, or formatting issue.
