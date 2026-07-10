# Core Definitions and Claim Grammar

Research originator and project steward: **Frederick M. Parker**.

## Status

```text
FORMAL_GRAMMAR_CANDIDATE
```

This file defines the reusable mathematical grammar for COT branch claims. It is not proof by itself.

## Definition 1: State Space

Let `X` be a declared state space.

Each state `x in X` must be observed, source-admitted, or reproducibly derived from observed/source-admitted data.

## Definition 2: Ordered Path

An admissible path is a finite ordered tuple:

```text
P = (x_0, x_1, ..., x_n)
```

where each `x_i in X`, and the order relation is declared before scoring.

Allowed order sources include:

- time order;
- material-path order;
- sequence order;
- source acquisition order;
- update-step order in a declared model.

The order source must be meaningful for the branch. Arbitrary sorting does not qualify.

## Definition 3: Summary Comparator

A comparator is a non-COT summary:

```text
S(P)
```

or pointwise / aggregate form:

```text
S(x_i), A(P)
```

The comparator may be a baseline statistic, physical model output, conventional feature set, or strong external method, but it must be frozen before evaluation.

## Definition 4: COT Functional

A COT candidate is a frozen path-history functional:

```text
F_COT(P)
```

All coefficients, thresholds, residuals, orientation rules, and interpretation rules must be locked before heldout scoring.

## Definition 5: Boundary

A boundary `B` is the target event, transition, regime change, failure surface, or constraint to be recovered, detected, ranked, or bounded.

The branch must declare:

- how `B` is measured;
- where `B` comes from;
- what uncertainty or tolerance applies;
- what makes a prediction wrong.

## Definition 6: Admissibility

Admissibility conditions `A` state what data, transformations, order relations, and derivations are legal.

For COT, admissibility requires:

- source-admitted or observed data;
- no hidden target leakage;
- no post-hoc coefficient repair;
- no branch evidence imported from another branch;
- no proof premise imported from a comparator theory.

## Claim Grammar

A branch claim must fit this structure:

```text
For paths P drawn from domain D, under admissibility conditions A,
the frozen functional F_COT(P) recovers, ranks, detects, or constrains
boundary B at least as well as comparator S(P), under metric M,
tolerance T, and baseline set K.
```

## Promotion Requirement

A claim cannot promote unless it declares:

```text
D, X, P, A, F_COT, B, S(P), M, T, K
```

and also declares:

```text
calibration data, heldout data, mutation controls, wrong-form controls,
uncertainty, and kill conditions.
```

## Kill Rule

If the candidate depends on hidden tuning, reused target information, undefined coefficients, missing source provenance, or overbroad branch language, the claim is quarantined until rebuilt.
