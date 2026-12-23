# Spin fluctuations at the modular fixed point

23 December 2026. E41–43, [Project Einstein](project_einstein.md).
These are conditional bounds on every spectrum satisfying the
milestone assumptions. They use the complete allowed support and
no choice of initialization. Existence remains open.

## Results

Use a spatial circle of circumference 2π and dimensionless inverse
temperature 2π, zero angular potential. Set q=exp(−2π). Count each
primary with multiplicity N and write S=Σ N J² q^Δ over nonvacuum
primaries. The following fractions refer to S.

| Region | Guaranteed share |
|---|---:|
| Δ−abs(J) > 25/4 | >82% |
| Δ−abs(J) > 16/3 and Δ < 15 | >94% |

The two regions overlap. With **all** states including the vacuum
and Virasoro descendants, the normalized variance satisfies

    0.8427 < Var(J) < 0.8568.

Over 93.57% of this variance must come from families whose primary
is in the second region. This classifies families by the primary,
without imposing the same cuts on each descendant. No claim about
the fraction of states follows. These constants are sufficient
bounds with no claim of optimality.

Under the classical AdS₃ dictionary Mℓ=Δ−c/12 at c=64, the second
region lies strictly above the classical horizon condition. The
[fixed-spin bound](einstein_spin_20261223.md) forces infinitely
many primary copies below this condition but above or on the
shifted threshold. Their abundance can coexist with a small
thermal contribution. The spin variance is the second derivative
of log Z with respect to the real source λ in exp(λJ) at λ=0.
Angular S at i implies zero mean spin by differentiating in the
real torus coordinate, since S reverses its tangent. This needs
no reflection symmetry. In an ensemble with source βΩJ, the
derivative of mean J with respect to Ω is β Var(J).

These are boundary thermodynamic statements. Even if such a CFT
exists, this does not identify the participating states as black
holes, supply a dynamical dual or predict an astronomical signal.

## Scope and crossing identities

Take cL=cR=64, one Virasoro vacuum and no additional currents.
Use ordinary nondegenerate Virasoro characters for nonvacuum
primaries, integer J and t=Δ−21/4≥max(11/4,|J|). Require positive
multiplicity, local finiteness, absolute convergence at every
positive temperature and exact torus modular invariance. The
inequalities even allow positive real multiplicities. At every
finite polynomial order, a smaller positive inverse temperature
dominates the weighted sum since |J|≤t. This also permits a
neighborhood of λ=0.

Extend the [earlier angular tests](modular_bootstrap_replication_20261223.md#extension-assessment--resolving-spin).
For a polynomial F let

    V(F) = F(−21/4,0) − 2q F(−17/4,1) + q² F(−13/4,0).

This formula uses F even in J. For each listed even m and odd n,

    Fₘₙ(t,J) = tᵐ Tₘ(J/t) Lₙ^(2m)(4πt),
    Σ N q^Δ Fₘₙ(t,J) + V(Fₘₙ) = 0.

Here T is the first Chebyshev polynomial family and L is the
generalized Laguerre family. To verify, use the two chiral inverse
temperatures of [E4](einstein_threshold_20261223.md). The generating
function of Lᵢ^(−1/2)(X) is (1−z)^(−1/2) exp(−Xz/(1−z)).
Take X=2π(t+J) and Y=2π(t−J). The two generating parameters
induce temperatures (1+z)/(1−z) and (1+w)/(1−w). Simultaneous
sign reversal inverts them and the square roots absorb the modular
factor. Thus products of total odd index vanish in the reduced
crossing sum including the four vacuum terms. The common factor
q^(−21/4) cancels.

For each of the 35 rows the rational-arithmetic regression
expands (4π)ᵐ Fₘₙ into those products of total index m+n.
Use (X+Y)ᵐ Tₘ((X−Y)/(X+Y)) = Re(√X+i√Y)^(2m) as a polynomial.
Leading monomials determine the proposed expansion coefficients.
Every lower monomial is then checked independently. This avoids
assuming a general angular decomposition theorem.

## Sign certificates

The [four packets](../data/derived/einstein/) contain exact decimal
coefficients in ascending even m, then ascending odd n from 1 to
21−2m. Use m through 4 for the interior test and through 8 for
the others. The primary fraction tests with region indicator I
and target r verify

    V(F) < 0,       F(t,J) ≤ (I−r) J².

Summing yields Σ N q^Δ (I−r) J² ≥ −V(F)>0. Both vacuum values
are below −0.00004999. The stricter uncounted sign holds on both
interfaces. The verifier also requires the stricter sign everywhere
in the tail.

For the full observable let P=Σ N q^Δ and H=P+(1−q)². Each
primary family contributes the same oscillator product
D=∏_{k≥1}(1−qᵏ)⁻² on top of its primary Boltzmann weight.
The vacuum family omits both level-one oscillators. Differentiating
the log of the product in the angular source gives oscillator
variance v=2Σ_{k≥1} k² qᵏ/(1−qᵏ)². Its tail from k=11 onward
is bounded by its first term divided by 1−2q. The vacuum
oscillator variance is v−2q/(1−q)². Therefore

    Var(J) = v + (S−2q)/H.

For (σ,d)=(+1,0.839) and (−1,−0.853), verify separately

    F(t,J) < σ J²−d,     V(F) < −2σq−d(1−q)².

It follows that σ(S−2q)>dH. The two vacuum margins exceed
0.000159 and 0.000630 respectively. With v≈0.0037768906 this
gives the stated variance interval. The selected families alone
contribute more than 0.94 S/H to Var(J). Writing U=(S−2q)/H,
their fraction exceeds 0.94 U/(U+v)≥0.94·0.839/(0.839+v)>0.9357.

### Whole support

The [lead checker](../scripts/einstein_rotation.py) covers each
integer absolute spin below a join at t=20 (25 for the lower
variance packet). Split at all relevant indicator jumps. On each
closed interval [l,r], substitute t=l+(r−l)/(1+x), clear the
positive denominator and require every power coefficient positive,
bisecting as needed. Above the join use z=J²/t²∈[0,1]. Expand the
slack in powers of t minus the join. Every coefficient polynomial
is positive over the whole z interval by the same interval test.

The [alternative checker](../scripts/einstein_rotation_replay.py)
uses Bernstein coefficients, subdivision and a join at 40.
It derives from the E42 reviewer's code, generalized by the lead.
Both checkers use Arb, without reliance on the search grid.
Independent internal reviewers given raw coefficients verified
the 80% version of E41 and 94% E42 on their first attempts.
The 82% strengthening, full variance conversion and E43 certificates
have two local checks but no separate referee verdict. No external
review or literature priority claim.

## What changed and what failed

- The first fourth-harmonic equation uses the negative of F₄₁
  (m=4,n=1). Its residual lies in (9179,9180) for the E2 and E5
  boxes and (−9,−8) for the 15-height integer box. They cannot be
  exact full solutions. Passing the two coarse fraction bounds
  does not suffice. In the E16 S-only control all nonzero spins
  are floor(t), so none satisfies the interior condition. E41
  excludes that entire endpoint reduction for full crossing.
- Degree-21 proposals were selected after exploring lower and
  higher degrees. Coarse spin-zero sampling gave wrong signs
  between points. The first lower variance proposal also failed
  at t=J=25 outside the dense grid. Adding 5·10⁻²⁵ to the n=21
  thermal coefficient corrected it. A regression removes that
  change and detects the failure. Some other proposals failed
  the sufficient tail check, which alone proves no violation.
- The E15 positive weight by itself controls a count, without
  resolving angular fluctuations. These new inequalities use
  direct crossing and need neither the E15 count nor the E31
  repair assumptions. They leave general consistency undecided.

## Reproduction

After the mandatory live allowance check, use python-flint 0.9.0
and assertions. The two checkers need no search run. NumPy and
SciPy are needed only to regenerate proposals.

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_rotation.py
python scripts/einstein_rotation_replay.py
python tests/test_einstein_rotation.py
work=$(mktemp -d)
python scripts/einstein_rotation_search.py "$work"
for f in "$work"/*.json; do cmp "$f" "data/derived/einstein/$(basename "$f")"; done
```

All four proposals reproduced byte for byte locally. Different
LP implementations may return other coefficients. Verify the
saved packets separately.
