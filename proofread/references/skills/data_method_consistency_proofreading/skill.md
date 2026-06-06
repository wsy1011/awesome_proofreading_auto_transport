# Data and Method Consistency Proofreading

## Scope

Checks consistency of variables, units, denominators, functional units, baselines, accounting boundaries, and method-specific data claims.

## Responsibilities

- Check CO2 vs CO2e and WTW vs TTW usage.
- Check transport activity denominators such as tonne-km, TEU, vessel, voyage, vehicle-km, and passenger-km.
- Check economic metrics: CAPEX, OPEX, annualized cost, NPV, MAC, discount rate, price year, and currency.
- Check environmental and energy boundaries: operational, lifecycle, local-air-pollution, and system-wide claims.
- Check table/text consistency for reported values and units.

## Not Responsible For

- Full model-form auditing, handled by `model_assumption_proofreading`.
- Pure formatting of tables, handled by `table_proofreading`.
- Claim tone and policy hedging, handled by `claim_boundary_refinement`.

## Issue Categories

Use `data_boundary`, `emission_accounting`, or `economic_accounting`.

Recommended `issue_type` values:

- `sample_scope_mismatch`
- `system_boundary_confusion`
- `indicator_definition_missing`
- `co2_co2e_confusion`
- `wtw_ttw_confusion`
- `functional_unit_mismatch`
- `baseline_mismatch`
- `capex_opex_confusion`
- `annualized_npv_confusion`
- `mac_misinterpretation`
- `discount_rate_missing`

## Severity

- `critical`: Accounting boundary or unit error changes the main result.
- `major`: Missing denominator, baseline, or economic context makes results hard to compare.
- `minor`: Unit formatting or local label inconsistency is fixable without changing the result.
