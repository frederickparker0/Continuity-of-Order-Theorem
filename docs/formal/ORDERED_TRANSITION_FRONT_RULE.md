# Ordered Transition-Front Rule

Research originator and project steward: **Frederick M. Parker**.

## Status

```text
FORMAL_RULE_CANDIDATE_NO_PROMOTION
```

This packet strengthens the COT bridge among event order, transfer order, action-phase order, and transition-front order.

It is a rule candidate, not proof.

## Purpose

The current weak link is the transition-front side. Recent turbulence work showed that an instantaneous front detector is not enough. A detector can say where a front-like state exists at one ordered index, but it does not by itself define an ordered transition rule.

This rule states what COT must require before a front can count as an ordered transition-front object.

## Core Rule

An admissible COT transition front requires all four layers:

```text
detector state + ordered change + support continuity + control survival
```

Detector state alone is partial evidence only.

## Objects

Let:

```text
P = (x_0, x_1, ..., x_n)
```

be an ordered path of observed or source-admitted states.

Let `Omega_i` be the observed support domain at order index `i`.

Let:

```text
D_i(q) in {0, 1}
```

be a frozen detector at support location or cell `q in Omega_i`.

`D_i(q) = 1` means the detector marks `q` as front-present, transition-present, or boundary-present at index `i`.

The detector must be source-grounded or frozen before scoring.

## Detector Is Not A Transition Rule

The detector surface at one index is:

```text
F_i = {q in Omega_i : D_i(q) = 1}
```

`F_i` is a front-presence set.

It is not yet an ordered transition front.

This distinction is required because an instantaneous T/NT detector, edge detector, threshold, leading edge, or phase marker can locate a state without proving how the state changes through ordered history.

## Ordered Change Rule

A support location `q` has an admissible front transition at index `i` only if a stable pre-state changes into a stable post-state under a frozen hysteresis window.

For window size `k >= 1`, define:

```text
pre_0(q, i, k)  = D_j(q) = 0 for all j in [i-k, ..., i-1]
post_1(q, i, k) = D_j(q) = 1 for all j in [i, ..., i+k]
```

Then:

```text
T_i(q) = +1 if pre_0(q, i, k) and post_1(q, i, k)
T_i(q) = -1 if pre_1(q, i, k) and post_0(q, i, k)
T_i(q) = 0 otherwise
```

where `pre_1` and `post_0` are the reversed detector states.

This creates a signed ordered transition object:

```text
T_i : Omega_i -> {-1, 0, +1}
```

## Support-Continuity Rule

A transition cannot be promoted from isolated flips alone.

For a transition at `q` to belong to a front, it must be support-continuous with neighboring transition evidence.

There must be a frozen neighborhood or correspondence rule:

```text
H_i(q) subset Omega_(i+1)
```

such that the transition at `q` is paired with reachable support at the next ordered index.

The reachable support must preserve the post-transition detector state implied by `T_i(q)`.
For a `+1` transition, reachable support must remain detector-present at `i+1`.
For a `-1` transition, reachable support must remain detector-absent at `i+1`.
Mapping to any arbitrary existing cell is not enough.

The branch must declare one of:

- spatial neighborhood continuity;
- material-path continuity;
- source-to-detector support continuity;
- graph/update-neighborhood continuity;
- source-admitted correspondence.

If no support-continuity rule exists, the object remains detector-change evidence, not transition-front evidence.

## Ordered Front Object

The ordered transition front is the set:

```text
Gamma_i = {q in Omega_i : T_i(q) != 0 and support-continuity holds}
```

`Gamma_i` is admissible only if:

1. detector `D_i` is frozen;
2. hysteresis window `k` is frozen;
3. support map `H_i` is frozen;
4. uncertainty rule is frozen;
5. wrong-order controls fail;
6. summary and magnitude baselines do not absorb the signal.

## Integrated COT Bridge

The same rule pattern can be read across branches:

| COT layer | Formal role | Branch expression |
| --- | --- | --- |
| Event order | `i < j` in the path | source event before detector event; state before transition; phase before update |
| Transfer order | support-continuity `H_i` | lawful handoff from source to detector or front cell to front cell |
| Action-phase order | `S = kappa_A phi` where phase data are admitted | Planck/action-phase recovery target |
| Transition-front order | `Gamma_i` from signed stable detector change plus support continuity | turbulence front, crack front, plasma reconnection front, combustion/flame front |

This bridge does not import evidence across branches. It only states a shared grammar.

## Claim Grammar

A branch may state an ordered transition-front claim only in this form:

```text
For admitted ordered states P in domain D, detector D, hysteresis k,
support map H, and uncertainty U all frozen before scoring,
the ordered front object Gamma_i detects, ranks, or constrains boundary B
better than comparator set K under metric M and tolerance T.
```

## Pass Requirements

An ordered transition-front candidate must pass:

- source/provenance admission;
- detector freeze before target review;
- hysteresis/window freeze before target review;
- support-continuity freeze before target review;
- post-transition-state preservation under the support map;
- uncertainty intervals;
- same-time detector baseline;
- magnitude-only baseline;
- persistence baseline;
- reversed-order control;
- shuffled-order control;
- wrong-threshold or wrong-front mutation;
- branch-specific physical/statistical baseline.

## Kill Conditions

Kill or quarantine the claim if:

- the detector is admitted but the ordered transition rule is invented later;
- the front rule is inferred from failed scored routes;
- a same-time detector baseline absorbs the signal;
- a magnitude or persistence baseline ties or beats the primary;
- time reversal or order shuffle still performs;
- support continuity is undefined;
- support continuity maps only to state-incompatible support;
- uncertainty crosses zero effect;
- source data are missing or substituted;
- another branch's proof or success is imported as evidence.

## Application To The Current Weak Point

Lee and Zaki (2018)-style instantaneous T/NT detection can support:

```text
D_i(q)
```

It cannot alone support:

```text
T_i(q), H_i(q), or Gamma_i
```

unless an ordered transition rule, support-continuity rule, sign convention, hysteresis window, and uncertainty rule are separately frozen from source-admitted or pre-target material.

Therefore the current C451/C452 rejection is not a failure of the whole hypothesis. It is a correct boundary:

```text
detector admitted in principle != ordered transition-front rule admitted
```

## Hardening Test Matrix

The rule is backed by a small local validator:

```text
tools/ordered_transition_front_rule.py
```

and focused tests:

```text
tests/test_ordered_transition_front_rule.py
```

Current hardening cases:

| Test case | Expected result | Reason |
| --- | --- | --- |
| Detector-only stable `0 -> 1` with no support map | reject `Gamma_i` | detector change without support continuity is not a front |
| Stable `0 -> 1` with frozen identity support map | admit one `Gamma_i` candidate | detector state, ordered change, and support continuity all exist |
| Flicker `0,1,0,1,0` | reject transition | no stable pre/post hysteresis window |
| Reversed-order control | preserve opposite sign only | ordered claim cannot survive reversal as the same positive transition |
| Always-present detector `1,1,1,1` | reject transition | front presence is not front transition |
| Support map points to off-state target after `0 -> 1` | reject `Gamma_i` | support continuity must preserve the post-transition detector state |

Focused validation result:

```text
python -m pytest tests\test_ordered_transition_front_rule.py -q
6 passed
```

Related guardrail validation result:

```text
python -m pytest tests\test_ordered_transition_front_rule.py tests\test_cot_foundational_physics_boundary.py tests\test_cot_data_intake_and_proof_machine.py -q
15 passed
```

Full local suite validation result:

```text
python -m pytest tests -q
80 passed
```

## Refined Combined Hypothesis

The integrated hypothesis becomes:

```text
COT tests whether event order, transfer order, action-phase order,
and transition-front order are different observable faces of one
deeper path-order constraint.
```

This remains a hypothesis until each branch supplies its own admitted data and survives its own controls.
