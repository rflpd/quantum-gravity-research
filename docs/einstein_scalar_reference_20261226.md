# One scalar constraint can hide the entire low band

26 December 2026 · E91 · [Project Einstein](project_einstein.md)

Any solution must attain one specific truncated scalar sum within
2.38 × 10⁻⁸. One scalar at the gap changes the sum by more than
0.00028. Yet even with every real thermal upper bound, this single
inequality admits any integer count from zero to 10²⁰ at the gap
with the rest of the first band empty. These examples pass only
the stated checks. Zero already contradicts [E53](einstein_common_20261226.md).
This identifies a loss of information when projecting onto one sum.

## What is bounded

Keep the assumptions and G, Wε, S of [E90](einstein_scalar_compare_20261226.md),
ε=1/25, p=2π, a=21/4, g=11/4, t=Δ−a. Use the bounded remainder
B=F_even−M−6Θ from [E75](einstein_window_20261226.md). The common
vacuum and the threshold masses cancel. E90 unfolding and three
derivatives still apply since bounded B times 1+√y is integrable
on the fundamental domain. Its angular identity holds before
splitting the scalar terms. Thus

    |Σ_{J=0,g≤t<15000} N(t) Wε(t) − I| < 2.38 × 10⁻⁸,
    I = ∫_ε^∞ G(y) [Σ_{n≥1} C_n y^(−n) + 24 Σ_{k≥1} exp(−πk²y)] dy/y^(3/2).

The cost below ε is S times wave_bound(0.01), since shifting to
the slightly smaller thermal argument bounds the absolute masses.
The only omitted high states are in F. They cost at most
200 U(ε/2) exp(−π ε 15000)/(p ε 15000), by E90 with one trace.
The [implementation](../scripts/einstein_scalar_reference.py) includes
both costs. I is about −1.6519624153 × 10³²⁷. Use the full precision
in the [isolated report](../scripts/review/e91/verdict.txt) for
comparison. The short mantissa cannot resolve a low state.

## Derivation and numerical control

Set A=p√21, B'=p√13, u=(A+B')/2, v=(A−B')/2. In the
[E69 convention](einstein_cusp_20261226.md) for
[Chang, Liu and Ma, equation 3.7](https://arxiv.org/pdf/2609.39930v2#page=16),
the two spin-zero inputs have sum φ(q) at modulus q and the
spin ±1 inputs have μ(q). Expanding the two squared hyperbolic
cosines and the mixed product cancels the constants. The tⁿ
density coefficient against dt/t is

    [(A^(2n)+B'^(2n)) ζ(2n) − 2(u^(2n)+v^(2n))] / [(2n)! ζ(2n+1)].

This uses the Dirichlet series of φ and μ at 2n+1. The slope is
68π²(ζ(2)−1)/ζ(3). Multiply by (n−1)!/pⁿ for C_n. Convexity
gives 2(u^(2n)+v^(2n)) ≤ 2(u²+v²)^n ≤ A^(2n)+B'^(2n)
since 2(u²+v²)=A²+B'².
The coefficients are positive. Bound C_n by
D_n=4 A^(2n)(n−1)!/[(2n)! pⁿ]. With |G|≤200√y the absolute
integral per order is at most 200 D_n ε^(−n)/n. This justifies
the interchanges and bounds the tail after n=2600 by a geometric
series with ratio at most 10.5π/(2601 ε).

For d=1,…,6 put s=n+1/2, X=πd²/ε. The moment multiplying C_n is

    (πd²)^(−s) [−24γ(s+1,X)+36γ(s+2,X)−8γ(s+3,X)].

A direct incomplete gamma evaluation lost precision for d=4,5.
Start at the largest order with the positive expansion
exp(−X) X^s/s times the series starting at one with successive
ratios X/(s+k), k≥1. Bound the remainder geometrically once
decreasing. Recur down using γ(s,X)=(γ(s+1,X)+X^s exp(−X))/s.

For d≥7 through order 60 the complete moments sum to

    −4n(2n−1) Γ(s+1) π^(−s) [ζ(2n+1)−Σ_{d=1}^6 d^(−2n−1)].

Bound absolute moments by 68[Γ(s+1)+Γ(s+3)](π 7²)^(−s)(1+7/(2n))
using 68(x+x³) and an integral comparison. For the excess beyond
X multiply by 2^(s+3) exp(−π 7²/(2ε)) by splitting the exponential.
Above order 60 use the full absolute bound times D_n with ratio
at most (10.5/49)(1+3.5/n). Finally use six times E90's lattice
at unit radius. Replacing its truncated integral by the full one
costs at most 12 S by summing the decreasing Gaussian against its
integral. The series, distant and lattice errors are below
1.5 × 10⁻¹⁷², 3.4 × 10⁻³⁶ and 2.1 × 10⁻²⁶ respectively.

## Explicit ambiguity

Choose any integer h in [0,10²⁰] at g and m copies at
T=a/ε²=3281.25. Choose m as the nearest integer to
(I−h Wε(g))/Wε(T). Write L(t,y)=200 exp(−pty)/(pty).
E90 gives negative responses bounded in magnitude by L(t,ε).
The numerator is negative, and rounding costs at most
L(T,ε)/2 < 10⁻³⁵⁰. For a lower bound on |Wε(T)| use d=1
over [ε,ε+w], w=0.00004. There 77<x<79, the polynomial is
at most −7x³ and y^(−3/2)>120. All terms through π/4 have
the same sign. Thus

    |Wε(T)| ≥ w·120·7·77³ exp(−79−pT(ε+w)) − L(T,π/4).

This proves m exp(−2pa/ε)<0.36, including rounding. For y≤0.9,
U(y)>0.9 exp(pa/y) by dropping the positive fixed term and
bounding V(y) by exp(pay). Divide the two populations by
exp(pa/y). The heavy one is below 0.36 by Ty+a/y≥2a/ε.
The other is at most 10²⁰ exp(−p(0.9g+a/0.9)) by monotonicity.
Their sum is below 0.9. For 0.9≤y<1 use U(y)≥U(1) exp(−pg(1/y−1))
since V is increasing. The ratio is largest against this lower
bound at 0.9 and is below 0.30. For y≥1 the envelope decreases
as exp(−pg(y−1)) and the ratio cannot grow. These are upper
bounds alone. No equality of traces or modular invariance follows.

## Challenge and replay

An [isolated reviewer](einstein_scalar_cutoff_referee_20261226.txt)
accepted E90's finite argument conditional on its angular identity.
A second isolated reviewer independently integrated I two ways.
Both agree with the lead. The shared inputs include the supplied
reference definition and Arb. The choice of reference, application
of E75 and ambiguity proof still need separate challenge. An
incorrect reciprocal polynomial in a preliminary review run is
preserved alongside the corrected derivation. Use the
[replay instructions](physics_vm.md#e91-clean-replay) under AGENTS.md.
