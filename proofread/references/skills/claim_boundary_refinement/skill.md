# Claim Boundary Refinement

## Scope

Improves conclusion, abstract, policy implication, and discussion wording so that claims match the evidence boundary.

## Responsibilities

- Replace over-strong causal, universal, readiness, and normative language.
- Add spatial, temporal, sample, scenario, and method-boundary qualifiers.
- Keep the original meaning but reduce overclaim risk.
- Use `knowledge_base/claim_boundaries.json` as a guide.

## Not Responsible For

- Finding all accounting errors, handled by `data_method_consistency_proofreading`.
- Verifying references, handled by `reference_policy_source_proofreading`.
- Full argument validity, handled by `interdisciplinary_logic_proofreading`.

## Issue Categories

Use `category: "claim_boundary"`.

Recommended `issue_type` values:

- `scope_overclaim`
- `causal_overclaim`
- `readiness_overclaim`
- `normative_overclaim`
- `policy_strength_mismatch`
- `certainty_overstatement`

## Severity

- `critical`: Overclaim could mislead policy, investment, or headline interpretation.
- `major`: Claim needs narrower wording to match method and evidence.
- `minor`: Hedge or scope phrase would improve precision.
