# How a near-minimal finite repair fails

26 December 2026 · E113–115 · [Project Einstein](project_einstein.md)

## The finite problem

Use the [E111–112 family and error model](einstein_spin_cost_20261226.md)
with h=166000000000000000000 retained scalar copies at t=11/4
and nothing else retained through 3. Permit signed external
inputs f on [6,9] at |J|≤2. Minimize the total variation of f
subject to just these conditions on the resulting signed invariant.

1. The scalar threshold is zero.
2. The three even right limits of the density at 3 are nonnegative.
3. The scalar moments of Xʸ for y=12,…,24 on t>3 are jointly
   represented by a positive measure, X=exp(−2π(t−3)).

Under the shared E28 assumptions the infimum lies between
**1.123·10²⁷ and 1.130·10²⁷**. The gap is less than 0.63%
of the lower bound. This says how much a restricted collection
of observations costs. The upper construction is signed, with
an actual negative density on several intervals. It is not
an upper bound on the cost of a full positive solution.

## E113 · Upper bound

Use [the control script](../scripts/einstein_spin_control.py).
For scalar inputs let z be affine in √u, and for spinning inputs
affine in u, mapping [6,9] onto [−1,1]. Each unit exterior
input is uniform in z on the closed interval with center
i/60−1 and radius 10⁻⁴, intersected with [−1,1]. The rightmost
intervals therefore have half length. Use the following
(k,i,sign), with each positive spin split equally over its signs.

    (0,102,+) (1,106,+) (2,21,+) (0,3,−)
    (0,120,−) (2,47,−) (2,120,−)

These intervals are disjoint within each spin. Direct negative
atoms are absent. Integrate the finite polynomial for each
response exactly in z, retaining the uniform column error.
For k=0,…,12 use X^(12+k)(1−X)^(12−k) as an invertible
change of moment basis. With S=10²⁶ the 17 unknowns are
the seven input magnitudes divided by S, three right limits
divided by S, and seven representing weights times X¹²/S.
Use X equal to 70,71,139,188,189,197,198 divided by 200.
These nodes are for the moment representation. They are not
inserted into the modular invariant.

A floating point linear program selected the active columns.
The first direct interval solve failed to resolve invertibility.
For a fixed midpoint inverse C and interval system Ax=b, the
[checked solve](../scripts/einstein_spin_control.py) verifies
‖I−CA‖∞<10⁻⁶ and encloses the solution of CAx=Cb with
strictly positive entries. The underlying exact system is
one of those enclosed. Thus it admits exact weights even
though they are specified implicitly. Summing the first
seven gives a variation below 1.130·10²⁷. The [internal
review](einstein_control_referee_20261226.txt) verifies this
implication and the formulas below given the tables.

### Holdout and compact budget

We froze the seven intervals and tested them without refitting.
The [matrix replay](../scripts/einstein_spin_holdout.py) uses
averages of scalar powers or of Chebyshev polynomials. For
i≥2 the antiderivative is
Tᵢ₊₁/(2i+2)−Tᵢ₋₁/(2i−2), with the two lower orders integrated
directly. With the eight normalized input columns in V, define
A=UV. For any probe with row Y the responses are YV−YGA.
Use the vacuum response minus YG l as the raw part. These are
measures relative to dt/√(t²−J²) per signed spin, apart from the
mass test which integrates the scalar row against dt/t.

The E29 scalar mass on (3,3.05] changes from below −9·10²²
to **above 2.7·10¹⁹**. The six additional energies tell a
different story. The right limits at 3 are positive but all
three sectors eventually give strictly negative point values.

| Shifted energy t | Scalar | Spin one | Spin two |
|---|---:|---:|---:|
| 3.01 | + | + | + |
| 3.05 | + | − | − |
| 3.10 | − | + | + |
| 3.25 | − | − | − |
| 3.50 | + | + | + |
| 4 | + | − | + |

The [saved run](einstein_spin_holdout_replay_20261226.txt)
gives the magnitudes. Neither direct external input nor any
high-spin packet reaches these points. All induced contributions
are continuous here by the locally uniform kernel estimates.
Each negative sign therefore persists over a nonempty interval.
In particular the positive moment representation is a different
measure from the actual signed scalar density.

For the compact seed form the columns (l,A) and use the
[E108 weighted Gram matrix](einstein_edge_floor_20261226.md).
Contract the resulting 9 by 9 matrix with 1, h and the seven
magnitudes in original units. Signs are already in V. The
squared integral is <1.77·10⁷⁷, giving variation below
1.20·10³⁹ including direct inputs and the band errors. Indeed
the omitted variation is bounded by
8[2·10⁻²³⁵+2·10⁻⁵⁷(1+h+1.13·10²⁷)] and the direct
variation is at most h+1.13·10²⁷. Thus the E109 high-energy
guarantee from t=37 applies to this example too.

## E114 · Lower bound on the original finite test

Take Q(X)=0.001+Σ aᵢ Xⁱ(1−X)^(12−i) with the exact decimal
coefficients in the [dual checker](../scripts/einstein_spin_dual.py).
Test X¹²Q(X), adding 260190225342730200 times the net threshold.
The weights have both signs. On each of 128 equal intervals
write Q in the local power basis Σ pⱼ zʲ on 0≤z≤1. Its local
degree-12 Bernstein coefficients are

    bᵢ = Σ_{j≤i} pⱼ binom(i,j)/binom(12,j).

All exceed 0.0008. This proves positivity for every X.
An unshifted trial failed this coefficient check and the
original sampled dual did not certify positivity between nodes.
The added constant is part of the verified functional.

Use the same interval-enclosed columns as E111. The fixed term
is below −1.125·10²⁷. For every exterior spin the absolute
response is below 1.00123, using 4096 closed intervals and
the derivative bound. Hence ‖f‖TV>1.123·10²⁷, even ignoring
the edge constraints. A [separate implementation](../scripts/review/e114/FIRST_VERDICT.md)
proved positivity by rational subdivision and verified the
lower bound independently on the shared table.

## E115 · Can another input at the same cost fix the failure?

For the 18 newly exposed points recompute the full
[response table](../data/derived/einstein/spin-points.json)
with the E111 generator. Each direct point probe uses the
basis of the output spin at its energy for the observation row.
The tip uses the separately inverted k=3 input at u=3.
For a spinning output the observed value is the mean over
its two signs. In this family positivity implies nonnegative
values there by continuity. A general modular spectrum has
no such point-density requirement.

For all probes here u·t≤36. With Z=16π²·36 the omitted
observation kernel is bounded by
1000 Z²²⁵/[450! (1−Z/(451·452))]<4·10⁻¹⁵³ as in E28.
The band inverse still only uses u·t≤27. Each truncated
observation has absolute coefficient sum <10²⁸ and hence
the error per column is bounded by

    8·10²⁸·2·10⁻⁵⁷ + 4·10⁻¹⁵³ (1+8·10⁷²) < 2·10⁻²⁸.

The high-packet images and their band response are negligible
by E109. We allow 10⁻²⁷ per raw or unit and retain arithmetic
intervals throughout. The E113 direct matrix replay allowed
10⁸ in the final observation, more than enough after multiplying
by the input magnitudes. The [table-based check](../scripts/einstein_spin_points.py)
reproduced the signs with the E113 intervals in a second order
of computation.

Each of the [two witnesses](../data/derived/einstein/spin-witness.json)
combines a positive scalar polynomial in the E112 convention,
nonnegative multiples of point densities and a free multiple
of the zero threshold. Keys t/j denote shifted energy and
absolute spin. We used the now exposed measurements to design
these tests. They no longer serve as independent holdouts.

* At the fixed count and energy, the negative fixed contribution
  and the maximum external response require **‖f‖TV>6.54·10²⁸**.
* When the retained band can vary over all spins, the raw term
  is below −3.369·10²⁸. The maximum retained response is below
  88, including the tip. Use the E15 bound of 1.028·10²¹ for
  the entire population. The absolute exterior response is below
  1.00723. Together these require **‖f‖TV>3.34·10²⁸**.

The first witness does not give the second conclusion. For each
one we bound the exterior polynomial on 2048 closed intervals
per spin. The moving band uses 1024. Thus the extra constraints
exclude every input at the E113 budget, even allowing the entire
low band to change. The same external spin and energy restrictions
remain. This leaves open larger corrections, different support
and the full integer modular problem. There is no established
conversion of these lower bounds on the external input into
an upper bound on feasible total compact variation.

The [independent E115 replay](../scripts/review/e115/FIRST_VERDICT.md)
uses a different interval cover and independently establishes
bounds of 6.5343·10²⁸ and 3.3527·10²⁸ respectively. The
difference in rounding reflects the different covers. The
first witness exceeds unit absolute response at k=1 and
u=1911/256. Using the sampled cap of one would overstate
the conclusion. Both implementations use larger proven caps.

## Replay

Use the live quota guard and host watcher per AGENTS.md. From
the root, using the pinned environment with assertions enabled,

```bash
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
set -e
python scripts/einstein_spin_cost.py
python scripts/einstein_spin_control.py
python scripts/einstein_spin_dual.py
python scripts/einstein_spin_points.py
python scripts/review/e112/review.py
python scripts/review/e114/review.py
python scripts/review/e115/review.py
python -m unittest tests/test_einstein_{spin_cost,edge_floor,anchor,repair,signed_gap,theta_tail,cusp}.py
```

The longer runs use an additional 675-dimensional inverse
each. Recheck the quota before each as well as every two
minutes during work. The first run stores the observations
in the even convention. The second below adds the exposed points in
a separate file. The last run integrates the selected packets
directly. The measured user CPU times were 140.26, 129.81
and 144.11 seconds respectively. Use E28 for upstream table
generation.

```bash
work=$(mktemp -d)
python scripts/einstein_spin_table.py "$work/spin.json"
cmp "$work/spin.json" data/derived/einstein/spin-12-24.json
python scripts/einstein_spin_table.py "$work/points.json" --points
cmp "$work/points.json" data/derived/einstein/spin-points.json
python scripts/einstein_spin_holdout.py
```

The quick tests do not rerun the large inverses. The three
arithmetic reviews share their respective finite tables. No
external replication or priority claim has been made.
