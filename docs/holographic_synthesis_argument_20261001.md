# Quantum entropy and geometry at matching order

October1,2026. This synthesis is conditional on the established
semiclassical holographic framework and on our working continuum proof.
It supplies an explicit statement of their combined scope, not a proof
of holography, a microscopic string completion or a full finite-G answer.

## Common model

Use Einstein gravity with AdS radius1 and a minimally coupled real scalar,
with action proportional to (R+2)/(16pi G) minus
[(partial phi)^2+m^2 phi^2]/2. The scalar has Delta=3/2, m^2=-3/4,
standard reflecting quantization. There is no changed boundary source or
nonminimal curvature coupling. The state is the normalized light primary
quench of the frozen quench protocol, with alpha=1, and its convex mixture
with the vacuum when epsilon<1. Epsilon1 recovers the original pure state.
The one-particle state is not Gaussian; only the reference vacuum is.

The bulk region is the vacuum semicircle's wedge for interval
[center-R,center+R] at fixed time. Its thermal mode algebra and reference
state are those explicitly constructed in the continuum-domain argument.
One-particle modes, phase rotations, normal ordering and vacuum subtraction
are unchanged across the area, modular-energy and entropy calculations.
The mode construction assumes the free-field wedge representation supplied
by the archived scalar modes; it is not a construction of an interacting
quantum-gravity local algebra.

## Keep the three expansions distinct

G controls the semiclassical expansion, epsilon the convex state mixture,
and R the interval size. They are not the same small parameter. At fixed
R, epsilon and preparation scale, the metric response is O(G epsilon).
Its area variation divided by4G is O(epsilon). The bulk matter entropy
change is also O(G^0). Boundary stress/modular energy has the same order.

To this order, the surface can remain the vacuum extremal surface. A
displacement O(G) changes a stationary background area only by O(G^2),
which becomes O(G) after division by G. Its effect on bulk entropy is
also O(G), assuming smooth shape response. Mixed metric/displacement terms
and second-order metric terms likewise enter beyond G^0. This is fixed-R
power counting; no uniform estimate as R->0 follows from it.

State-independent counterterms use the same vacuum and fixed couplings.
Their leading local contributions cancel in the subtraction. We use the
standard vacuum-subtracted FLM quantity, not separate finite entropies
assigned to typeIII algebras. Full gravitational loop renormalization and
all higher-G terms are outside this calculation.

## Combined constraint

Let A0=DeltaArea/(4G) at leading order, Kb and Km the corresponding
boundary and matter modular-energy changes for the pure excitation. The
old three independently implemented integrals verify Kb=A0+Km. All three
scale linearly with epsilon. Define the finite matter entropy difference
in the vacuum-subtracted framework by

```text
DeltaS_m(epsilon)=epsilon Km-D_m(epsilon),
D_m(epsilon)=D(phi+epsilon(psi-phi)||phi).
```

The leading generalized-entropy change therefore satisfies

```text
DeltaS_gen^(0)(epsilon)=epsilon A0+DeltaS_m(epsilon)
                         =epsilon Kb-D_m(epsilon).
```

Use the working continuum bound B(R)=K4(R)^(3/4)/2:

```text
|DeltaS_gen^(0)(epsilon)-[epsilon Kb-epsilon^2 D2(R)]|
 <= epsilon^3 B(R),                    0<=epsilon<=1.
```

This combines a genuinely nonlinear quantum entropy estimate with the
geometric response at G^0. Evaluating the two displayed forms numerically
does not independently calculate D_m: they share the same D2 and bound.
The earlier boundary replica and bulk spectral challenges remain the
distinct calculation routes for D2 itself.

With P_plus/minus=(center+/-time)^2+1, write

```text
L6=(16/35) [2R/sqrt(P_plus P_minus)]^6,
c2=3[1/P_plus+1/P_minus-(10/9)(1/P_plus^2+1/P_minus^2)].
```

Then the unfitted small-radius statement is

```text
DeltaS_gen^(0)=epsilon Kb-epsilon^2 L6(1+c2 R^2)
               +O(epsilon^3 R^9)+O(epsilon^2 R^10).
```

The R^9 part has the previous explicit uniform analytic envelope; the
displayed R^10 asymptotic remainder does not itself have a rigorous numeric
enclosure. Nor do old spectral quadrature decimals. The interval around
EXACT D2 must not be reported as a certified interval around its floating
evaluation or around the full finite-G entropy.

## Finite G changes the hierarchy

The [order addendum](holographic_synthesis_order_addendum_20261001.md)
derives a known stress-sector diagnostic and checks its normalization by
an independent thermal expansion. In this state it gives

```text
D_stress,lead=(16/5) epsilon^2 G R^4(P_plus^-4+P_minus^-4),
D_stress,lead/(epsilon^2 L6)
 =(7/64)(G/R^2)(P_minus^3/P_plus+P_plus^3/P_minus).
```

This is not a new gravity correction discovered here. It shows why our
fixed-G^0 statement cannot imply an arbitrarily accurate finite-G answer
as R shrinks. For the leading scalar term to dominate, G must be small
relative to R^2 times the stated geometry factor. To put this known
omitted term below an R^9 scalar error target, a stronger R^5 hierarchy
is required at epsilon1. At general epsilon the scalar envelope shrinks
as epsilon^3, while this omitted term scales as epsilon^2.

These are necessary comparisons with one known leading contribution, not
sufficient upper bounds on every omitted effect. No value of G or central
charge has been measured or selected for our unspecified microscopic CFT.
At fixed finite G the stress term ultimately dominates the scalar R^6
term as R->0. Claims about full physical entropy must keep this limit order.

## Adversarial audit

| Contract | Evidence examined | Scope or residual risk |
| --- | --- | --- |
|Field and state|Quench protocol; exact scalar modes; normalized vector|Free matter and prescribed light state only|
|Same wedge and subtraction|Quench geometry; moving-mode transform; continuum algebra|FLM framework assumed, not experimentally verified|
|Faithful common reference and compatible restrictions|Explicit bosonic AW construction and increasing unital subalgebras|No reset thermal states, no independent corner truncations|
|Finite cubic estimate|Resolvent Taylor proof; ALT and Holder chain|Endpoint positivity used; no upper relative-operator smallness|
|Unbounded domains|Fixed-frequency moments, spectral clips, closed modular graphs|Sixth moment only needed at fixed cutoff, not uniformly|
|Physical L4 limit|Mixed444-term bound, common L1 limit, closed-product proof|Working analytic argument, not machine-checked proof|
|Hessian identification|Tomita core, positive Galerkin forms, bounded kernel and pair vector|No modular invariance assumption or uncut ordinary Riesz vector|
|Physical order|Linear metric and stress, nonlinear matter entropy, stationary surface|All claims restricted to G^0; finite-G hierarchy now explicit|
|Numerical reliability|Frozen replays and focused controls|No rigorous floating quadrature enclosure|
|Independence|Different mathematical routes implemented by this agent|No external replication or review|

No new contradiction was found in the stated G^0 proof chain in this audit.
That is not a proof of absence of mistakes. The finite-G hierarchy is a
newly explicit limit on how the local result may be used. It must accompany
future summaries of the remainder bound and any proposed physics claim.
