# Interdisciplinary Logic Proofreading

## Scope

Checks whether the argument chain is coherent across research question, data, method, results, interpretation, and policy implications.

The core review chain is:

`research question -> data boundary -> method/model -> results -> interpretation -> policy implication`

## Responsibilities

- Separate causal claims from correlation, prediction, optimization, scenario, and descriptive findings.
- Check whether spatial, temporal, and sample boundaries support the stated conclusion.
- Flag policy recommendations whose strength exceeds the evidence.
- Detect interpretation gaps between method type and allowed claim type.
- Identify contradictions across research objective, data scope, and conclusion.

## Not Responsible For

- Detailed equation or constraint auditing, handled by `model_assumption_proofreading`.
- Unit and accounting reconciliation, handled by `data_method_consistency_proofreading`.
- Style-only hedging, handled by `claim_boundary_refinement`.

## Issue Categories

Use `category: "research_logic"`.

Recommended `issue_type` values:

- `causal_overclaim`
- `evidence_mismatch`
- `method_result_mismatch`
- `scope_overclaim`
- `policy_overreach`
- `external_validity_gap`
- `result_interpretation_error`

## Severity

- `critical`: The issue can overturn the core conclusion, causal interpretation, or policy implication.
- `major`: The issue materially weakens the argument or requires narrower wording.
- `minor`: The issue is local and can be fixed by adding a scope marker or qualifying phrase.

## Output

Follow `../_base_output_format.md`.
