# COT Transition-Front Readability Protocol Lock v0.1

Date: 2026-06-06

Status:

```text
FRONT_READABILITY_PROTOCOL_LOCKED_FOR_SCHEMA_PREFLIGHT_ONLY
```

This lock defines the minimum pre-score protocol for any transition-front adapter. It is not a scoring protocol.

## Admission Conditions

A domain adapter is admitted to schema preflight only if it declares:

| item | required declaration |
|---|---|
| domain | physical or state-transition domain being tested |
| `phi_D` | order/state parameter and whether it is observed, derived, or labeled |
| `Gamma_D` | front extraction rule from `phi_D` |
| time/state order | current and future index relation |
| pre-event fields | fields available before future boundary motion |
| future boundary target | measurable displacement, classification, or residual target for `Gamma_D(t + dt)` |
| persistence baseline | ordinary continuation or identity baseline |
| physics baseline | domain-specific conventional model or proxy |
| wrong controls | wrong front, wrong time, wrong orientation, shuffled labels, and domain-specific nulls |
| validity floor | minimum rows/classes/front points for a meaningful test |
| claim boundary | exact allowed and forbidden claims |

## Canonical Residual Target

The preferred target is residual normal motion:

```text
R_n = V_n_observed - V_n_persistence
```

If normal motion is not well-defined, the adapter must declare why and use a weaker target category:

| target type | allowed use |
|---|---|
| normal residual motion | strongest front-readability target |
| residual side/sector advance | acceptable for sparse or labeled fronts |
| residual class transition | adapter-only target; requires stronger null controls |
| scalar outcome residual | not a front score unless `Gamma` is separately defined |

## Required Controls

Every scored adapter must include:

- persistence/history or identity baseline
- domain-physics baseline
- geometry/source-position baseline
- random/null baseline
- shuffled-label control
- time-shifted or wrong-time control
- orientation/rotation/wrong-front control where geometry exists
- leakage audit

## Claim Ladder Before Scoring

No adapter may use promotion language until it has:

1. passed schema preflight
2. frozen target, features, splits, controls, validity floors, and pass/fail rules
3. written a no-score protocol packet
4. run exactly the frozen scorer
5. written weak-spot and forbidden-claim reports

## Kill Rules

Kill or demote the adapter if:

- `phi_D` is undefined or changed after outcomes are inspected
- `Gamma_D` is not extractable from predeclared data
- future boundary geometry leaks into pre-event features
- persistence or identity baseline explains the result
- domain-physics baseline beats or ties the front reader under the pass rule
- wrong controls pass
- source independence is claimed without source-admission receipts
- another branch's evidence is used as proof

## Allowed Claim

```text
The adapter is ready for schema preflight under the transition-front readability grammar.
```

## Forbidden Claim

```text
The adapter supports a cross-domain COT theorem before observed scoring and replication.
```

