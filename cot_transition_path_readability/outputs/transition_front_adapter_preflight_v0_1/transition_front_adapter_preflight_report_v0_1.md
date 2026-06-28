# Transition-Front Adapter Preflight v0.1

Status: `FRONT_ADAPTER_PREFLIGHT_READY_FOR_NO_SCORE_ROW_DESIGN`

This audit checks schema and adapter readiness only. It does not score COT, import evidence, or promote any branch.

## Summary

- schema fields: `28`
- required schema fields: `25`
- high-leakage fields requiring controls: `10`
- branch adapters mapped: `6`
- primary adapters ready for no-score row design: `2`
- evidence-import violations: `0`
- example rows: `2`
- example-field violations: `0`

## Adapter Readiness

| branch | readiness | reason |
|---|---|---|
| fracture | ready_for_no_score_row_design | primary physical-front adapter with phi/Gamma candidates |
| turbulence | ready_for_no_score_row_design | primary physical-front adapter with phi/Gamma candidates |
| protein_folding | review | claim status needs manual boundary review |
| desi_vacuum_energy | discipline_donor_only | not admitted as physical front adapter |
| parent_cot_alignment | discipline_donor_only | not admitted as physical front adapter |
| future_plasma_reconnection | candidate_requires_source_intake | future adapter needs source and protocol admission |

## Boundary

Allowed: front-row schema and adapter completeness work.

Forbidden: using this preflight as evidence for fracture, turbulence, folding, DESI, or any theorem claim.
