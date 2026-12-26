# Unit spin is mandatory, and a single first dimension survives through order 24

26 December 2026 · [Project Einstein](project_einstein.md) · E55

**Result for the full problem.** Any solution requires at least
**4,227,299,750,366,337,071 primary copies with |J|=1 in 8≤Δ<8.25**,
summed over the two signs. Spin two cannot replace spin one there.
[E54](einstein_spinning_20261226.md) forced only the union of those
spins, and [E53](einstein_common_20261226.md) already forced a scalar
below 8.23. No parity assumption enters the bound. The copies can
share a dimension. This does not force both signs, decide the first
spin, require spin two or exclude a fully mixed spectrum.

**Result for finite tests.** We found three exact integer controls
where the entire first band sits at one dimension, shared by spin
zero and spin ±1. They pass all derivatives through degree 23 and
27 higher-order combinations. Each reaches order 24 of the
[E51 integer hierarchy](einstein_jet_20261226.md), compared with
22 for its two earlier paths. A two-term inequality rules out every
order-25 continuation of these three paths even from their first
cells. Other choices remain open. The result says what this set
of equations can resolve. It gives no positive evidence of a full
spectrum, CFT, bulk gravity theory or observation.

## Model and conventions

Fix cL=cR=64, ordinary Virasoro characters, one vacuum, no extra
currents, local finiteness, thermal convergence at every positive
temperature and full S,T invariance. For nonvacuum primaries take
integer J, positive integer counts N and

    p=2π, q=exp(−p), a=21/4, g=11/4, t=Δ−a≥max(g,|J|).

In the following harmonics m is even and n is odd,

    z=1−2J²/t²,   H_m=t^m T_{m/2}(z),
    P_mn=H_m L_n^(2m)(4πt).

T is Chebyshev of the first kind. H_m equals (−1)^(m/2) times
the E51 angular convention. Evaluate by polynomial recurrence.
For each linear combination P the [odd-sector derivation](einstein_population_20261226.md#how-to-check-all-spins-and-energies)
gives

    V(P) = P(−a,0)−2q P(1−a,1)+q²P(2−a,0),
    V(P) + Σ N exp(−pΔ) P(t,J) = 0.

Every calculation includes the vacuum once. The support assumptions
are stronger than the shifted twist gap alone. With the
[conditional classical dictionary](einstein_threshold_20261223.md)
the compulsory unit-spin states have Mℓ≥8/3 and |J|=1. The
dictionary alone cannot identify these states as black holes.

## Excluding a band with no unit spin

Take the [48 exact decimal coefficients](../data/derived/einstein/mixed.json)
in the following order. Every row includes H_m.

* 21 individual rows through degree 11, m=0,2,…,10 in order and
  n=1,3,…,11−m in order within each m.
* All 24 [E54 rows](einstein_spinning_20261226.md#assumptions-and-certificate)
  through degree 201 with their original 46 shared double zeros
  and triangular normalizations in the original order.
* The P=200 [E53](einstein_common_20261226.md) rows G, F and
  (t²−2J²)H, with 99 shared double zeros and maximum total degree 399.

The [checker](../scripts/einstein_mixed.py) reconstructs the rows
from the original nodes by validated interpolation. For t≤16 it
uses the sum of all 48 **unfactored** rows. At each j=|J| from 0
through 15 it proves P positive from max(g,j) through 16, starting
at 3 for j=1. In particular the upper edge of the band is covered.
The 86 intervals use the positive transformed coefficient test of
E53, with recursive subdivision. The compact proof includes the
high-order zeros, where ignoring the other rows would be invalid.

For t≥16 take each of the three groups separately. In each group
remove only its own nonnegative common squared factor, equal to one
for the first group. This is polynomial division justified by
the interpolation equations. With z held fixed, expand the result
in powers of t−16. All 12, 110 and 202 coefficient polynomials in z
respectively are strictly positive over [−1,1]. This covers every
allowed tail spin. Restoring each square and adding the results
preserves nonnegativity, including at the roots.

For j=1 on [g,3], the derivative P′−pP is strictly positive.
Consequently each negative contribution in units exp(−p(t−g))
costs at most −P(g,1). Direct enclosure gives

    V(P) ≈ 0.00036661730372205093336,
    −P(g,1) ≈ 0.58636977566927761789,
    exp(8p) V(P) / (−P(g,1)) ∈ (4227299750366337070.13, 4227299750366337070.14).

The last ratio bounds the population from below even with positive
real weights. Take the ceiling for integer multiplicities.

**Independent internal check.** The isolated referee's first verdict
was verified, including the same integer count. The [second implementation](../scripts/einstein_mixed_referee.py)
used Laguerre recurrences, a separate interpolation solve, a vacuum
normalization larger by exp(pa), and midpoint interval evaluation
on 796 compact pieces. The lead supplied the three-group tail split
and t=16 join as a hint. Both checkers use Arb. The referee was given
the inputs and proposed exclusion without the answer. The remaining
finite controls and order-25 obstruction are lead checks.

## Integer controls and their first failure

For a positive control use all 78 even angular rows through total
degree 23, followed by the same 24 and three rows above. At each odd
degree d≤23, the (d+1)/2 even angular rows span the sector symmetric
in the two chiral variables. Independence follows by comparing the
leading powers of J at fixed t. They belong to the degree-d eigenspace
by the E51 derivation. Pairing opposite spins equally removes the
antisymmetric sector. Thus the 105 equations include the entire
required derivative system through 23 for these controls.

| First Δ and input | Scalar copies | Spin-one copies, both signs | Largest score through order 24 | Direct order-25 score |
|---|---:|---:|---:|---:|
| [8](../data/derived/einstein/mixed-88.json) | 91,355,129,381,655,576,899 | 82,542,061,091,097,548,546 | 1.73 × 10⁻¹⁰ | 2.16 × 10²⁶ |
| [8.03125](../data/derived/einstein/mixed-89.json) | 124,595,541,939,596,013,101 | 133,603,944,460,377,694,606 | 2.42 × 10⁻¹⁰ | 2.17 × 10²⁶ |
| [8.0625](../data/derived/einstein/mixed-90.json) | 176,501,665,627,370,718,659 | 217,623,298,877,792,789,422 | 2.50 × 10⁻¹⁰ | 2.19 × 10²⁶ |

Each input stores 107 triples (t,|J|,N) with exact decimal centers.
The first two are fixed. Every other dimension has radius 10⁻²²⁰.
The [integer checker](../scripts/einstein_mixed_integer.py) verifies
all counts, pairing, supports and interval Newton inclusion. Its
105 moving columns are N exp(−pΔ)(P′−pP). For the center residual
and interval Jacobian, all corrections have magnitude below 10⁻²⁸³.
The exact roots lie in these boxes. Separately the checker uses the
decimal centers as proposals for E51, truncates and rounds up, checks
every parent projection, and scores every integer constraint directly.
A score at most one is admissible. Only three first dimensions have
been tested this way. No continuous family is claimed.

## A degree-25 obstruction with the exterior free

For any full solution consider just

    U(t,J) = (1/2) H_24(t,J) (49−4πt) − L_25(4πt).

These are the (24,1) and (0,25) rows. At Δ≥22, t≥16.75, the
linear factor is negative. Since H_24≤t²⁴, replacing H_24 by
t²⁴ gives a lower bound. The half-line polynomial sign check is
strictly positive there. Therefore the vacuum plus all weighted
contributions **below** 22 must sum to at most zero. This single
constraint covers arbitrary replacements of the whole exterior.

The three examples instead give the following positive sums. Each
original low group may split at the same absolute spin, change its
total count by up to 0.08% and move each copy by up to 0.0008 in
dimension. Allow the Newton box as additional movement. Keep the
support conditions and introduce no additional low groups.

| First Δ | Nominal sum | Upper bound on change | Lower bound after change |
|---|---:|---:|---:|
| 8 | 2.7572 × 10²¹ | 2.2530 × 10²¹ | 5.04 × 10²⁰ |
| 8.03125 | 2.7524 × 10²¹ | 2.2535 × 10²¹ | 4.98 × 10²⁰ |
| 8.0625 | 2.7186 × 10²¹ | 2.2537 × 10²¹ | 4.65 × 10²⁰ |

For a group at center t expand U′−pU at t+x as Σ bₖ xᵏ. Use
δ=0.0008+10⁻²²⁰ and ρ=0.0008. In units of N exp(−pΔ) the
error is at most

    ρ |U(t,J)| + (1+ρ) δ exp(pδ) Σ |bₖ| δᵏ.

This uses the mean value theorem for the entire weighted row.
Every group stays on its own side of the cut. For the rounded
hierarchy the [E51 basis transfer](einstein_jet_20261226.md#verification-of-the-linear-tests)
bounds the allowed error at order 25 by

    (5/4) 2⁻²⁵ [2²⁵ + 4²⁴ 25! / (4π)²⁴] < 677000.

An order-one mesh cell has width 2⁻⁶¹ and preserves counts per
signed spin under projection. The truncation includes all these
low levels and the cut is on the mesh. Any descendant must still
satisfy the stated neighborhood restrictions. Thus no order-25
descendant exists from any of these **three** order-one nodes.

## Search history and replay

Candidate discovery used a Cardy weight exp(−p(√t−√a)²), a Cholesky
change of basis on the sampled matrix, row normalization and linear
programming. A 1/32 grid from g through 10 was coarsened out to 160.
It included all spins through t<14 and selected spins thereafter.
A positive solve supplied the 105 initial groups. Exterior entries
were moved up by 10⁻⁷. Adding groups (t,j)=(3.5,1),(4.5,2) before
rounding restored a square moving system after fixing both first
entries, as in [E54](../scripts/einstein_spinning_integer.py). The saved boxes,
not floating-point feasibility, are the evidence for those controls.

The first spin-one exclusion attempts failed off grid. One mixed
candidate was negative at j=6 near t=6.516. Dropping the highest
three rows also produced failures. A separate unrestricted check
of the first trial hit its 80-second limit. We switched to separate
tail constraints, including the shifted coefficient polynomials in
the search, and refined the compact grid to 1/64. Eleven low degrees
sufficed. Using all 23 was unnecessary for the exclusion. The
finite controls retain all 23. No sampled positivity is used in
either sign proof.

Run the project guard and watcher per AGENTS.md. From the project
root with requirements-bootstrap.txt installed, use Bash

```sh
python scripts/einstein_mixed_integer.py
python scripts/einstein_mixed_referee.py
python -m unittest tests/test_einstein_{mixed,spinning,common,jet}.py
```

The first command includes the full exclusion proof and all three
integer replays. The fast mixed tests cover the angular recurrence,
L₂₅ conversion, negative angular interior, domain failures and
continuation margins. The search is optional. See the
[E54 literature comparison](einstein_spinning_20261226.md#internal-challenge-and-replay)
for the distinction between dimension and twist constraints.
No claim of priority or external validation is made.
