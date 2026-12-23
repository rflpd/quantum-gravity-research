# Infinite spin support still leaves the low spectrum undetermined

Project Einstein, E8–E10. 23 December 2026. Internal calculations.

**Decision.** A positive discrete integer spectrum with infinitely many
spins satisfies the [126 equations](einstein_spin_20261223.md) and
the stated large-spin count requirements simultaneously. It fails full
modular invariance. Even adding arbitrary positive primary states while
keeping its low levels fixed cannot repair it. The all-support argument
below also forces low states separately at five signed spins. The bounds
do not settle existence.

Use the previous assumptions throughout. Equal central charges 64, one
vacuum, no extra currents, ordinary Virasoro characters, nonnegative
integer multiplicities, integer spins and non-vacuum Δ≥8, Δ−|J|≥21/4.
Require absolute convergence at all positive temperatures. All
statements about necessary conditions assume full torus modularity.
The constructed example is tested against this requirement.

## E8. How much can the mandatory high spins contribute?

Write a=21/4, t=Δ−a, p=2π and g=11/4. Thus t≥max(g,|J|). For any
full model, use the earlier [positive diagonal estimate](einstein_threshold_20261223.md#proof-and-numerical-certificate)
at b=1/14 to bound the entire contribution from |J|≥948 to each
of the 122 original rows in the normalization of modular_integer_verify.
An envelope for the absolute contribution per copy is

    Q(t) exp(−3pt/4),    Q(t)=3t² 2^163 (1+4πt)^159.

Indeed the Laguerre expansion has binomial coefficients at most
2^163 and the absolute powers divided by factorials sum to at most
(1+4πt)^159. The angular factor is bounded by 3t². The thermal and
elliptic rows have at most quadratic growth after removing the
exponentials, with decay rate at least 3p/4. Their small constant
factors fit inside Q. The logarithmic derivative of Q is ≤161/t.
Hence Q(t) exp[−p(3/4−b)t] decreases from 948. Multiplying its
endpoint value by B(b) bounds the absolute sum by **10⁻⁸⁵⁰** per
row. This is normalization-dependent. It says nothing comparable
about the four asymmetric and hot rows added in E5.

### Construction

The registered [series](../scripts/einstein_infinite.py) adds one
level per signed spin ±j for every positive j≥948. Set

    D=√(2j/a),     v=1/√j,     Δ=a+j+2v,
    n=ceil(exp(2πaD)/(64D)) per sign.

Then 0<v<1/24 and the twist approaches a from above. At j=948
the multiplicity exceeds 1.45 × 10^269. All larger j meet the
previous uniform lower bound. Local finiteness follows from Δ≥j.
Growth of n is at most exp(2π√(2aj)), subexponential in j. This
ensures convergence even with polynomial factors on compact subsets
of the positive temperature domain. The example makes no attempt
to reproduce the full asymptotic distribution at fixed spin.

The series is fixed while solving for 126 core dimensions. Include
it in the four extra equations before solving for new core counts.
One Newton step sufficed for the chosen proposal precision. The
[packet](../data/derived/einstein/infinite.json) at 842db46 has
SHA256 a10c4d51b156bbab530095da85ec114f7408fe89a301c1f96d9715ea934e67ee.
It encodes the core and a series identifier. The finite list alone
does not solve the equations.

* For these chosen counts we cannot assume S to bound the remainder.
  Instead n≤exp(j) and t<j+1 imply a bound by summing
  2 Q(j+1) exp[(1−3p/4)j] geometrically from 948. The log derivative
  is at most 1−3p/4+161/948. The sum is below 10⁻⁸²⁴ per low row.
* In the remaining four rows sum both orientations explicitly through
  j=6399. Replace each ceiling by its argument plus the entire interval
  [0,1]. For both direct and reciprocal temperatures the smaller
  inverse temperature exceeds 0.055555. At and beyond K=6400 replace
  2π√(2aj) by its upper tangent at K, then sum the resulting decaying
  geometric series. The remainder per orientation is below 8 × 10⁻²⁶³.
  A regression repeats the calculation at K=6600.
* Include these intervals in the constant term of the
  [contraction test](integer_pilot_20261223.md#why-an-exact-zero-exists).
  The fixed infinite series has zero derivative in the core variables.
  The displacement is below 6 × 10⁻²⁷⁶ and Lipschitz bound below
  5 × 10⁻⁸⁴ in the radius 10⁻¹⁶⁰ box. For the specified series the
  simultaneous zero exists and is unique within that box. This need
  not be the same zero for different admissible remainders.

The first independent review passed with a separate tail decomposition
and a largest explicit spin of 9599. At 455 digits the referee could
not certify the inverse. The 610-digit run gave displacement below
5.59 × 10⁻²⁷⁶ and Lipschitz bound below 1.40 × 10⁻⁸¹. After the first
run the lead corrected a domain mismatch in the tail helper. The first
term had used 1/18 while the accepted input range extended down to
0.055555. The initial inputs were all ≥1/18. Both the first term and
decay rate now use 0.055555. The original packet passed again.

**Reserved diagnostic.** At b=1/16 the ratio of Z(b,b) to Z(1/b,1/b)/b
lies in (2.48,2.49) × 10⁻⁵⁸. The added series supplies only about
3.58 × 10⁻¹²² of the target. The required ratio is one. This probe
was opened after the packet was committed and is now exposed.

## E9. A direct obstruction to retaining this core

For a signed spin J let P_J(b)=Σ n exp(−pbt) over its non-vacuum
primaries. A(b) sums these weights over all spins. Put

    V(x,b)=exp(pab)[1−2 exp(−pb) cos(px)+exp(−2pb)].

The reduced trace transforms under S with prefactor 1/√s where
s=b²+x², image position −x/s and height y=b/s. Project on J by
integrating against exp(−ipJx) over [−1/2,1/2]. The resulting P_J
is given by the Fourier integral of V(−x/s,y)/√s, minus the direct
vacuum coefficient, plus an unknown transformed primary remainder.
For |J|=0,1,2 the direct coefficients respectively are

    exp(pab) times (1+exp(−2pb), −exp(−pb), 0).

No parity symmetry is needed. The vacuum is even in x. Bound the
remaining complex integral by absolute values before integration.
The derivative at b=1 of the diagonal trace times √b vanishes.
Convergence at smaller positive heights permits differentiation.
Since each primary contributes a factor 1/2−pt≤1/2−pg,

    A(1) ≤ D = V(0,1)[1/2+pa+2p/(exp(p)−1)]/(pg−1/2).

Set L=b+1/(4b)≥1. As y≥1/L, S and positivity give

    A(1/L) ≤ M=L[V(0,L)+D exp(−pg(L−1))]−V(0,1/L).
    Error ≤ M ∫ exp[−pg(y−1/L)] / √s dx.

These formulas cover the entire spectrum. The lead used 4096 real
interval panels over [0,1/2] and reflected them. The E9 referee split
the error at |x|=√(b(1−b)) and used both 8192 interval boxes and
validated complex quadrature for the vacuum. First verdict was pass.

| Signed J | Necessary P_J(4/5) in units of 10¹⁷ | E8 value in those units | Required count in [8,15) |
|---|---:|---:|---:|
| 0 | (2.2,2.4) | 4.29224 | >10²² |
| +1 and −1 separately | (1.8,2.0) | 2.56408 | >10²² |
| +2 and −2 separately | (1.1,1.3) | 0.000153 | >10²² |

The counts follow by taking b=4/5 and c=3/4. For Δ≥15 the summand
at b is at most exp[−p(b−c)(15−a)] times the one at c. Subtract this
multiple of the upper bound at c from the lower bound at b, then
multiply by exp(pbg). Each retained primary contributes at most one.
Equality at 15 is removed. The first two rows already exceed their
allowed upper limits throughout the E8 box. Even replacing its high-spin
series arbitrarily cannot fix this while retaining all those low states.

## E10. When must the first low-spin states occur?

Fix b₀=17/40, step h=1/40 and Y=exp(−pht). At b₀+ih, P_J gives
the ith moment of Y with positive weights n exp(−pb₀t). For a real
polynomial q, the ratio of the weighted sums of Y q² and q² is at
most the largest Y if the denominator is positive. A lower bound
ρ on this ratio therefore forces a first dimension at most
a−log(ρ)/(ph). Local finiteness makes the minimum attained.

A floating-point generalized eigenvalue search proposed polynomials on
the registered temperature grid. Verification only uses the stored
[integer coefficients](../data/derived/einstein/moments.json), ascending
powers. For each signed spin, expand q² exactly and use the E9
enclosures on 14 consecutive moments. The denominator is positive in
each case. Arb complex integration encloses the vacuum and integrated
error. A fresh referee used independent vacuum terms and a monotone
8192-piece bound for the error. The latter also checked a coarser
constant bound which failed to reach the claimed cutoffs.

| Signed spin | Lead upper bound, rounded up | Referee upper bound, rounded up | Retained strict bound |
|---|---:|---:|---:|
| 0 | 12.27750 | 12.27763 | <12.28 |
| ±1 each | 12.40768 | 12.40783 | <12.41 |
| ±2 each | 12.81432 | 12.81454 | <12.82 |

First referee verdict was pass. The preregistered target below 12
was missed for all three. This result is about each signed spin,
whereas the earlier thermal ceiling below 8.087719 concerns the first
primary at any spin. It does not improve that ceiling. Compare
[Collier, Lin and Yin](https://arxiv.org/pdf/1608.06241) on scalar
and spin-sensitive bounds and [Pal, Qiao and van Rees](https://arxiv.org/pdf/2505.02897#page=23)
on fixed-spin asymptotics. The calculations here are conditional
finite-temperature constraints. We have no claim of optimality or
priority. Reviews used independent scripts and a common arithmetic
library. None constitutes external review.

## Reproduction

Use the previous pinned Python 3.14 environment with python-flint 0.9.0.
Run from the repository root, with assertions enabled. Follow the live
quota protocol throughout. For search reproduction also use the pinned
NumPy and SciPy versions. Search output can vary by build.

```sh
python scripts/research_quota_guard.py
python scripts/einstein_infinite.py
python scripts/einstein_infinite_check.py
python scripts/einstein_infinite_referee.py
python scripts/einstein_infinite_probe.py
python scripts/einstein_low_spin.py
python scripts/einstein_low_referee.py
python scripts/einstein_moments.py
python scripts/einstein_moments_referee.py
python tests/test_einstein_feedback.py -v
work=$(mktemp -d)
python scripts/einstein_infinite_check.py --search "$work/series.json"
python scripts/einstein_infinite_check.py "$work/series.json"
python scripts/einstein_moments.py --search "$work/moments.json"
```
