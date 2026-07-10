# Speed-Bound Minimal Proof

Research originator and project steward: **Frederick M. Parker**.

## Status

```text
MINIMAL_THEOREM_PROOF_EXPLICIT_NO_PHYSICAL_C_CLAIM
```

This is the currently closed proof chain in the public COT packet.

It proves a finite propagation bound for a discrete bounded-local-update system. It does not derive physical light speed `c`.

## Objects

Let:

```text
G = (V, E)
```

be a substrate graph, with graph distance:

```text
d_G(a, b)
```

Let `S` be a node-state set. At update step `t`, the full configuration is:

```text
x_t : V -> S
```

Let `U` be a local update law. For each node `v`, define the radius-`r` neighborhood:

```text
N_r(v) = {u in V : d_G(u, v) <= r}
```

The update rule is:

```text
x_(t+1)(v) = U_v(x_t restricted to N_r(v))
```

where `r >= 1` is finite.

## Influence Relation

For source node `a`, define a perturbation pair as two initial configurations `x_0` and `x'_0` such that:

```text
x_0(u) = x'_0(u) for every u != a
x_0(a) != x'_0(a)
```

Let:

```text
x_n  = U^n(x_0)
x'_n = U^n(x'_0)
```

Define `I_n(a -> b)` to be true if there exists at least one perturbation pair at `a` such that:

```text
x_n(b) != x'_n(b)
```

## Theorem: n-Step Bounded-Reach Influence

For any nodes `a, b in V` and any integer `n >= 1`:

```text
if d_G(a, b) > n r, then I_n(a -> b) is false.
```

## Proof

The proof is by induction on `n`.

### Base Case

Let `n = 1`.

Assume:

```text
d_G(a, b) > r
```

Then `a` is not in `N_r(b)`.

The perturbation pair differs only at `a`, so the two configurations agree on the entire neighborhood `N_r(b)`.

Because the update at `b` depends only on `N_r(b)`, the next state at `b` must agree:

```text
x_1(b) = x'_1(b)
```

Therefore `I_1(a -> b)` is false.

### Inductive Step

Assume the theorem holds for some `n >= 1`.

Now take a node `b` such that:

```text
d_G(a, b) > (n + 1) r
```

For any `u in N_r(b)`, graph distance gives:

```text
d_G(a, u) >= d_G(a, b) - d_G(u, b)
```

Since `d_G(u, b) <= r`:

```text
d_G(a, u) > (n + 1) r - r = n r
```

By the inductive hypothesis, `I_n(a -> u)` is false for every `u in N_r(b)`.

So after `n` updates, the two configurations still agree on the entire neighborhood `N_r(b)`:

```text
x_n restricted to N_r(b) = x'_n restricted to N_r(b)
```

The local update rule then forces agreement at `b` after one more step:

```text
x_(n+1)(b) = x'_(n+1)(b)
```

Therefore `I_(n+1)(a -> b)` is false.

The theorem follows by induction.

## Corollary 1: Minimum Update Count

If `I_n(a -> b)` is true, then:

```text
d_G(a, b) <= n r
```

Equivalently:

```text
n >= ceil(d_G(a, b) / r)
```

## Corollary 2: Finite Transferable-Influence Rate

If one admissible update step has duration `Delta t > 0`, then the maximum transferable-influence rate is:

```text
v_max = r / Delta t
```

This bound is finite whenever `r` and `Delta t` are finite and positive.

## Allowed Claim

```text
Under bounded local-update assumptions, perturbation influence has a finite maximum transferable-influence rate v_max = r / Delta t.
```

## Forbidden Claim

```text
COT derives the physical speed of light.
```

## Open Mathematical Gaps

This proof does not yet supply:

- physical interpretation of `G`;
- equivalence to external observer geometry;
- Maxwell compatibility;
- photon identity;
- physical `c`;
- Lorentz invariance.

Those are separate proof or comparison tasks.
