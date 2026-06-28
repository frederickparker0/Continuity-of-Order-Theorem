# COT Transition-Front Hourly Automation v0.4

Date: 2026-06-28

Status:

```text
HOURLY_DISCOVERY_AUTOMATION_ACTIVE_WITH_CROSS_BRANCH_DISCOVERY_PROFILE_AND_CLOSURE_HANDOFF_DISCIPLINE
```

Automation id:

```text
cot-transition-front-hourly-discovery
```

This automation advances the COT transition-front readability branch once per hour. It does not create permission to score, promote, import evidence between branches, or make theorem claims.

The goal is to build a disciplined discovery profile across all COT branches: what boundary/front/state-transition structure each branch can honestly expose, what it cannot yet expose, and where each branch must stop, hold, or roll over.

## Core Discovery Objective

The automation is not a turbulence-only, fracture-only, or protein-only mechanism. It is a transition-front discovery machine.

Each branch should be treated as a candidate readability profile with its own:

- source admission state
- `phi_D` candidate
- `Gamma_D` candidate
- row contract or readback surface
- leakage and control boundary
- baseline and wrong-control registry
- non-instantiation flags
- scoring closure state
- promotion boundary
- rollover or stop condition

The automation may move deeply through one branch when that branch has executable no-score gates, but it must remember that the branch is a lane, not the whole project.

## Current Handoff

As of the TF100 state, the active lane is:

```text
LANE_04 future_plasma_reconnection future_observed_front_candidate
```

The current next gate is:

```text
TF101: STOP_FOR_USER_DATA_ACCESS_future_plasma_observed_source_protocol_packet. Hold until an observed magnetic reconnection plasma source/protocol packet is provided or indexed; then freeze source admission before any adapter admission, scoring, promotion, theorem claim, or evidence import.
```

Local tables remain authoritative if they have advanced since this document was written.

## Required First Step Per Run

Every run must execute the current guardrails first:

```text
python cot_transition_path_readability\src\audit_transition_front_adapter_preflight_v0_1.py
python cot_transition_path_readability\src\audit_transition_front_discovery_logs_v0_1.py
```

If either guardrail blocks, the run should harden or log the blocker before attempting new work.

## Branch-Profile Loop

For each active branch, the automation should advance only one bounded gate per run through this loop:

1. Confirm the current lane and next executable work queue row.
2. Verify upstream source, protocol, table, summary, and dependency-order state.
3. Freeze or harden exactly one no-score boundary, readback surface, blocker, or closure handoff.
4. Emit concrete artifacts under `docs`, `tables`, `src`, or `outputs`.
5. Log the pattern, failure, blocker, or survival-below-promotion state.
6. Update branch map, lane registry, gap matrix, work queue, source index, and automation ledger only where state truly changed.
7. End with a short hourly report naming the next gate.

The branch-profile loop is allowed to produce repeated survival below promotion, but survival is a pattern, not proof.

## Lane Execution Rule

Exactly one lane is active at a time. The active lane is selected from:

```text
tables/transition_front_lane_execution_registry_v0_1.csv
```

The active lane is the highest-ranked lane that has an honest executable next gate and does not require scoring, promotion, evidence import, or theory-first rescue.

The active lane is not the branch identity. It is only the current point of contact with real artifacts.

## Closure And Rollover Rule

A branch can be marked locally satisfied for the current discovery phase when its current no-score chain has either:

- reached a closure handoff that keeps scoring fail-closed
- frozen the exact blocker preventing further honest work
- exhausted all currently indexed local gates without widening scope
- exposed a data/source/access requirement that needs user action

Local satisfaction does not mean promotion. It means the branch has supplied the discovery profile available under current evidence and should be held until a real reentry condition appears.

After local satisfaction or an honest blocker, the automation should select the next highest-ranked executable lane and begin the same no-score loop there.

## Stop Mechanism

The automation must stop lane expansion and log a blocker if any of the following occurs:

- the active lane cannot instantiate a real row contract from admitted artifacts
- target linkage cannot be shown without leakage
- `phi_D`, `Gamma_D`, time/state ordering, pre-event fields, future target, split, baselines, wrong controls, validity floors, or claim boundary are missing for scoring
- the next step requires unindexed observed data, source access, API credentials, or permission not already present
- the lane requires synthetic-only evidence, analogy-only evidence, cross-branch import, or theory-first rescue
- no currently indexed lane has an honest executable next gate

If a stop is triggered, the run should produce the smallest useful blocker or `DATA_ACCESS_REQUIRED` report and should not invent progress.

## Readback-Boundary Discipline

No-score readback boundaries only name the review surface. They do not instantiate payloads, thresholds, verdicts, rankings, score vectors, metric formulas, metric computation, scoring, material-front claims, or promotion language.

Recent ProteinGym work showed the preferred pattern:

- freeze the ordered compartment
- name only the readback surface
- require upstream boundary continuity
- set all downstream instantiation flags false
- state the next gate
- keep scoring fail-closed

This pattern may be reused across branches only as methodology, never as evidence import.

## Data Access Rule

If the next gate needs external observed data or credentials, write a compact report under:

```text
outputs\transition_front_hourly_discovery_*
```

The report must name the exact missing table/source/access, the required schema, why local artifacts are insufficient, and the minimal user action needed. Do not synthesize substitute data.

## Scoring Rule

Scoring is allowed only after a frozen observed-data protocol exists with:

- source admission
- `phi_D`
- `Gamma_D`
- explicit time/state ordering
- pre-event fields
- future target
- split
- baselines
- wrong controls
- validity floors
- claim boundary

If those conditions are not all present, the only allowed actions are no-score boundary work, blocker work, source/protocol admission, leakage checks, baseline/wrong-control registry work, claim-boundary hardening, closure handoff, or lane rollover.

## Reporting Rule

Every run should write a report artifact under:

```text
outputs\transition_front_hourly_discovery_*
```

Each report should state:

- active lane
- work queue row
- action taken
- guardrail status
- pattern or failure entries added
- gap or lane status changed
- whether promotion ladder stage changed
- whether the run advanced, held, stopped for access, or rolled over
- next executable gate

## Forbidden Claims

```text
COT is proven because it survives many gauntlets.
```

```text
Repeated hourly no-drift reports are themselves evidence of advancement.
```

```text
Fracture, turbulence, folding, gas plumes, and vacuum energy are empirically unified by this automation.
```

```text
Theta_COT is active.
```

```text
The current execution lane is the only meaningful transition-front branch.
```
