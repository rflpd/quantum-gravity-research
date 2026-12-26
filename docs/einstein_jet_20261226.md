# A finite integer hierarchy and a failed continuation at order 23

26 December 2026 · [Project Einstein](project_einstein.md) · E51

**Decision.** The first milestone is equivalent to feasibility at
arbitrarily high orders of an explicit sequence of finite integer
linear problems. Only derivatives at the self-dual point are needed.
The two [E49](einstein_orbit_20261226.md) examples give nested paths
through order 22. Neither has a descendant at order 23, even if one
returns to its first node. Allowing a much larger change in the low
levels and replacing the entire spectrum above Δ=15 still fails.
This rules out neighborhoods of two examples. Feasibility for all
orders remains open.

## Which spectrum and which tests?

Take the [frozen milestone](project_einstein.md#milestone-1--frozen-comparison)
with cL=cR=64, ordinary Virasoro characters, one vacuum and no extra
currents. Put a=21/4, p=2π, t=Δ−a≥max(11/4,|J|) for primaries and
u,v=(t±J)/2. Spins are signed integers. Repeated states add with
positive integer counts. Include vacuum terms (Δ,J,count) equal to
(0,0,1),(1,±1,−1) per sign and (2,0,1). Set

    Z(l,r) = Σ count exp[−p(lu+rv)]
    F(z,w) = exp(−pa) Z((1+z)/(1−z),(1+w)/(1−w)) / √((1−z)(1−w)).

The sum includes the vacuum. S is F(z,w)=F(−z,−w), with branches
positive at the origin. T follows from the spins. A single copy gives
the coefficient of zⁱwʲ

    exp(−pΔ) Lᵢ^(−1/2)(2pu) Lⱼ^(−1/2)(2pv).

These are standard derivative tests. See the [Laguerre derivation](einstein_first_20261225.md)
and, for background on finite spinless truncations, [Afkhami-Jeddi,
Hartman and Tajdini](https://arxiv.org/abs/1903.06272). No claim of
priority for the method or convergence argument.

## Why increasingly accurate finite witnesses suffice

Suppose finite spectra satisfy every odd total degree d≤N with
coefficient error ≤(5/4)2^−N for an unbounded sequence of N. They
need neither nested support nor a uniform thermal assumption.

On the diagonal set x=2pt. Write μ for the positive primary measure
weighted by exp(−pΔ), keeping J as an additional coordinate. The
degree k diagonal test integrates the ordinary Laguerre polynomial
Lₖ(x), plus a fixed signed vacuum term Vₖ. Its error is at most
(k+1)(5/4)2^−N for odd k≤N by summing the mixed coefficients.
Since L₁=1−x and x≥11π, μ has uniformly bounded mass M.

For odd k the roots of Lₖ lie in [0,4k]. Indeed its monic recurrence
is the determinant recurrence of the symmetric tridiagonal matrix
with diagonal 2i+1 (i=0,…,k−1) and off-diagonal i+1 between i and
i+1. The row intervals lie in [0,4k]. Factoring Lₖ shows that

    −Lₖ(x) ≥ (x/2)^k / k!       for x≥8k,
    |Lₖ(x)| ≤ (8k)^k / k!       for 0≤x≤8k.

Thus the k-th moment is at most

    M(8k)^k + 2^k k! ( |Vₖ| + (k+1)(5/4)2^−N + M(8k)^k/k! ).

Here |Vₖ|≤4(4k+21π)^k/k!. Using k!≥(k/e)^k gives A B^k k!
with constants independent of N≥k. Even moments use the next odd
moment, increasing B as necessary. Each fixed bound holds eventually.

On any compact energy interval the unweighted population is uniformly
bounded by the mass estimate. Use the [E4 subsequence argument](einstein_threshold_20261223.md#a-route-from-finite-witnesses-to-infinite-spectra)
on the closed support with integer spins. Collisions add counts.
Higher moments bound the tail of each fixed coefficient polynomial
of degree d by a constant times 1/X on x>X, since |J|≤t. This
passes every odd equation to the locally finite integer limit.
Escaping atoms can spoil a hotter trace of a finite witness. No
convergence of those hotter traces was assumed.

The limiting factorial moment bounds and the positive exponential
series give ∫exp(εx)dμ finite for small ε>0. Both chiral energies
are nonnegative, giving an analytic neighborhood of (1,1).
The odd equations give S there. To extend thermal convergence let
P(s) be the diagonal primary trace without the constant normalization
and V(s) the diagonal vacuum. If the real abscissa b of convergence
were positive it would satisfy b<1. The germ identity

    P(s) = Z(1/s,1/s)/s − V(s)

extends along the real interval b<s≤1 and analytically through b,
since 1/b>1. Around a real center h just above b the continued
series in h−s then converges past b. Its coefficients are positive
Laplace moments. Summing nonnegative terms at some real 0<s<b
would give a finite P(s), a contradiction. Therefore thermal
convergence holds for every positive s. Domination by the diagonal
sum at the smaller real part gives normal convergence on compact
subsets of the two right half-planes. Analyticity extends S to the
whole domain. This proves sufficiency. In the other direction one
can truncate a full spectrum at each fixed order. Quantitative
bounds follow below.

## A finite integer problem with explicit rounding

At order N≥1 use these parameters, all referring to shifted energy t.

    K = 70+2N,    s = ceil(√K),    G = 2^(3N+58),
    C = 2^(44s),  D = C 2^(N+3).

Choose nonnegative integer counts on t=i/G≤K and all signed spins
allowed by support. Bound the total by C. Round each single-copy
coefficient times D to an integer within one unit, separately for
the four vacuum terms. Fix any such choices before solving. Require
the absolute integer residual ≤D/2^N in every odd row through N.
[Column generator](../scripts/einstein_hierarchy.py) increases Arb
precision until that strict one-unit test succeeds. An exact tie
for nearest integer is harmless. The total rounding error divided
by D is ≤(C+4)/D < 2^−N/4. Thus feasible nodes imply the previous
coefficient bound. This is finite in principle. At order 23 the
mesh denominator is already 2^127. Enumeration is impractical.

For necessity, take a full spectrum, drop t>K and round t up to
the mesh. This respects both support equalities. By [E4](einstein_threshold_20261223.md)
the primary diagonal trace at 0<b≤1/2 is at most

    B(b)=V(1/b) / [ b (1−exp(−p(1/b−b)11/4)/b) ].

With b=2/s the count through K is ≤B(b) exp(pbK)≤s exp[(πa+4π)s]
< C. The denominator correction inside parentheses exceeds 1/2
for s≥9 by monotonicity, and πa+4π+log(s)/s < 44 log 2.

On |z|=|w|=1/3 the chiral real parts are at least 1/2, their moduli
at most 2, and the prefactor excluding exp(−pa) is bounded by 3/2.
A t derivative costs at most 2p. Applying Cauchy's coefficient
bound gives, in units of 2^−N and with H=(3/2)6^N exp(−pa),

    tail ≤ H B(1/4) exp(−pK/4),
    motion ≤ H B(1/2) 2p/G.

At N=1 these are below 0.000027 and 0.021 respectively. Each further
step multiplies them by 6 exp(−π) and 3/4 respectively. With rounding
they fit the integer threshold. This proves both directions, even
with independently chosen valid roundings. The necessary witnesses
also form a path. Project a child by rounding t up to the coarser
mesh and deleting entries above the earlier cutoff. Integer K lies
on both meshes, so projection commutes with truncation and rounding.

## A robust obstruction to the next degree

[Exact integer replay](../scripts/einstein_path.py) uses the two
E49 decimal centers, including the fixed group and four towers at
Δ=|J|+10,…,|J|+13, with empty additional exterior. Use the truncation
and rounding just described. Every edge projects to its parent.
The largest absolute integer residual divided by the permitted
integer threshold was as follows, with ratios rounded for display.

| First spin | Worst through 22 | At 22 | Direct proposal at 23 |
|---|---:|---:|---:|
| 0 | 1.422 × 10^−10 | 3.770 × 10^−11 | 7.311 × 10^23 |
| ±1 | 1.421 × 10^−10 | 4.230 × 10^−11 | 4.490 × 10^23 |

The failure of the proposed child alone has little force. For each
[certificate](../data/derived/einstein/jet.json), keep only the low
groups with Δ strictly below the specified cut. Each can split
arbitrarily at the same absolute spin. Move each copy in dimension
by at most δ plus the E49 box radius 10^−350 and change the total
group count by relative fraction at most δ. Impose the original
physical support. No other groups below the cut. Allow completely
arbitrary positive populations at and above the cut. The following
lower bounds exclude every such continuation, including within the
order 23 error allowance.

| First spin | Cut | δ | Groups | Weighted lower bound | Maximum order 23 error |
|---|---:|---:|---:|---:|---:|
| 0 | 15 | 0.0005 | 69 | 4.19 × 10^−10 | 2.09 × 10^−15 |
| ±1 | 15 | 0.0005 | 66 | 1.55 × 10^−10 | 3.51 × 10^−15 |
| 0 | 14 | 10^−8 | 55 | 1.47 × 10^−9 | 3.37 × 10^−10 |

The spin-one search at 14 was inconclusive. Each order-one cell
has width 2^−61 and preserves total counts per signed spin. The
order-one truncation includes the entire low region. Thus every
descendant of those root choices still has the required groups,
since entries projecting to one cell can be allocated back to
the original copies in that cell. No omitted group can cross
the cut from above, as each cut in shifted units is on the mesh
and rounding is upward. Hence no admissible order 23 descendant.

### Verification of the linear tests

Use the 78 real coefficients per case in the order m=0,2,…,22,
then n=1,3,…,23−m, multiplying

    Pₘₙ(t,J) = tᵐ Tₘ(J/t) Lₙ^(2m)(4πt).

The polynomial sum is P. Its weighted contributions have the
same normalization exp(−pΔ) as the mixed tests. By the
[E45 differential equation](einstein_first_20261225.md#e45-the-exclusion)
each term is in the span of mixed rows of exactly total degree
d=m+n. For clarity the product Laguerre differential operator has
eigenvalue −d there. In X=p(t+J), Y=p(t−J), the angular part is
the homogeneous real part of (X−Y+2i√(XY))^m divided by (2p)^m.
Its coefficient one-norm is bounded by 4^m/(2p)^m by binomial
expansion. The leading radial factor adds 2^n/n!. The leading
monomial of the mixed row indexed by i,d−i has modulus coefficient
1/(i!(d−i)!). Matching degree d therefore costs at most

    Aₘₙ = 4^m 2^n d! / ((2p)^m n!)

in sum of absolute mixed coefficients. No lower eigenspaces
remain. The final error column bounds (5/4)2^−23 Σ |cₘₙ| Aₘₙ.
Exact modular crossing would give zero.

For 0≤|J|<25, verify P>0 at fixed integer spin on
[max(|J|,cut−a),25] by interval subdivision and positive
coefficients after mapping each interval to the positive half-line.
For t≥25 expand in t−25. Each of the 24 coefficient polynomials
in J²/t² is positive on [0,1] by the same check. This covers
both signs, equality at the cut, and unbounded spin.

For a low group at dimension d put f(x)=P(d−a+x,J) and
h=δ+10^−350. If f'−pf has coefficients bᵢ, subtract from
the center contribution, per original copy,

    exp(−pd) [δ |f(0)| + (1+δ) h exp(ph) Σ |bᵢ| hⁱ].

This is the mean value bound plus independent count variation.
Include the four signed vacuum terms exactly. The result is still
strictly above the permitted error before adding the nonnegative
exterior. No claim that the same first spin with other low groups
is impossible.

### Search history and review

A coefficient triangle bound over all spin ratios failed at 15.
A sampled optimization gave candidate polynomials that failed
between points. These were discarded. The successful LP used
fixed-spin Bernstein coefficients on offsets [0,1],[1,3],[3,6]
from max(|J|,cut−a), then powers about offset 6. Above 25 use
four equal Bernstein intervals for the spin ratio squared. Scale
each column by the absolute radial value including t^m at the
cut. Maximize the vacuum plus center sum under positive exterior
coefficients and box bounds on scaled variables. For cut 15 also
penalize absolute Taylor coefficients of orders 0,1,2 at each low
group with weights 10^−4,10^−4,10^−8 respectively. This proposes
directions only. The saved decimals and interval proofs suffice
without rerunning the optimizer.

One isolated internal reviewer passed the compactness and analytic
continuation argument, without the later finite discretization.
A second passed all three polynomial and perturbation checks using
centered interval evaluation and a separate 64-piece direct sum per
group. The [independent checker](../scripts/einstein_jet_referee.py)
was reformatted, given an extra assertion and replayed. The coefficient
conversion, finite tree and paths are lead checks. No external
validation. No full spectrum, CFT, gravity dual or evidence for nature.

### Replay

Apply AGENTS.md guard and watcher rules. Run from the project root.

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_hierarchy.py
python scripts/einstein_path.py
python scripts/einstein_jet.py
python scripts/einstein_jet_referee.py
python -m unittest tests/test_einstein_{jet,orbit,rank,first}.py
```

Regression controls include an approximately summed momentum and
winding theta series with no Virasoro vacuum, used solely to test
normalization. Another control puts 2^600 copies at t=100. Their
first coefficients are tiny while their hotter trace is large.
