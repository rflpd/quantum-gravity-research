# Both zero and nonzero spin must occur in the first band

26 December 2026 · [Project Einstein](project_einstein.md) · E54

**Conditional result.** In any full solution, count primary copies
with 8≤Δ<8.25. Write Nⱼ for the count with absolute spin j, summing
both signs for j>0. The only possible values of j here are 0,1,2.

| Population | Required copies | Fraction of the band |
|---|---:|---:|
| N₀, [E53](einstein_common_20261226.md) | ≥9,523,823,278,105,263,880 | >0.92% |
| N₁+N₂, this calculation | ≥1,263,063,020,364,338,624 | >0.12% |

The fractions use the [E15 upper bound](einstein_clear_20261223.md)
1,027,686,414,889,880,877,018. A stronger constraint on the mix is

    N₁/(1.98 × 10¹⁸) + N₂/(1.26 × 10¹⁸) > 1.

This rules out a wholly scalar first band for arbitrary spectra
above it. [E49](einstein_orbit_20261226.md) allowed that possibility
in 228 different finite tests. Together E53 and E54 exclude both pure
classes, including changes to every dimension and multiplicity that
preserve the class. Two spin sectors can share one dimension. The
results do not determine the spin of the lowest level, require both
signs in this band or decide existence.

With the [classical AdS₃ dictionary](einstein_threshold_20261223.md)
Mℓ=Δ−16/3, the two mandatory populations have zero and nonzero angular
momentum respectively. Both are above the classical horizon threshold
since Δ−|J|≥6 here. This constrains quantum numbers in a hypothetical
boundary spectrum. Identifying individual states as black holes,
deriving dynamics, or inferring a result for nature would take further
evidence.

## Assumptions and certificate

Use cL=cR=64, ordinary Virasoro characters with a unit vacuum and no
additional currents, full modular invariance, local finiteness and
thermal convergence at every positive temperature. For nonvacuum
primaries require positive integer multiplicities N and integer spin
of either sign. Define

    p=2π, q=exp(−p), a=21/4, g=11/4, t=Δ−a≥max(g,|J|).

The exclusion works with positive real weights until integer rounding.
For the crossing-odd combinations below the exact condition is

    V = Σ_{l,r=0,1} (−q)^(l+r) P(l+r−a,l−r),
    V + Σ_primary N q^Δ P(t,J) = 0.

Use the [E52 Laguerre derivation](einstein_population_20261226.md#how-to-check-all-spins-and-energies).
All radial indices n are odd and the angular labels m are even. The
angular polynomials for m=0,2,4 are respectively

    1,   t²−2J²,   t⁴−8J²t²+8J⁴.

These give the constant, negative second and positive fourth Chebyshev
harmonics times tᵐ. No averaging over the spin signs is assumed.

**Reconstruct P.** In the selected high.P=100 row of
[high-p100.json](../data/derived/modular-bootstrap/high-p100.json)
take levels_t[4:] in zero-based indexing as 46 exact decimal nodes zᵢ.
Let D=∏(t−zᵢ)². For m=0,2,4 in order and k=0,…,8−m/2 in order,
use an odd Laguerre combination of Lₙ^(2m)(4πt) up to n=185+2k.
Impose value and derivative zero at each zᵢ. Set x₀=g, xᵢ=2+i for
i≥1. Also impose value zero at xᵢ for i<k and value 1/xₖᵐ at xₖ.
This specifies 9+8+7=24 radial polynomials. Multiply by the respective
angular polynomials and sum with these [24 exact decimals](../data/derived/einstein/spinning.json).
Maximum total degree is 201.

The [checker](../scripts/einstein_spinning.py) uses validated Arb
solves on the first 92 radial modes and nonzero triangular pivots.
This establishes divisibility by D exactly. Enclosed remainders are
only consistency tests. Remove D algebraically, obtaining

    P = D [A + (t²−2J²) B + (t⁴−8J²t²+8J⁴) C].

The degrees of A,B,C are 109,107,105. A common zero of the original
rows is allowed anywhere in the spectrum.

**All-support sign.** For j=0 check the bracket on [g,∞). For
j=1,…,11 check [max(3,j),∞). The method certifies coefficients
after translation on the final half-line and recursively on bounded
intervals via the transformation in [E53](einstein_common_20261226.md).
For t≥12 put z=1−2(J/t)², b=t²B, c=t⁴C. The bracket is

    (A−c)+bz+2cz².

The checks c>0 and 8c(A−c)−b²>0 hold on the entire half-line.
This covers all real z, including the interior minimum that two
spin endpoints alone would miss. The only possible negative terms
are j=1 or 2 with g≤t<3. The upper endpoint is explicitly covered.

**Count.** V≈0.000086413145093932536 is strictly positive. For
j=1,2 the original polynomial satisfies ∂ₜP−pP>0 on [g,3],
certified by positive transformed coefficients. Each weighted
contribution exp(−p(t−g))P has its minimum at g. Hence

    −P(g,1) N₁ − P(g,2) N₂ ≥ exp(8p) V,
    −P(g,1) ≈ 0.29463396401471054,
    −P(g,2) ≈ 0.46256892441328720,
    exp(8p) V ≈ 584253702796129981.46.

Dividing by the larger loss gives a value strictly between
1263063020364338623.64 and 1263063020364338623.65. Take the ceiling
for the total integer count. The displayed mixed inequality rounds
each denominator down. Machine checks use full enclosures.

## What failed, and what changed the answer?

**Six equations.** We started with all 49 double zeros of E53,
the same angular labels and the same maximum total degree 201.
This leaves 3+2+1 radial modes after imposing the zeros. A grid
sampling only a few spins appeared to give an exclusion even with
no restriction on the first band. Filling in the omitted integer
spins overturned it. The checker solves the six equations with
strictly positive real weights N exp(−pΔ) at precisely

    (t,j) = (11/4,0), (65/16,3), (65/16,4), (27,4), (28,4), (35,5).

Thus these equations alone allow the first nonzero spin to wait
until Δ=9.3125. The independent thermal L₁(4πt) crossing residual
including the vacuum is about −752.725. Adding this equation and
solving again gives another scalar-only control at

    (11/4,0), (499/128,2), (499/128,3), (19,3), (52.5,7), (54,7), (70,9).

It misses the L₃ equation by about +32217.908. These two examples
use positive real weights. Every nonzero spin can be split equally
across the two signs.

**Twenty-four equations.** We removed the first three prescribed
double zeros, leaving 46. Each removal frees two modes per harmonic.
The resulting space contains the six original rows. It does not
contain the added L₁ row. The contraction of the scalar-only options
comes from changes in the test functions at fixed degree.

For discovery we solved sampled linear programs on both sides. Use
the above triangular basis. Divide its evaluated rows by the first
radial quotient after removing D, and the signed vacuum target by
the first vacuum term. Scale rows and columns for conditioning.
For the dual maximize a common margin on the scaled state rows
and against the target with scaled coefficients between −1 and 1.
The first 24-row attempt on a 1/32 grid failed at t=4.015625 for
j=0 and j=1. Refinement used a 1/512 grid near the band and 1/128
further out with numerical interpolation of normalized values.
Trials releasing four or five nodes had unresolved or negative
intervals including at higher spins. Only the enclosed polynomial
checks above authorize the final candidate. The grids and rounded
linear program outputs are unnecessary for verification.

## What the 24 equations alone still permit

[Two integer controls](../scripts/einstein_spinning_integer.py)
satisfy **all 24 equations** underlying the exclusion. Each puts
the entire band at Δ=8, with equal counts at opposite signs.
The last column gives the residual of L₁(4πt), including the vacuum.

| Nonzero spins | N₀ | Total spinning copies | L₁ residual |
|---|---:|---:|---:|
| ±1 | 98,205,523,168,501,648,167 | 123,100,925,274,645,277,108 | −39.310 |
| ±2 | 148,467,234,454,981,075,551 | 17,224,030,051,632,504,050 | −143.274 |

The equations force a mix but cannot individually require either
absolute spin or a dimension split. The negative residuals exclude
these particular spectra even if more primaries are appended, since
L₁ is negative everywhere on the allowed primary support. Replacing
existing levels remains possible.

Start with the [two support lists](../data/derived/einstein/spinning_controls.json)
selected by a positive linear solve. Move the 22 exterior entries
up by 10⁻⁸. Solve for Boltzmann weights. Add (t,j)=(3.5,1),(4.5,2)
with a small common positive weight, subtracting the corresponding
linear response in the original weights. Round to integer counts
(even for nonzero spin) and hold both first entries fixed.

For the remaining 24 dimensions use the Jacobian columns
N exp(−pΔ)(∂ₜP−pP), evaluated separately for each row. Numerical
Newton steps select a center. Over the box of radius 10⁻¹⁵⁰
about it, the validated linear solve with the interval Jacobian
encloses every correction for the center residual. The maximum
absolute correction is below 10⁻²⁰⁰ in both cases. Strict interval
Newton inclusion gives an exact root inside. The whole box stays
above t=3 and |J| for each moving entry. Held-out tests enclose
the entire box. The earlier weight rounding has no independent
evidentiary role.

## Internal challenge and replay

The isolated referee's first verdict was CERTIFIED for the exclusion.
The [standalone script](../scripts/einstein_spinning_referee.py)
reconstructs the radial polynomials by recurrence, checks the
Gaussian Fourier eigenvalue by exact integer identities on all
300 constituent modes and evaluates the four vacuum terms. It
bounds the finite part by interval Horner estimates on 112 pieces
through t=10. For the entire tail it tests all 110 coefficients
in powers of t−10 as quadratics in J²/t² on [0,1]. The lead
replayed the saved checker. Both use Arb. The multiplicity estimate
and finite controls were checked by the lead only. No external
review has taken place.

Use the guard and watcher in AGENTS.md. From the repository root with
requirements-bootstrap.txt installed, run in Bash

```sh
python scripts/einstein_spinning.py
python scripts/einstein_spinning_referee.py
python scripts/einstein_spinning_integer.py
python -m unittest tests/test_einstein_{spinning,common,population,jet}.py
```

For related questions compare the
[dimension and twist gap analysis of Collier, Lin and Yin](https://arxiv.org/abs/1608.06241)
and the [separate scalar and spinning twist constraints of Ferragatta, Russo and van Rees](https://arxiv.org/abs/2612.22731).
Here the target is a nonzero-spin **dimension** window given both
support assumptions and a unit vacuum. No priority claim is made.
No full spectrum, CFT or gravity dual has been established.
