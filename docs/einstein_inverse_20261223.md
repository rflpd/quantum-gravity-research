# E17. Primary counts in an inverse-spin window

Internal conditional result, 23 December 2026. No existence or
priority claim. The [constant checker](../scripts/einstein_inverse.py)
uses ball arithmetic. It checks the numerical inequalities in this
argument and does not replace the analytic proof.

## Statement

Assume the [Project Einstein torus hypotheses](project_einstein.md).
In particular let a=21/4, p=2π, c₀=πa, U=h−a/2, V=hbar−a/2.
Every nonvacuum Virasoro primary has U,V≥0 and U+V≥11/4.
The reduced trace is finite at all positive temperatures, has a
single ordinary Virasoro vacuum and is modular invariant after
restoring its known prefactor. Use natural logarithms.

For each signed spin J separately put j=|J| and D=√(2j/a). For
j≥67,200, count primary **copies** with this exact spin. Put
δ=Δ−j−a. Then

    exp(2c₀D)/(200 D⁴) < N(1/(12j) < δ < 26000/j)
                       ≤ N(0 ≤ δ ≤ 26000/j)
                       < 10¹⁷ exp(2c₀D)/D⁴.

In particular either count has logarithm

    2π√(2aj) − 2 log j + O(1).

The large ratio between constants limits numerical predictions.
Neither count averages over spins. The lower bound excludes states
exactly at the threshold from the count. No assignment of copies
to a single fixed twist offset or a fixed rational dimension lattice
can account for the required states at arbitrarily large j. The
assumption of *no* subthreshold primaries is important.

## 1. Control the modular image before taking moments

Treat J=j>0. For negative spins exchange U,V. Write Z=Z₀+P with

    Z₀(l,r) = exp(c₀(l+r))(1−exp(−pl))(1−exp(−pr)),
    P(l,r)  = Σ N exp[−p(lU+rV)].

As in [E7](einstein_spin_20261223.md), absolute convergence on
compact subsets of the product of right half-planes allows termwise
integration. S gives Z(l,r)=Z(1/l,1/r)/(√l √r) there by analytic
continuation from the physical torus, using roots positive on the
real axes. One can continue first in the real torus angle at fixed
height and then in height. Set d=1/D. Project Z(d−ix,r+ix) against
exp(−ipjx) on |x|≤1/2 and multiply by D exp(−c₀D). The direct
vacuum has no such spin. The result is exactly

    M(r) = D exp(−2c₀D) Σ_{J=j} N exp[−p(d+r)V],

since pdj=c₀D. Throughout take 8≤r≤0.55D, D≥160.

**Dual primaries.** Put L=d+1/(4d), H=r+1/(4r). The reciprocal
temperatures have real parts at least 1/L,1/H. Positivity, U,V≥0
and a second real S transformation give an absolute error at most

    D exp(−c₀D) √(LH/(dr)) [exp(c₀(L+H)) + B],

where P(L,H)≤P(1/2,1/2)≤B. Here
B=2 Z₀(2,2)/(1−2 exp(−p(3/2)11/4)) by S and the gap.
We have L≤0.251D, H≤0.551D, H/r≤1+1/256. The error is at most
2D² exp(−3D) since B≤exp(0.802c₀D) and 0.198c₀>3.

**Dual vacuum.** Extend the integral of the transformed vacuum to
the full real line. On |x|≥1/2 the product of prefactors and null
factors has magnitude at most p²/|x|³ using
|1−exp(−w)|≤|w| for Re w≥0. The real parts of the reciprocal
temperatures are at most 4/D and 1/8. Both tails together contribute
at most 4p²D exp[c₀(4/D+1/8−D)]≤D² exp(−3D). After division by
the right side the comparison decreases for D≥160.

**The full-line integral.** Define for x>0

    α=p√(2a),    β=p√(2a−4),
    k(x)=√(2/x)[cosh(α√x)−cosh(β√x)].

The Laplace integral of k against exp(−pzx) equals
exp(c₀/z)(1−exp(−p/z))/√z for Re z>0 by completing a Gaussian
after substituting √x. Extend k by zero on x≤0. Both thermally
weighted kernels are continuous, bounded and integrable. Their
Fourier product is integrable by the above |x|⁻³ bound. Fourier
inversion of their convolution, reflecting one factor, evaluates
the full-line coefficient at U−V=j. This avoids a formal delta
function or an interchange of an absolutely divergent integral.
Including the normalization gives

    M₀(r)=D exp(−2c₀D) ∫₀^∞ k(j+v) k(v) exp[−p(d+r)v] dv.
    |M(r)−M₀(r)| ≤ 3D² exp(−3D).

## 2. A controlled polynomial test

Let y=exp(−pv), u=1−y, n=floor(D/10). Thus n≥16 and
D/11<n≤D/10. Use the positive measures giving M(8), M₀(8)
on 0≤u≤1. For the first use v=V in each term of the sum.
Their kth moments in y are M(8+k), M₀(8+k). Write ρ(u)du for
the latter reference measure. Its density is

    ρ(u) = D exp(−2c₀D) k(j+v) k(v) y^(7+d) / p.

Two uniform bounds suffice.

* Everywhere, ρ(u)≤400√u. Indeed α√j=2c₀D and concavity gives
  α√(j+v)≤2c₀D+pdv. The scaled first kernel is at most
  (2/√a) exp(pdv). Also k(v)≤300√v exp(21√v) by the cosh
  series. Use v≤u/(py) and maximize 21√v−(13/2)pv to obtain
  the coefficient 300 exp(441/(26p))/p^(3/2)<284.
* For u≤1/(4n²), ρ(u)≥√u. Here y≥1023/1024, v≤1 and
  exp[−(α−β)√j]<1/4. Hence the first scaled kernel is at least
  D√(2/(j+1))/4>1/5. The first nonzero series term gives
  k(v)≥100√v. Finally v≥u/p and 20 y⁸/p^(3/2)>1.

Use the normalized Fejér polynomial, with θ=2 arcsin √u,

    K_s = [sin(sθ/2)/(s sin(θ/2))]²
        = 1/s + (2/s) Σ_{k=1}^{s−1} (1−k/s) T_k(2y−1).

It has value 1 at u=0 and lies between 0 and min(1,1/(s²u)).
The sum of absolute coefficients in powers of y is at most 7^s.
Indeed the Chebyshev recurrence increases this norm by at most six
times the previous norm plus the preceding one, starting from 1,3.
The Fejér combination has positive coefficients summing to one.

Use the two polynomials

    W=(u−ε/n²)(b/n²−u) K_n⁵,     ε=1/1000, b=128,
    Q=K_m²,                       m=max(1,floor(n/20)).

Their degrees are ≤5n−3, so 8+k≤5+5n≤0.55D. Both coefficient
norms are ≤6·7^(5n)≤6 exp(D), including the two linear factors
of W. The absolute error in either integral is therefore bounded by
18D² exp(−2D)<0.01 n⁻⁷. For the last inequality bound n by D,
differentiate D⁹ exp(−2D), and check the left endpoint. The number
of sampled moments grows with spin. The error estimate includes that
growth before taking any limit.

## 3. Lower count

The positive part of W is confined to ε/n²<u<b/n². In that
interval u/p≤v≤2u/p and δ=2v. Since j=aD²/2,

    jδ > 100 ε a/p > 1/12,     jδ < 2b·121a/p < 26000.

For 0.01≤n²u≤1/4, nθ/2≤π/4. Monotonicity of sinc on this
interval gives K_n⁵≥(2√2/π)¹⁰>1/4, and u−ε/n²≥0.9u.
Integrating the positive part over just this interval gives at
least the following coefficient times n⁻⁷ from ρ≥√u:

    (0.9/4)(b−1/4)(2/5)[(1/4)^(5/2)−(0.01)^(5/2)] > 0.359.

For u≤ε/n² bound |W| by εb/n⁴. For u≥b/n² use the bound
u²/(n²u)⁵. Integrating against 400√u, extending the latter
integral to infinity, gives total negative magnitude at most

    [400 ε b (2/3) ε^(3/2) + (800/3) b^(−3/2)] n⁻⁷ < 0.186 n⁻⁷.

After the moment error the physical integral exceeds 0.1 n⁻⁷.
Every positive summand has W≤b²/n⁴ and Boltzmann factor ≤1.
The count is therefore greater than
0.1 exp(2c₀D)/(D b² n³), which proves the lower bound.
This argument remains valid if there are also states with δ=0.

## 4. Upper count

When 0≤δ≤26000/j we have u≤π·26000/j<312/n². If m>1 then
m√u≤√312/20<1, so m arcsin √u≤π/2. Consequently
Q≥(2/π)⁴, which also holds at m=1. On the whole counted interval
the weight y^(8+d) Q is at least

    w₀=exp(−9π·26000/67200)(2/π)⁴ > 2.91 × 10⁻⁶.

The reference integral of Q is at most 400(2/3+2)/m³ by splitting
at u=1/m², using Q≤1 below and Q≤m⁻⁴u⁻² above. The error costs
less than 1/m³. Since m≥n/40>D/440 the physical count is bounded by

    [(400(2/3+2)+1)440³/w₀] exp(2c₀D)/D⁴.

The coefficient is below 3.13 × 10¹⁶. This proves the stated looser
upper bound, including atoms at both endpoints.

## 5. Fixed-charge extension and nonvacuity

Let the common chiral central charge be any fixed c>25. Put
a=(c−1)/12>2 and retain the vacuum, U,V≥0, spin, convergence and
modular hypotheses. The extra dimension floor Δ≥8 is now dropped.
Use the same D, c₀, n and m as functions of a and j. For each sign,

    N(a/(64j) < δ < 5000a/j) = Θ_a(exp(2c₀D)/D⁴),    j→∞.

Here the comparison constants can depend on a and the onset can
depend on the particular spectrum. The limit is at fixed charge.

For large D, replace B by the finite P(1,1) since L,H≥1.
The normalized absolute moment error is bounded by a constant times
D² exp(−0.198c₀D) plus a constant times D exp(−c₀D). Even after
multiplication by 6·7^(5n) the result decreases exponentially since
0.198·2π>(log 7)/2. Keep the α,β definitions with the new a.
The concavity estimate and the cosh series still give
ρ(u)≤C(a)√u since exp(α√v−(13/2)pv) is bounded at fixed a.

For fixed s>0 take u=s/n². Then v tends to zero with v/u→1/p.
The first scaled kernel D exp(−2c₀D) k(j+v) tends to 1/√a by
the leading exponential in the first cosh. The second kernel has
k(v)/√v→√2(α²−β²)/2=2√2 p². Thus ρ(u)/√u tends to
2√(2p)/√a. Multiplying the W integral by n⁷ and changing variables
to s, we obtain the limit

    (2√(2p)/√a) ∫₀^∞ (s−ε)(b−s) √s [sin(√s)/√s]¹⁰ ds.

Indeed the power of the Fejér factor converges pointwise to the
displayed power of sinc. Extend the integrand by zero for s>n².
An integrable majorant is C(a)(s+ε)(b+s)√s min(1,s⁻⁵).
The integral is strictly positive. On [0.01,0.25] the lower
estimate of section 3 gives more than 0.359. The two possible
negative contributions are bounded by the same estimates as there
with 400 replaced by 1. Hence the physical integral exceeds a
positive constant depending on a times n⁻⁷ for all sufficiently
large j.

On the positive support of W we have jδ/a>100ε/p>1/64
and jδ/a<2b·121/p<5000. The lower count now follows as before.
For the upper count use u≤π·5000a/j=10000π/D² and m≤D/200
when m>1. Then m²u<1 and the thermal factor tends uniformly
to 1 on this window. The previous majorant argument with C(a)
gives the asserted order. This needs neither a uniform large-c
limit nor a universal bound on the finite trace.

[Chang, Liu and Ma, Definition 2.1 and Theorem 2.2](https://arxiv.org/pdf/2609.39930#page=8)
state the existence of spectra with these properties for sufficiently
large fixed central charge. Taking their theorem as input, the
extension has applications even if c=64 ultimately fails. This uses
their existence result only for that application. We have not
reproved their construction or certified its onset.

## 6. Implications and limits

* The leading exponential matches the large-spin vacuum estimate.
  The −2 log j correction here is for the count of Virasoro primary
  copies in a specified moving window. It is different from the
  entropy of a smoothed trace including descendants. We have no
  exact leading coefficient or statistical model of level spacings.
* For c=64 and j≥312000 the entire open window has twist below
  16/3, the classical BTZ horizon threshold. Its states still meet
  the shifted bound 21/4. Assigning a classical spinning black hole
  to each primary would be unjustified. The bound concerns a torus
  trace, without bulk dynamics or a four-dimensional observation.
* At positive j the E8 tail has δ=2/√j. For j>169000000 this
  exceeds 26000/j. No adjustment of those multiplicities alone
  can put states in the required window. A common denominator q
  for all sufficiently high dimensions is also impossible at c=64,
  since a positive δ would be at least 1/(4q). This says nothing
  against integer multiplicities with unrestricted real dimensions.

## 7. Comparison and review

This is a two-sided **order bound** for particular wide-ratio
windows of scale 1/j. It does not give an asymptotic equivalent,
a local density at every point or a bound for arbitrary subwindows.
It uses the maximal twist gap throughout, especially when a dual
primary is bounded by dropping its phases and decreasing both real
temperatures. A single subthreshold primary can defeat that step.
The Fejér test treats the threshold as an endpoint. An interior
point would not enjoy the same concentration.

* [Pal and Qiao, Theorem 2.1 and Corollary 2.3](https://arxiv.org/pdf/2307.02587#page=11)
  obtain fixed-spin control with a positive twist gap, in particular
  at edge width of order log(j)/√j. Their weighted upper bound
  already limits counts in a smaller interval by positivity.
  Taking the inverse temperature proportional to √j in their allowed
  range gives an upper scale j^(−5/4) times the same exponential.
* [Pal, Qiao and van Rees, Theorem 4.4 and Corollary 4.6](https://arxiv.org/pdf/2505.02897#page=23)
  obtain detailed smooth and interval asymptotics, including widths
  j^(−γ) for γ<1/4. [Dey, equation 1.8](https://arxiv.org/pdf/2612.04290#page=7)
  treats symmetry sectors with further gap assumptions. Those
  statements do not directly give a lower count in our window.
* [Chang, Liu and Ma, Appendix D.7](https://arxiv.org/pdf/2609.39930#page=77)
  distinguish the signed spectrum at finite stages of a construction
  from its positive limit in exponentially narrow intervals. Our
  polynomial probe does not resolve the exponentially narrow scale.

Two bounded literature searches did not locate a matching lower
bound or the same two-sided order at this resolution. Priority,
including possible corollaries of other results, remains open.

**Internal review.** Three separate first verdicts were conditional
passes. The [lower-bound referee](einstein_inverse_referee.md)
used Plancherel and obtained a larger constant. A second referee
rederived the upper bound using the narrower temperature range
required by Q, a split at pv=1/m² and a comparison constant below
3 × 10¹⁶. Retain the more conservative common constants. Both
received the hypotheses and suggested filter, without the author's
proof or numbers for intermediate bounds. A third referee read
the argument to challenge the extension and checked the uniform
integrable majorant, positive limiting integral and the charge
dependence of the onset. All are internal model-assisted checks.
External mathematical review remains outstanding.

At j=67200 the [calibration](../scripts/einstein_inverse_check.py)
independently integrates the angular and spectral forms of M₀
including the infinite tails. At r=8 and 85 the enclosures overlap
near 0.659774340608419 and 0.004095335708770, respectively. These
checks test the factors of two and the energy shift. They do not
establish the uniform theorem by sampling. For the angular integral
set x=w/D^(3/2), as in E7, and keep the exact null factors. From
3 to √D bound the Gaussian by exp(−c₀w²/2) with amplitude
4 exp(c₀/r)/√r. Beyond that point use exp(−c₀D/2) on the remaining
finite arc and the section 1 estimate on the rays. For v≥4 in
the spectral integral use 300v exp[−(pr−10.5)v].

### Replay

Use the pinned Python environment and the live allowance protocol
in AGENTS.md. The analytic inputs and proof are all above.

```sh
python scripts/research_quota_guard.py
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_inverse.py
python scripts/einstein_inverse_check.py
python tests/test_einstein_inverse.py -v
```
