# Mandatory spin populations with freely movable low levels

26 December 2026 · [Project Einstein](project_einstein.md) · E52

**Result.** Every solution of the first milestone must have at least
18 distinct pairs (signed spin, dimension) below Δ=15. For each spin
0, ±1 and ±2, two of its dimensions in this range must differ by
more than 1/2. There must also be at least two for each of ±3, and
at least one for each of ±4 and ±5. Different spins can share a
dimension. The intervals need not be empty between required groups.

These are necessary conditions. There is no prescribed low core,
spin symmetry, or choice of high-energy completion. Existence remains
open. The exact modular equations are essential. The estimates also
work for positive real weights, except for rounding counts to integers.

## Forced populations

Each entry gives a strict lower bound on copies of **each signed spin**
in the specified dimension window. Count only primaries. A dash means
the test was not used. The middle window overlaps others and cannot
generally be added to them.

| Absolute spin | First interval and copies | (9,12) | Second disjoint interval and copies |
|---|---|---:|---|
| 0 | [8,10.5) > 10^18 | > 3.4 × 10^22 | (11,15) > 7.6 × 10^27 |
| 1 | [8,10.5) > 2.8 × 10^17 | > 8.5 × 10^21 | (11,15) > 7 × 10^27 |
| 2 | [8,11) > 1.2 × 10^17 | > 4.1 × 10^21 | (11.5,15) > 3.8 × 10^28 |
| 3 | [8.25,12) > 10^18 | > 9.9 × 10^20 | (12,15) > 5.1 × 10^28 |
| 4 | [9.25,13) > 1.2 × 10^20 | — | — |
| 5 | [10.25,15) > 5.9 × 10^24 | — | — |

Under the [classical AdS₃ identification](einstein_threshold_20261223.md#conditional-bound)
the groups in the last column all satisfy Δ−|J|>16/3. Their sum
alone exceeds 1.99 × 10^29 primary copies in 11<Δ<15. These are
boundary quantum numbers in a hypothetical model. The count does
not identify individual states as black holes, fix gravitational
dynamics, or establish a black-hole entropy law.

[The earlier Fourier tests](einstein_feedback_20261223.md#e10-when-must-the-first-low-spin-states-occur)
gave upper limits 12.28, 12.41 and 12.82 on the first level for
absolute spins 0,1,2 per sign. Replaying [E47](einstein_rank_20261226.md)
on the same low windows gave no positive direction below 12 at
spins 0 through 5. Below 15 that test certifies only one level
per sign through spin four, nine pairs in total. This comparison
concerns the specific tested matrices. It does not show optimality
of either method. E47's stronger counts at larger cutoffs still apply.

## How to check all spins and energies

Take cL=cR=64, ordinary Virasoro characters, one vacuum and no other
currents. Require thermal convergence at every positive temperature,
local finiteness and full S,T invariance. Put p=2π, a=21/4, q=exp(−p),
t=Δ−a≥max(g,|J|), g=11/4, J integer. Each of the 14
[coefficient lists](../data/derived/einstein/population.json) specifies

    P(t,J) = Σ cₘₙ tᵐ Tₘ(J/t) Lₙ^(2m)(4πt).

Use m=0,…,23 in ascending order (even only for unsigned scalar
rows), then n ascending from zero with m+n odd and ≤23. There
are 156 signed or 78 scalar entries. In particular n=0 occurs
for odd m. T is the Chebyshev polynomial of the first kind.
This signed basis is needed to separate spins of opposite sign.

The [E45 operator argument](einstein_first_20261225.md#e45-the-exclusion)
works without restricting m to be even. In X=p(t+J), Y=p(t−J)
the homogeneous angular polynomial is proportional to
(X+Y)^m Tₘ((X−Y)/(X+Y)). The sum of chiral Laguerre operators
acts on each term with eigenvalue −(m+n), using the Chebyshev
equation and the generalized Laguerre equation. Products with
parameters −1/2 in X,Y form a triangular eigenbasis, so only
mixed indices of total degree m+n occur. These are exactly odd
coefficients of the [E51 generating function](einstein_jet_20261226.md).
Absolute convergence at smaller real parts permits continuation
and differentiation. This uses exact crossing directly, without
any error transfer from the E51 discretization. Therefore

    V = Σ_{l,r=0,1} (−q)^(l+r) P(l+r−a,l−r),
    V + Σ_primary N q^Δ P(t,J) = 0.

The [checker](../scripts/einstein_population.py) verifies V>0 and
P>0 outside the indicated window. For every integer spin with
|J|<25 it recursively encloses closed intervals through t=25.
On [l,r] positivity follows from positive coefficients of
(1+x)^d P(l+(r−l)/(1+x),J) with d the degree at fixed spin.
At t≥25 expand in powers of t−25 holding z=J/t fixed. Each of
the 24 coefficients is strictly positive on −1≤z≤1 by the same
test. All allowed boundary points are included. The upper endpoint
of each target and the lower endpoint when above support have
positive sign. For nonzero spin the negative sign of J is also
covered by replacing P(t,J) by P(t,−J), since the vacuum is invariant.

In the target range split into 256 closed intervals, translate
the polynomial to each left endpoint l and evaluate over the
whole offset interval by Arb. If its lower bound is negative,
multiply its magnitude by q^(l+a), the largest thermal factor
there. The maximum M bounds the negative contribution per copy.
Then N_window ≥ V/M. The displayed numbers are rounded down.

## Stronger constraint on the very first band

This separate test uses higher thermal orders from [E15](einstein_clear_20261223.md)
and [E45](einstein_first_20261225.md). It does not follow from
degree 23 alone. Let N₀ count scalars at 8≤Δ<8.25 and N₁ both
signs of spin one at 8≤Δ<8.1875. Then

    N₀ / 12875692350623016722.30 + N₁ / 17165214302361709566.57 > 1.

This increases the guaranteed total from 9,978,214,448,848,909,795
to **12,875,692,350,623,016,723**. With no scalars the new bound
is **17,165,214,302,361,709,567**. The separate E15 lower bound
on all spins through the wider first band remains in force.

Use E45's polynomial P with vacuum V and E15's thermal polynomial
F with F(g)=1, zero at 3 and the 49 double zeros. Its thermal sum
over primaries with weight exp(−p(t−g)) is A≈1.43515138 × 10^20.
Set α=319/1000 and

    H(t,J) = A q^8 P(t,J)/V − α F(t).

The weighted primary sum of H with weight exp(−p(t−g)) is
−A(1+α). Above 3, P≥0 and F≤0. On [g,3] verify H(t,2)>0 and
on [47/16,3] verify H(t,1)>0. Spin three can enter only at 3.
For spins 0,1 the weighted H is strictly increasing on the band
by the sign of H′−pH, with H(g,J)<0. The same interval transform
checks these four signs. Thus N₀/D₀+N₁/D₁≥1 with
Dⱼ=−A(1+α)/H(g,j). Enclosures give

    12875692350623016722.30 < D₀ < 12875692350623016722.31
    17165214302361709566.57 < D₁ < 17165214302361709566.58.

For the integer bounds use D₀<D₁ before rounding. For the mixed inequality use
the **lower** endpoints for the denominators. Rounding them up to
the two integer ceilings would unjustifiably strengthen the mixed
claim. Only the total and the pure cases use integer ceilings.

## Search, checks and limits

The initial grid proposals failed sign checks between samples.
The first conversion to interval constraints also lost precision
at high spin. In the [retained search](../scripts/einstein_population_search.py)
translate each polynomial with Arb before converting to floating
point. Impose Bernstein coefficient inequalities by interval and
on the eight equal subdivisions of the angular tail. Use QR
preconditioning and iteratively add violated inequalities from
the finite proposal matrix. Treat all weights as proposals. Read
the stored decimals as exact rational values for verification.
A trial at signed spin six below 15 timed out. The attempted
tighter scalar cutoff 10 was inconclusive. The spin bounds are
sufficient, with no optimality or priority claim.

One isolated reviewer passed all 14 sets of signs and the four-term
vacuum, checked the Fourier eigenvalue of all 156 modes with rational
arithmetic and enclosed each maximum by derivative subdivision. The
[referee replay](../scripts/einstein_population_referee.py) gives
stronger copy counts than the conservative table. A second isolated
reviewer independently reconstructed the thermal functional and
passed the new band signs, assuming the E45 tail. Their first
report corrected a vacuum sign during the calculation and mistakenly
rounded the **mixed** denominators upwards. The exact denominators
agree. The lead corrected the rounding as explained above and
rechecked the E45 tail. See the [combination replay](../scripts/einstein_tradeoff_referee.py).
These are internal checks. No independent external reproduction.

Use the quota and watcher instructions in AGENTS.md. From the root

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_population.py
python scripts/einstein_population_referee.py
python scripts/einstein_tradeoff_referee.py
python -m unittest tests/test_einstein_{population,jet,first,rank}.py
```

Optional proposals use NumPy and SciPy. Optimizer choices can vary.
The two examples use the original and expanded grids respectively.

```sh
work=$(mktemp -d)
python scripts/einstein_population_search.py 0 8 10.5 "$work/scalar.json"
python scripts/einstein_population_search.py 3 12 15 "$work/three.json"
```
