# How much population must lie above the classical threshold?

26 December 2026 · Project Einstein · E131–134

## Conditional result

Assume the [frozen milestone](project_einstein.md). The reduced torus
trace has cL=cR=64, only ordinary Virasoro characters, one vacuum, no
extra currents, integer spin, positive integer primary counts, local
finiteness, convergence at every positive temperature and full S,T
invariance. Away from the vacuum impose Δ≥8 and Δ−|J|≥a=21/4.

At **each signed spin** with j=|J|≥11 set D=√(2j/a) and
W=exp(2πaD)/D. Let N₊ count primary copies with

    16/3 < Δ−j < 29/4,    equivalently 1/12 < δ=Δ−j−a < 2.

Both boundaries are excluded. The internal calculation gives

    5000 W < N₊ < 5·10⁹ W.

At j=13 this requires over 1.70·10³⁵ copies in each orientation,
and at j=14 over 2.62·10³⁶. These numbers include degeneracy.
The upper constant is loose. The lower bound uses positivity without
rounding. Reflection symmetry is unnecessary.

For j≥161, [E59](einstein_twist_20261226.md) bounds the count N₋
in 0≤δ<1/12 between 0.01 W and 7.1 W. Consequently **N₊ > 704 N₋**
at each such signed spin. These are intervals of unequal widths.
The ratio does not compare densities per unit twist. Neither count
includes the classical endpoint. In the [conditional bulk map](einstein_threshold_20261223.md)
the classical rotation test is Δ−j≥16/3. A surplus above that
threshold does not identify individual states as black holes, imply
a dual or compute physical entropy. This tests compatibility within
a two-dimensional model. No complete spectrum, full CFT, observational
result or novelty claim follows. The assumptions could be inconsistent.

## E131. Why moving the low levels matters

Take the [E130](einstein_occupation_spin_20261226.md) 170 equations
and add the real S comparison at (5/16,11/16) which defeated every
previous prefix. With the original 6,678 trial columns and all weights
free, a preconditioned HiGHS search selects 171 atoms. The spin-zero
only run ended with status 4, inconclusive. For spin one start at
Δ=(525+t_grid)/100 shifted up by 10⁻⁸, except shift down at the lower
window edge t_grid=376. Solve the linear system for Boltzmann masses.
Round the corresponding counts to integers, even for nonzero absolute
spin, then split equally between signs. Adjust dimensions by Newton
iteration. Largest initial correction below 8·10⁻¹⁸. The packet
retains all integer counts and final decimal centers.

The verifier rebuilds the low polynomial rows by binomial expansion,
uses the E54 shared-root generator, and differentiates the two S
channels separately. On a box of radius r=10⁻²³⁵ the approximate
inverse C obeys ||I−CJ||∞<4.4·10⁻¹⁶² for the interval Jacobian and
||CF(center)||∞<5·10⁻³⁰¹. The sum of the latter and r times the former
is below r. Contraction proves an exact solution inside. The Jacobian
is invertible there and support inequalities are strict, so small
real variations of the counts also admit adjusted dimensions by the
implicit function theorem. No radius of real count variation is claimed.

Only |J|=1 occurs in 9.01<Δ<9.99 in this example, with
2,478,753,459,531,899,444,461,670 copies. The fresh S comparison at
(7/24,17/24) gives residual about −1.65133·10¹⁷ below Δ=32.001.
The E124 two-height tail estimate at b=1/2 is below 4.69·10¹³.
Keeping that prefix cannot work. The example also shares a defect
with all three E130 controls. Their prefixes lack |J|=13 and 14.
Every convex mixture, even after arbitrary changes preserving these
omissions, already violates [E47](einstein_rank_20261226.md) at
spin 13. E132 quantifies the minimum new population in both sectors
even allowing every other level to move. All the required copies lie
below the chosen cutoff in these two sectors. Adding just enough
copies to meet this bound need not permit any completion.

## E132. Positive projection and finite arithmetic

Take the positive orientation and swap left and right for its opposite.
The exact Fourier coefficient in the reduced trace, for j≥2, is

    m(r) = exp(−2πlj) Σ_{J=j} n exp(−π(l+r)δ).

The direct vacuum contains only 0 and ±1. The chiral continuation
and error bounds are those of [E59](einstein_twist_20261226.md).
Thermal convergence and t=Δ−a≥|J| justify absolute projections and
the finite linear combinations. In particular the 2048 samples at
z=l−ix, w=r+ix are evaluated on the S image. Their dual vacuum
is V(1/z,1/w)/(√z√w) with

    V(u,v) = exp(πa(u+v))(1−exp(−2πu))(1−exp(−2πv)).

For the omitted dual primaries clip each real inverse coordinate
from above at one, use S again with the self-dual trace bound, and
average absolute errors including the Jacobian. Bound positive and
negative aliases separately by halving l and r respectively in the
chiral trace budget and charging the minimum energy of the alias.
Thus m is enclosed with all spins and the high tail included.

Let r=r₀+kh, x=exp(−πhδ), b=exp(−2πh), u=exp(−πh/12).
Use g(x)=(u−x)(x−b)q(x)². Outside the target interval g≤0.
Choose B bounding g(x)x^((l+r₀)/h) on [b,u]. For g coefficients g_k,

    N₊/W ≥ D exp(2π(lj−aD)) Σ g_k m(r₀+kh) / B.

For an upper bound replace the sum divided by B with any
m(r)exp(2π(l+r)), since every counted copy contributes at least
the corresponding inverse exponential after removal of exp(−2πlj).
Take the smallest such upper estimate. An initial target of 10⁹
failed, even after using all 21 moments in this way.

Use h=1/16, r₀=1 and ascending coefficients of q rounded from a
moment-matrix search. The polynomial used in the proof is exact.

    [−2,44,−286,595,39,−704,−251,−50,−8,−1]

Use 1024 closed interval boxes for B. The replay verifies the following
conservative bounds. Each row is in units of W.

| j | l | Lower exceeds | Upper below |
|---|---:|---:|---:|
| 11–21 | 0.23 | 6525 | 4.43·10⁹ |
| 22–160 | 0.16 | 8839 | 1.94·10⁹ |
| 161–399 | 0.09 | 8959 | 5.15·10⁸ |

An [isolated internal reviewer](../scripts/review/e132/FIRST_VERDICT.md)
shared the E59 projection and independently checked the conversion
and polynomial maxima, finding stronger finite lower bounds. The
review did not check the new upper bounds or E133. A separate
exploratory continuation to 400–947 at l=.06 stopped on a failed
imaginary-part check at 80 decimal digits. It supplies no evidence.
The next argument covers that region without using these samples.

## E133. Unbounded support

For every j≥168 take l=1/D, D≥8. Use the [E48 integral enclosure](einstein_rank_20261226.md)
with s=1/√D. Its saddle routine returns enclosures for
D exp(−πaD)m(r). Since 2lj=aD, this is exactly the sum of the
corresponding Boltzmann weights divided by W. The left null, outer
arcs and transformed primary errors are all included as in E48.
Here 1.8≤r≤2.4, H=r+1/(4r)≥1, and with G=17/64 the decreasing
error tests at D=8 satisfy D(1−G)πa>2 and Dπa>3. The angular
variable rescales by s³. The integration covers 0≤w≤2 in 1024
boxes using symmetry, separately for each of 32 closed s boxes
from zero to 1/√8. This covers a continuum and the limiting end.

Use the same sign argument with q=1, r₀=9/5 and h=3/10. Drop l
only in the cap since x≤1. For the upper bound use r₀ and retain
l=s² throughout each box. The normalized lower bound exceeds 5166
and the upper is below 5.40·10⁸. The join overlaps the finite
calculation on 168–399. An [isolated E133 reviewer](../scripts/review/e133/FIRST_VERDICT.md)
rebuilt the saddle integral, checked the scaling and tails, and
used the analytic maximum of the quadratic times a real power.
The reviewer conditioned the result on B(1/2)≤10⁵⁴. Under the
milestone gap t≥11/4, diagonal S gives
B(1/2)=2V(2,2)/(1−2exp(−3π·11/4)) <10³⁰. The lead checked this
input explicitly and replayed both resolutions. At 64×4096 the
review gives a lower bound above 5500 and upper below 538 million.
We retain the weaker constants that passed both methods. These are
internal checks with shared E48 formulas and Arb arithmetic.

## E134. An equal-width check in the limit

The ratio 704 above includes a factor of 23 in interval widths.
What happens at equal width? Here is a consequence of the earlier
[E17 kernel estimate](einstein_inverse_20261223.md), with its
normalization unchanged. It is an asymptotic calculation for either
signed orientation. It does not give a finite onset for the ratio.

Write v=δ/2, p=2π, α=p√(2a), β=p√(2a−4), and

    k(v) = √(2/v) [cosh(α√v) − cosh(β√v)].

Let μ_j put n/W at each v of the chosen signed spin. To justify
a limit of the unsmoothed counts, first weight this measure by
exp(−p(8+1/D)v) and push forward to y=exp(−pv) in [0,1].
For each fixed integer m≥0, its mth moment is E17's M(8+m).
Eventually 8+m≤0.55D. Its difference from the same integral with
μ_j replaced by k(j+v)k(v)dv/W is at most 3D² exp(−3D).
For fixed v, k(j+v)/W tends to 1/√a by the leading cosh term.
The concavity bound k(j+v)/W ≤ (2/√a)exp(pv/D) supplies a
common integrable majorant after weighting. Thus the moments tend
to those of the pushforward of exp(−8pv) k(v)dv/√a.

The zeroth moment bounds total weighted mass. Polynomial uniform
approximation on [0,1] therefore gives weak convergence. On a fixed
bounded v interval the limiting measure has no endpoint atoms and
the inverse weights converge uniformly there. This justifies removal
of the weight on such intervals, allowing either endpoint convention.
It does not imply microscopic smoothness of a discrete spectrum.

Consequently the limit of the count divided by W for 0≤δ≤d is

    F(d) = 2√(2/a) [sinh(α√(d/2))/α − sinh(β√(d/2))/β].

The limiting density in δ is k(δ/2)/(2√a), smooth through 1/12.
At d=1/12 we obtain F(d)≈0.92180847 and F(2d)−F(d)≈5.96977754.
**The ratio for adjacent equal-width bands tends to 6.47615824.**
The full wider band instead tends to 20,729,073.67 in units of W,
consistent with the conservative E133 bounds. A larger count above
the threshold follows here from a smooth distribution. No abrupt
physical transition can be inferred from these counts. A positive
series check of the integral is in the regression tests. No
independent review of this limiting argument is claimed.

## Replay

Use the quota rules in AGENTS.md and the pinned bootstrap environment
with normal Python assertions. From the project root in Bash run

```bash
export PYTHONPATH="$PWD/scripts${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_occupation_moving.py
python scripts/einstein_above.py
python scripts/review/e132/review.py
python scripts/review/e133/review.py
python -c 'from scripts.review.e133.review import main; main(64,4096)'
python scripts/einstein_threshold_ratio.py
python -m unittest tests/test_einstein_{above,occupation_spin,rank,strip}.py
```

The lead replayed the verifiers and 20 targeted tests passed.
The earlier attempt to load a test module named twist failed because
the relevant tests are in strip. The numerical work is internal.
