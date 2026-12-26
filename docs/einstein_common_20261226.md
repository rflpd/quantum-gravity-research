# Zero spin is compulsory in the first band

26 December 2026 · [Project Einstein](project_einstein.md) · E53

**Conditional result.** Every full solution of milestone 1 contains
at least **9,523,823,278,105,263,880 scalar primary copies** in
8≤Δ<8.25. Already in 8≤Δ<8.23 there are more than 2.133 × 10¹⁸.
The intervals are nested. Count multiplicities, allowing many copies at
one dimension. A spectrum with exclusively nonzero spin throughout the
band fails regardless of its higher levels. A spin-one state could still
come first. This leaves both mixed and purely scalar first bands open.

Let N₀ count the wider scalar window above and N₁ count both signs of
spin one in 8≤Δ<8.1875. Then

    N₀/(1.20 × 10²⁰) + N₁/(1.60 × 10²⁰) > 1.

Thus N₀+N₁>1.20 × 10²⁰. This strengthens the restricted
[E52](einstein_population_20261226.md) sum by a factor above nine.
[E15](einstein_clear_20261223.md) still gives a larger lower bound
for the wider population including all spins. The scalar constraint
does not tighten the [any-spin gap ceiling](modular_bootstrap_replication_20261223.md)
8.0877188851640 or decide whether spectra can approach that ceiling.

## Scope and crossing equations

Assume cL=cR=64, one Virasoro vacuum, no other currents, local finiteness,
convergence at every positive temperature and exact modular invariance.
For every nonvacuum primary set

    p=2π, q=exp(−p), a=21/4, g=11/4, t=Δ−a≥max(g,|J|), J integer.

The Δ≥8 assumption is additional to the twist bound. Positive real
weights suffice until the final integer rounding. No pairing of opposite
spins is needed. For a crossing-odd polynomial P write

    V(P) = Σ_{l,r=0,1} (−q)^(l+r) P(l+r−a,l−r),
    V(P) + Σ N q^Δ P(t,J) = 0.

Use the [E52 derivation](einstein_population_20261226.md#how-to-check-all-spins-and-energies)
for tᵐ Tₘ(J/t) Lₙ^(2m)(4πt) with m+n odd. The argument works at every
finite degree. Tₘ is the Chebyshev polynomial of the first kind. For
m=2 we reverse the sign of the entire row. A separate check uses the
chiral disk generating function from [E51](einstein_jet_20261226.md).
Set u=p(t+J), v=p(t−J) and

    K(z,w) = exp(−uz/(1−z)−vw/(1−w))/sqrt((1−z)(1−w)).
    K(s,s) = exp(−4πts/(1−s))/(1−s).
    (∂s²−2∂d²) K(s+d,s−d) at d=0
        = (4π)²(t²−2J²) exp(−4πts/(1−s))/(1−s)⁵.

The last line selects total degree n+2 at coefficient sⁿ, giving the
same odd sector, angular sign and generalized Laguerre index four.

## A shared set of double zeros

For order P=100 take the exact decimal values levels_t[1:] of the
selected high P=100 entry in [high-p100.json](../data/derived/modular-bootstrap/high-p100.json).
For P=200 use levels_t[1:] of adjacent[-1] in
[tail-320.json](../data/derived/modular-bootstrap/tail-320.json).
Call the 49 or 99 values zᵢ. They are interpolation points above 3.
No actual level is assumed to occur there.

Construct ordinary odd Laguerre combinations G and F through indices
2P−3 and 2P−1 with G(g)=F(g)=1 and F(3)=0. Construct H using index
parameter four through odd degree 2P−3 with g²H(g)=1. All arguments
are 4πt. Impose value and slope zero at every zᵢ on all three
polynomials. The [checker](../scripts/einstein_common.py) solves
the resulting linear systems by Arb interval arithmetic with leading
modes fixed, then normalizes. The validated solves and nonzero
normalizations establish exact divisibility by B=∏(t−zᵢ)². Checking
that remainders enclose zero only tests consistency. Hats denote
polynomial quotients by B. Never divide a spectral weight at a node.

Verify Ĝ, Ĥ>0 on t≥g and pG−G′>0 on [g,3], using the original G for
the derivative. Thus 0≤exp(−p(t−g))G≤1 on this band. For an interval
[l,r] the sign test requires positive coefficients in
(1+x)^d f(l+(r−l)/(1+x)), subdividing when needed. On a final
half-line [l,∞) use positive coefficients of f(l+x).

    Y=(t²−2J²)H,  C=−q^(−8)V(G)>0,  A=V(F)/V(G),  U=V(Y)/V(G),
    ⟨f⟩=Σ N exp(−p(t−g)) f/C,  ⟨G⟩=1,  ⟨F⟩=A,  ⟨Y⟩=U.

| P | A | U | C |
|---|---:|---:|---:|
|100|0.60277147749|0.93894166074|2.380921184 × 10²⁰|
|200|0.66876784491|0.92387995257|2.365169518 × 10²⁰|

These are rounded summaries. The sign decisions use full enclosures.
For exact decimal b,c define

    L=bG+c(G−F)−Y=B(L₀+2J²Ĥ),   L₀=bĜ+c(Ĝ−F̂)−t²Ĥ,
    ⟨L⟩=−δ,   δ=U−b−c(1−A).

For b=0.736 verify L₀≥0 from the cutoff onward, and both L₀+2Ĥ≥0
and L₀+0.265Ĝ≥0 from g onward. The first possible nonzero spin has
J²=1. Every negative contribution must therefore come from scalars
below the cutoff, each costing at most 0.265 per copy before division
by C. Their count is at least Cδ/0.265.

| P | c | t cutoff | Δ cutoff | Cδ/0.265, approximately |
|---|---:|---:|---:|---:|
|100|0.50|3.05|8.30|3.887999 × 10¹⁸|
|200|0.535|3|8.25|9.523823 × 10¹⁸|
|200|0.56|2.98|8.23|2.133067 × 10¹⁸|

For the mixed inequality take b=−0.057 and c=1.34. Verify L₀≥0
from 3, L₀+2Ĥ≥0 from 47/16 and L₀+8Ĥ≥0 from g. Also verify
L₀+1.058Ĝ≥0 and L₀+2Ĥ+0.793Ĝ≥0 from g. Hence
1.058 N₀+0.793 N₁≥Cδ. At P=200 the two denominators Cδ/1.058 and
Cδ/0.793 exceed 1.20053 × 10²⁰ and 1.60172 × 10²⁰ respectively.
Rounding both down gives the strict displayed result.

## How much of the original thermal budget must be outside?

For P=100 define e=⟨1_{t≥3}G⟩ with the E15 budget. Construct W as
for H with Laguerre parameter eight and g⁴W(g)=1. Set
Z=(t⁴−8J²t²+8J⁴)W. Crossing gives ⟨Z⟩≈97.7814484103. After removing
the common square the checks give |t⁴W|≤2G on [g,3] and ≤10¹²G
on [3,100]. The angular Chebyshev factor has magnitude at most one.

For the rest use β=1/5, λ=p(1−β) and the
[thermal mass bound](../scripts/einstein_tail.py) M(β) on
Σ N exp(−pβt). For R=t⁴W or t²H expand R(100+x)=Σ dₖ xᵏ. Since
xᵏ exp(−λx)≤k!/λᵏ for x≥0, the absolute contribution above 100
is bounded by

    M(β) exp(pg−100λ) Σ |dₖ| k!/λᵏ / C.

For Z this is below 2.28 × 10⁻⁹. Hence ⟨Z⟩≤2+10¹²e+2.28 × 10⁻⁹
forces e>9.5 × 10⁻¹¹. In a scalar-only first band Y≥0.999G there.
On [3,100] we verify |Y|≤500000G and the final tail costs below
3.25 × 10⁻¹⁵. Thus U≥0.999(1−e)−500000e−3.25 × 10⁻¹⁵ forces
e>1.2 × 10⁻⁷ in that case. The exterior cannot lie entirely at the
chosen double zeros. These small lower bounds leave room for a
completion. We have no matching positive construction or optimum.

## Failures, scope of challenge and replay

A finite sampled search cannot control the exact zeros. We replaced
the proposed combination with the E45 numerical row by higher
angular and thermal derivatives sharing the same zeros. At P=100
the 8.25 scalar test gave δ≈−0.00958. Moving the lowest prescribed
double zero by ±0.02, ±0.04 or ±0.08 failed to repair it. Raising
the order to 200 changed the sign. At P=200 the 0.56 row failed
the check starting at t=2.975, and the mixed c=1.332 row failed
the spin-one test. Failures concern individual certificates only.

The isolated internal referee's first verdict was PASS for the 8.25
scalar result. The [separate checker](../scripts/einstein_common_referee.py)
reconstructed rows by recurrence, used both validated LU and
preconditioned solves at 2100 digits and checked the endpoints J²=1
and J²=t² independently. It found V(L)≈0.000373280704072439 and
Cδ/0.265 between 9523823278105263879.8796 and
9523823278105263879.8797. It checked the disk derivation above.
Both implementations use Arb. The 8.23, mixed and exterior bounds
were checked by the lead only. This is internal reproduction.

From the repository root with requirements-bootstrap.txt installed run

```sh
python -m unittest tests/test_einstein_{common,population,jet}.py
python scripts/einstein_common.py 200
python scripts/einstein_common_referee.py lu
```

Use Bash for brace expansion. The tests include the P=100 replay,
a simple root in place of a double root, a narrow negative interval
and a check on the vacuum spin sign. Use the project guard before
running research. See the [VM note](physics_vm.md) for portability.

For context compare [Collier, Lin and Yin](https://arxiv.org/abs/1608.06241)
on gap bounds and [Ferragatta, Russo and van Rees](https://arxiv.org/abs/2612.22731)
on the scalar and spinning sectors. This calculation uses both
specific support restrictions and the unit vacuum. We make no
priority claim. Under the [conditional gravity map](einstein_threshold_20261223.md)
the forced scalars would be nonrotating boundary states above the
classical threshold. Their degeneracy alone does not establish a
CFT, a bulk black hole, an entropy law or a result about nature.
