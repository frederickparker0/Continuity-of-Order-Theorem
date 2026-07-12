# Continuity-of-Order Math Packet

Research originator and project steward: **Frederick M. Parker**.

## Purpose

This packet is the math-facing entry point for the public Continuity-of-Order (COT) repository.

It separates three things that should not be confused:

1. **formal objects** that define the COT candidate;
2. **proof chains** that are closed under stated assumptions;
3. **empirical or recovery chains** that are promising but not theorem proofs.

Current status:

```text
COT is a theorem-candidate program.
Only the minimal bounded-local-reach speed-bound theorem is presently written as a closed proof under its own assumptions.
No public branch has earned a general theorem-grade promotion.
```

## Core Object

COT studies an ordered path of observed or source-admitted states:

```text
P = (x_0, x_1, ..., x_n)
```

where each `x_i` belongs to a declared state space `X`, and the order is physically or empirically meaningful.

The general COT question is whether a frozen path-history functional:

```text
F_COT(P)
```

can recover, rank, detect, or constrain a boundary `B` better than a pointwise, static, or aggregate summary:

```text
S(P), A(P), or S(x_i)
```

under a declared metric `M`, tolerance `T`, baseline set `K`, and admissibility conditions `A`.

The formal claim grammar is:

```text
For paths P drawn from domain D, under admissibility conditions A,
the frozen functional F_COT(P) recovers, ranks, detects, or constrains
boundary B at least as well as comparator S(P), under metric M,
tolerance T, and baseline set K.
```

That grammar is not itself a proof. It is the minimum structure required before a branch can make a testable mathematical claim.

## Current Proof / Evidence Map

| Branch | Formal object | Current math state | Claim allowed |
| --- | --- | --- | --- |
| Core COT grammar | `P`, `X`, `F_COT`, `B`, `S(P)`, `M`, `T`, `K`, `A` | candidate formal language | theorem-shaped grammar only |
| Speed-bound / bounded reach | graph `G`, distance `d_G`, local update `U`, reach `r`, interval `Delta t` | closed minimal proof under branch assumptions | finite propagation bound `v_max = r / Delta t` for lawful local updates |
| Planck / action-phase | `S = kappa_A phi`, `E = kappa_A omega`, `p = kappa_A k` | structural recovery interface, partial source-locked evidence | recovery target `kappa_A = hbar`, no derivation |
| Turbulence path functional | `cot_energy_growth_contrast` on ordered PIV paths | local empirical candidate with failure boundaries | locally frozen ordinary-Re PIV prediction candidate |
| Planck / speed-bound bridge | compare `v_max = R / delta_tau` with `kappa_A = hbar` lanes | research bridge only | may compare transfer-order and action-phase-order gates; no import of proof between lanes |
| Ordered transition-front rule | detector `D_i`, signed change `T_i`, support map `H_i`, front object `Gamma_i` | formal rule candidate after detector-only failures | detector state plus ordered change plus support continuity plus controls |

## Closed Proof Chain: Minimal Speed-Bound

The speed-bound branch has one closed mathematical proof under stated discrete local-update assumptions.

Objects:

```text
G = (V, E)             substrate graph
d_G(a, b)             graph distance
S                     node-state set
x_t : V -> S          configuration at update step t
U                     local update rule
r >= 1                maximum one-step dependence radius
Delta t > 0           admissible update interval
I_n(a -> b)           perturbation-based influence after n updates
```

Theorem:

```text
If d_G(a, b) > n r, then I_n(a -> b) is false.
```

Corollaries:

```text
If I_n(a -> b) is true, then d_G(a, b) <= n r.
n >= ceil(d_G(a, b) / r).
v_max = r / Delta t.
```

Interpretation:

```text
Under bounded local update, lawful influence has a finite maximum transferable-influence rate.
```

This does **not** derive physical light speed `c`. It proves a bounded-reach theorem for a branch-owned discrete substrate object.

Detailed note: [Speed-Bound Minimal Proof](docs/formal/SPEED_BOUND_MINIMAL_PROOF.md).

## Planck / Action-Phase Chain

The Planck branch uses the action-phase interface:

```text
S = kappa_A phi
E = kappa_A omega
p = kappa_A k
```

with recovery target:

```text
kappa_A = hbar = h / (2 pi)
```

Current state:

- the action-phase form is coherent as a structural bridge;
- Millikan photoelectric data provide a source-locked calibration route for `h`;
- Davisson-Germer supplies diagnostic spatial/momentum support, but not promotion-grade proof;
- Compton strict row-level prediction remains an active failure/blocker;
- exact SI constants and standard quantum formulas cannot be used as COT proof premises.

Allowed claim:

```text
COT has a source-locked action-phase recovery interface.
```

Forbidden claim:

```text
COT derives h or hbar from first principles.
```

Detailed note: [Planck Action-Phase Spine](docs/formal/PLANCK_ACTION_PHASE_SPINE.md).

## Turbulence Path-Functional Chain

The turbulence branch states a narrow empirical proposition:

```text
Within clean ordinary-Re observed boundary-layer PIV cutouts,
for early observed flow paths satisfying the locked preprocessing
and holdout assumptions, the frozen cot_energy_growth_contrast
path functional predicts late-window downstream energy-growth
direction better than the locked baseline class, with NTR retained
as a failure boundary.
```

Current state:

- `D`: clean ordinary-Re Deep Blue PIV cutouts from selected Reynolds families;
- `P`: early observed ordered cutout path windows;
- `F_COT`: `cot_energy_growth_contrast`;
- `Y`: late-window `future_right_dominant`;
- local C12 ordinary holdout result: median AUC `0.6903`, minimum AUC `0.6083`, best baseline beaten in `3 / 3` holdouts;
- NTR and Airfoil remain failure boundaries.

Allowed claim:

```text
COT has a locally frozen ordinary-Re PIV late-window prediction candidate.
```

Forbidden claim:

```text
COT solves turbulence.
```

Detailed note: [Turbulence Path Functional Candidate](docs/formal/TURBULENCE_PATH_FUNCTIONAL_CANDIDATE.md).

## Ordered Transition-Front Rule

The transition-front branch now separates detector evidence from ordered-front evidence.

Detector state alone is only partial evidence:

```text
F_i = {q in Omega_i : D_i(q) = 1}
```

An admissible ordered transition-front object requires:

```text
detector state + ordered change + support continuity + control survival
```

The signed transition object is:

```text
T_i(q) = +1 if stable 0 -> 1 across a frozen hysteresis window
T_i(q) = -1 if stable 1 -> 0 across a frozen hysteresis window
T_i(q) = 0 otherwise
```

The ordered front object is:

```text
Gamma_i = {q in Omega_i : T_i(q) != 0 and support-continuity holds}
```

The support map must preserve the post-transition detector state. Mapping to an arbitrary next cell is not enough.

Allowed claim:

```text
COT has a formal ordered transition-front rule candidate with executable rejection tests.
```

Forbidden claim:

```text
COT proves transition-front prediction.
```

Detailed note: [Ordered Transition-Front Rule](docs/formal/ORDERED_TRANSITION_FRONT_RULE.md).

## What Would Make This More Mathematical

COT needs branch-level objects in this exact form:

```text
Definition 1. State space X.
Definition 2. Admissible ordered path P in domain D.
Definition 3. Comparator S(P) or A(P).
Definition 4. COT functional F_COT(P).
Definition 5. Boundary B and measurement rule.
Definition 6. Metric M, tolerance T, baseline set K.
Theorem/Claim. Under A, F_COT(P) achieves result R against S(P).
Kill condition. If controls C fail, or if heldout separation fails, the claim is rejected.
```

The strongest next move is not more broad explanation. It is to convert each branch into this grammar and preserve every blocker as a formal hypothesis, exception, or falsification condition.

## Public Criticism Targets

Readers can criticize or improve this work by attacking:

- whether `F_COT(P)` is well-defined;
- whether the order relation is meaningful;
- whether the comparator is strong enough;
- whether the proof assumptions smuggle in the conclusion;
- whether coefficients were frozen before target review;
- whether source data were admitted cleanly;
- whether failures are preserved instead of explained away;
- whether branch language overstates the math.

That criticism is the point of publishing the math packet.
