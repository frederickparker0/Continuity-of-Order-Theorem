# Turbulence Path Functional Candidate

Research originator and project steward: **Frederick M. Parker**.

## Status

```text
LOCAL_EMPIRICAL_CANDIDATE_NO_GENERAL_TURBULENCE_THEOREM
```

This note states the narrow turbulence math candidate without claiming a general turbulence solution.

## Candidate Statement

Within clean ordinary-Re observed boundary-layer PIV cutouts, for early observed flow paths satisfying locked preprocessing and holdout assumptions, the frozen:

```text
cot_energy_growth_contrast
```

path functional predicts late-window downstream energy-growth direction better than the locked baseline class, with NTR retained as a failure boundary.

## Formal Instantiation

| Field | Current value |
| --- | --- |
| `D` | clean ordinary-Re Deep Blue PIV cutouts from `BLexp_Re1780`, `BLexp_Re2200`, and `BLexp_Re600` |
| `A` | fixed observed PIV rows, fixed cutout geometry, early/late split frozen before scoring, train-only orientation, train-only baseline selection, no post-score feature repair |
| `P` | early observed cutout path windows from ordered PIV states |
| `F_COT(P)` | `cot_energy_growth_contrast` |
| `B` / `Y` | late-window `future_right_dominant`, a binary direction of downstream energy-growth asymmetry |
| `S(P)` / baseline | energy, mean `ux`, absolute vorticity, vorticity growth, shear growth, time, x-position, and hash controls |
| local result | C12 median ordinary holdout AUC `0.6903`; minimum ordinary holdout AUC `0.6083`; best train-selected baseline beaten in `3 / 3` holdouts |
| failure boundaries | NTR fails the tested COT diagnostic-prediction family; Airfoil C6 fails persistence-independent prediction for its tested feature family |

## What The Local Result Supports

```text
COT has a locally frozen ordinary-Re PIV late-window prediction candidate.
```

It supports a branch-specific empirical proposition, not a general law.

## What It Does Not Support

It does not support:

- COT solves turbulence;
- COT predicts full transition;
- COT explains all turbulent boundary layers;
- NTR fails generally;
- Airfoil validates COT;
- benchmark recovery proves the theorem.

## Required Upgrade

The candidate needs:

1. external replication;
2. stronger physics-grade baselines;
3. confidence intervals or permutation/bootstrap uncertainty;
4. a mechanism connecting the path functional to flow-structure evolution;
5. formal preservation of NTR and Airfoil as failure boundaries;
6. a pre-scored protocol that freezes target, feature, split, baseline, pass threshold, and kill condition before scoring.

## Kill Condition

If external replication fails, the claim must narrow to the Deep Blue ordinary-Re PIV family or the failed condition must become part of the formal boundary.
