# A two-sided count near the rotating threshold from spin 161

26 December 2026 · E59 · [Project Einstein](project_einstein.md)

## Conditional theorem

Assume the frozen milestone. Equal left and right central charge
64, ordinary Virasoro characters, one vacuum, no additional currents,
integer signed spins, positive integer nonvacuum primary counts,
local finiteness, thermal convergence at every positive inverse
temperature and full torus S and T invariance. Every nonvacuum
primary has Δ≥8 and Δ−|J|≥21/4.

Put a=21/4, j=|J|, D=√(2j/a) and δ=Δ−j−a. For either sign separately
let N(J) count primary copies with 0≤δ<1/12, including multiplicity.
For **every integer j≥161**,

    0.01 exp(2πaD)/D < N(J) < 7.1 exp(2πaD)/D.

For 161≤j≤947 the lower bound holds even with both endpoints
excluded. At j=161 the displayed lower bound already exceeds
1.99 × 10¹⁰⁹ per sign. The two-sided estimate gives

    log N(J) = 2π√(2aj) − (1/2) log j + O(1).

This is a fixed-width interval. It differs from the narrower
[shrinking window](einstein_inverse_20261223.md) whose logarithmic
correction is different. Our [previous proof](einstein_spin_20261223.md)
gave the same lower formula from 948. The new onset is sufficient.
The same finite filter gives about 0.64 of the target at 160,
which does not establish a physical transition.

For each sign at **every 45≤j≤129** we also find at least two
distinct primary dimensions with 0<δ<1 and three with 1<δ<7/2.
These five are disjoint and cannot be supplied by copies of one
state. [E47](einstein_rank_20261226.md) required four in a broader
interval δ<18.75 at each spin and remains applicable elsewhere.

No existence, uniqueness, priority or observational claim follows.
The powers of the exponential agree with the earlier modular
analysis. We have improved explicit guarantees within this model.

## Measurement and enclosures

Use one orientation with J=j and exchange the chiral variables
for J=−j. With t=Δ−a the primary trace P(l,r) sums
exp(−π[l(t+J)+r(t−J)]) over copies. Let

    V(l,r) = exp(πa(l+r))(1−exp(−2πl))(1−exp(−2πr))
    F = V+P,     F(z,w)=F(1/z,1/w)/(√z √w).

Each square root is analytic and positive on the positive real
axis. Nonnegative t±J bound the trace on compact complex domains
by a convergent diagonal sum. The same holds on the S image.
The [continuation argument](einstein_chiral_referee_20261226.md#normalization-and-continuation)
extends the physical torus identity to these arguments.

Take z=l−ix, w=r+ix and sample x=k/M with representatives
−M/2<k≤M/2. The normalized discrete Fourier coefficient of F at
j is real, and is a sum of positive weights at J≡j modulo M.
The direct vacuum vanishes at these residues since 2≤j≤M−2.
Evaluate its S image using the transformed vacuum. The unknown
primary part costs at most the following amount in each sample.
Let u=min(1,Re(1/z)), v=min(1,Re(1/w)). By positivity and a second S,

    |P(1/z,1/w)| ≤ P(u,v)
        ≤ [V(1/u,1/v)+P(1,1)]/√(uv) − V(u,v).

Use the [self-dual derivative bound](../scripts/einstein_low_spin.py)
on P(1,1), multiply by 1/|√z √w|, and average absolute errors.
Clipping slightly below u,v with directed rounding is conservative.
The transformed vacuum alone need not be periodic. The Nyquist
sample is used once and the real part is taken after projection.

For aliases with spin at least M+j, we have t+J≥2(M+j).
Changing l to l/2 bounds the sum by exp(−πl(M+j)) U(l/2,r).
For spin at most j−M, change r to r/2 for the bound
exp(−πr(M−j)) U(l,r/2). Here U is the [E57 ceiling](einstein_chiral_20261226.md#universal-ceilings).
Both errors are included before estimating the exact spin coefficient.
There is no dimension cutoff or finite support assumption.

For fixed l, r=r₀+kh, k=0,…,2n, denote the enclosed exact spin
coefficients by m_k. They are moments of X=exp(−πhδ) with measure

    Σ N exp(−2πlj−π(l+r₀)δ) at the chosen spin.

| j | M | l | r₀ | h | n |
|---|---:|---:|---:|---:|---:|
| 45–129 | 512 | 7/40 | 1 | 1/14 | 14 |
| 161–399 | 768 | 9/100 | 2 | 1/10 | 24 |
| 400–947 | 1536 | 13/200 | 3 | 1/8 | 18 |

For A<δ<B put b=exp(−πhB), c=exp(−πhA). Form the n by n matrix of
moments of X^(i+k)(X−b)(c−X) for 0≤i,k<n. Each distinct interior
dimension contributes a positive matrix of rank one. Everything
else contributes a negative semidefinite matrix or zero. The
positive index thus lower bounds the number of interior dimensions.
[E47's interval inertia test](../scripts/einstein_rank.py) subtracts
a weighted diagonal error and requires nonzero elimination pivots.
The [lead implementation](../scripts/einstein_twist.py) certified
indices 2 and 3 on the first two intervals and at least one on
0<δ<1/12 for every j from 170 through 947.

## Converting to a count

The stronger count uses fixed polynomials, one per high-spin
parameter block. Use the [stored coefficient lists](../data/derived/einstein/twist-directions.json)
in ascending powers for f, of degree n−1. Set b=exp(−πh/12)
and g(X)=(X−b)(1−X) f(X)². Then

    S = Σ_k [X^k]g m_k
    L ≥ max_{b≤X≤1} X^((l+r₀)/h) g(X)
    N(0<δ<1/12) ≥ exp(2πlj) S / L.

This follows by dropping nonpositive terms and bounding each
remaining copy. All moment errors enter S directly. The lead
encloses L on 256 intervals after substituting X=1−(1−b)u.
The [second calculation](../scripts/einstein_twist_counts.py)
uses 512 subintervals of X=b+(1−b)u, a Taylor bound on f alone,
and the reviewer's alternate estimates on omitted terms.

To propose f we used the weighted diagonal lower matrix above
at j=172 or 947. Solve against powers 0 through n−1 of
1−s(1−b), selecting s=1 and 1/4 respectively, then divide by
the constant coefficient. The proposal procedure has no bearing
on the verification, which uses the saved decimals directly.
The lead ratios to the target 0.01 exp(2πaD)/D were above 1.36
and 20.93 respectively even at the weakest spin in each block.

For the upper bound every counted copy contributes at least
exp(−2πlj−π(l+r₀+2nh)/12) to m_(2n). This includes the shifted
endpoint. For j≥948 the original [uniform certificate](../scripts/einstein_uniform.py)
uses l=1/D. Its scaled lower bound exceeds 0.01218. Its scaled
upper trace at r=10 is below 0.33632, so the same conversion costs
at most another factor exp(π(10+1/19)/12). Combining the calculations
gives these conservative bounds on N(J)D exp(−2πaD).

| Spin magnitude | Lower | Upper |
|---|---:|---:|
| 161–399 | 0.01369 | 7.068 |
| 400–947 | 0.2116 | 5.950 |
| 948 and above | 0.01218 | 4.675 |

## Interpretation and review

With the conditional AdS₃ correspondence the counted twist
Δ−j lies between the shifted primary threshold 21/4 and the
classical rotating threshold 16/3. A spectrum with no primary
below the classical value would contradict the milestone
conditions. This conclusion was already known in the project.
The change is the explicit range and the quantitative control.
A count of primaries in this strip does not identify them as
black holes, establish an entropy mechanism or produce a CFT.
A test of nature would need a separate physical dictionary and
distinct observations.

A [fresh isolated reviewer](einstein_twist_referee_20261226.md)
verified the distinct-dimension results at 45–129 and 170–947.
Their [standalone checker](../scripts/einstein_twist_referee.py)
uses an alternate thermal estimate and alias shifts. Both 384
and 512 bit checks passed with doubled analytic errors. The
stronger multiplicity bounds and the extension to 161–169 are
subsequent lead calculations using both implementations. They
have not had separate blind or external review.

Observe AGENTS.md and run with the bootstrap environment.

    python scripts/einstein_twist.py
    python scripts/einstein_twist_referee.py
    python scripts/einstein_twist_counts.py
    python scripts/einstein_uniform.py
    python -m unittest tests/test_einstein_{strip,prefix,jet,oriented}.py

## Where the held-out signal must come from

After observing the [E58](einstein_strip_20261226.md) shortfall,
we used the same Fourier bounds at l=21/100, r=19/10, M=512.
This is an exploratory lead follow-up. In either orientation let
W_I be the direct primary trace restricted to signed spins in I.
For the total trace P the dual vacuum supplies a lower bound D₀
and the E57 argument supplies an upper bound U. Both are positive.
The projected lower limit divided by U and the upper limit divided
by D₀ enclose W_I/P. The left column below also bounds W_I/U from
below. Intervals overlap and must not be added.

| Signed spin interval | Lower fraction | Upper fraction |
|---|---:|---:|
| 23–82 | 0.98902048 | 0.98902050 |
| 31–99 | 0.99962138 | 0.99962140 |
| 45–74 | 0.88613117 | 0.88613119 |

For the opposite sign exchange the temperatures too. These are
fractions of a temperature-weighted primary trace, not of raw counts.
The E58 integer fit has no spin 23 through 82 in either orientation.
Its outside groups already contribute more than 0.0323 U. Retaining
all of them and adding the required groups would exceed U. Even if
all other copies can change, the outside contribution must shrink
by more than 66% of its present value because 1−0.98902048 is less
than 0.34 times 0.0323. This rules out repair by additions alone.
