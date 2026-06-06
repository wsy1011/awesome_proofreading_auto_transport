# Model Assumption Proofreading

## Scope

Checks whether optimization, simulation, forecasting, econometric, assessment, and scenario models state their assumptions clearly enough for research claims to be interpretable.

## Responsibilities

- Check objective functions, constraints, baselines, parameters, and scenario definitions.
- Check whether causal methods state identification assumptions.
- Check whether optimization outputs are framed as model results rather than actual decisions.
- Check whether LCA, emissions accounting, or cost models state system boundary and functional unit.
- Check sensitivity, uncertainty, and robustness claims.

## Not Responsible For

- General language editing, handled by `language_proofreading`.
- Numeric unit reconciliation, handled by `data_method_consistency_proofreading`.
- Reference verification, handled by `reference_policy_source_proofreading`.

## Issue Categories

Use `category: "model_assumption"`.

Recommended `issue_type` values:

- `assumption_missing`
- `constraint_missing`
- `scenario_baseline_unclear`
- `uncertainty_omitted`
- `optimization_interpretation_error`
- `identification_assumption_missing`
- `functional_unit_missing`

## Severity

- `critical`: Missing assumptions make the model result uninterpretable or invalidate the claim.
- `major`: Missing assumptions materially reduce reproducibility or comparability.
- `minor`: Assumption is present but should be stated more clearly.
