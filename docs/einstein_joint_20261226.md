# Two temperatures expose false high-spin completions

E95–96 · 26 December 2026 · [Project Einstein](project_einstein.md)

**Conditional exclusion.** Starting with the integer high-spin
baseline below, changes of bounded mean square total variation per
spin cannot produce a full spectrum. This includes arbitrary energies
for a bounded number of additions, removals or moves per spin counted
with multiplicity. Finitely many spins may be rebuilt from scratch.
[E97](einstein_variation_20261226.md) gives a stronger local version.

The baseline has positive integer multiplicities on the required
support at every |J|≥23. The altered example passes the E70
rational-angle limit and all the qualitative E94 power properties
but fails a specific comparison between two temperatures. Neither
construction is offered as a full modular invariant. A large change
on a few levels can be expensive in this metric. The result leaves
open alternatives that reorganize a growing number of copies.

## Required joint law

Keep the [E94](einstein_horocycle_20261226.md) hypotheses, p=2π,
t=Δ−21/4 and the even real discrepancy B=F_even−M−6Θ. Write
b_j(y) for its signed-spin coefficient including √y. Both signs
are counted. The [new E94 review](einstein_horocycle_application_20261226.txt)
checked the analytic-vector argument, analytic density, uniformity
and K>21 energy cutoff given the cited bounds.

Put w(g)=B(gi)−mean(B) on the probability modular frame space.
For any h>0 and s real, the two-height limit is

    lim_{y↓0} Σ_{j≠0} b_j(y)b_j(hy) exp(ipjys) = C(d),
    cosh d = (1+h²+s²)/(2h),     C(d)=⟨R(a(exp d))w,w⟩.

Use the E94 equidistribution argument on the product of the
two tests, the second translated by n(s)a(h). The angular means
tend to the same Haar mean. A right rotation fixes w, so a
double rotation reduces the displacement to its hyperbolic
length d. Any fixed number of nonzero modes is negligible by
E94 at either height. The entire comparison therefore uses
only high spins. These are real thermal parameters, without
an imaginary-time continuation of the unknown spectrum.

## E95 · A positive integer sector

At j≥23 per sign take the [E69](einstein_cusp_20261226.md)
Gauss–Legendre nodes of the full continued M, in increasing
t=j+2s², and also include the exact 6Θ contributions. Only
the quadrature weights m_k are rounded. Use their E69 positivity
margin and the uniform bound on the sum of absolute **thermal
quadrature errors** over these spins. The following is an
existence rule on exact real weights. Deciding equality of a
general continued weight with an integer is not required for
the proof. The implementation illustrates the rule on rationals.

At node k let M_k=Σ_{i≤k}m_i. Choose integer prefix N_k.
The discrepancy D(t)=N_k−M_k holds up to the next node and
is zero before the first. Put A(t)=∫_j^t D. At each node choose

    N_k = floor(M_k) if A(t_k)≥0, and ceil(M_k) otherwise.

The present area is known before choosing the next slope.
Then |D|<1, the change in each node weight is less than two,
and A always moves towards zero until it crosses. Its absolute
value is at most the largest intervening node gap so far.
Each unit s panel contains nodes, so adjacent s values differ
by at most two. Consequently |A(t)|≤C(1+√(t−j)), also for
an incomplete final spacing. All multiplicities stay positive
and remain so after one additional change of either sign.
Thermal convergence follows from E69 and polynomial node
counts per panel. The first possible t is ≥j, and finite
energy intervals contain finitely many copies.

Two integrations by parts bound the unscaled thermal rounding
error at j by

    (py)² ∫_j^∞ |A(t)| exp(−pyt)dt ≤ C' √y exp(−pyj),  0<y≤1.

Boundary terms vanish by the polynomial bounds. After multiplying
by √y the error has ℓ² norm O(√y) and ℓ¹ norm O(1) over j.
E69 gives O(√y) for both norms of the quadrature part after that
factor. This integer baseline alone fails E71. It differs from
the earlier joint rounding of [E62](einstein_delay_20261226.md),
whose prefix estimate alone did not settle the power test.

### A sharper control with a nonzero power limit

At the first node of each j add σ_j copies per sign, where σ_j
is the j-th Rudin–Shapiro sign starting at index zero. These
signs have uniformly O(√N) trigonometric prefix sums. Indeed
start with P=Q=1 and at size m replace by P+z^m Q and P−z^m Q.
On the unit circle the sum of squares doubles. Aligned dyadic
blocks are signed copies of a P or Q, so geometric summation
of a binary prefix proves the bound. The first node is within
two of j. Replacing it by j in the difference costs O(√y)
in ℓ¹ after scaling, since |1−exp(−2py)|≤2py. Thus

    b_j(y) = √y σ_|j| exp(−py|j|) + o_{ℓ²}(1),   |j|≥23.

The trigonometric prefix bound and partial summation keep
the scaled template sum bounded uniformly in angle even on
an arbitrary spin interval. The ℓ¹ errors are bounded too.
Hence the extra √y in E70 removes these changes, leaving
the required 6Θ limit on the high sector. This concerns E70's
high projections, with the omitted 22 low spins suppressed.
By Riemann summation the limiting power has density
exp(−2p|ξ|), finite and analytic positive on both half-lines.
Thus the E94 qualitative conclusions alone miss this defect.

The two-height limit of the template, however, equals

    2√h (1+h) / [p ((1+h)²+s²)].

At (h,s)=(4,0) and (1,3/2) the distance is identical. The
difference is 4/(25p)>0.02546. No change on bounded spins can
repair this. The [checker](../scripts/einstein_two_heights.py) uses
closed geometric sums for the template starting at 23 and the
E94 tail bounds for the genuine modular lattice difference
Θ₂−Θ₁ with the instantaneous angular means removed. Here y=1/n².

| n | Template defect | Lattice defect |
|---|---:|---:|
| 16 | .00388257 | .00003314 |
| 32 | .00012824 | .00001134 |
| 64 | .01589442 | .00000508 |
| 128 | .02281137 | −.00000381 |

The small template defect at 32 is misleading. These finite
numbers concern the displayed template, not a numerical
enumeration of infinitely many rounded CLM weights. The analytic
error argument transfers the limit.

## E96 · The entire bounded repair class

Suppose for j>0 the discrepancy admits

    b_j(y) = √y ∫ exp(−pyjλ) dμ_j(λ) + r_j(y),
    λ≥1,    Σ_{j≤X} ‖μ_j‖²_TV = O(X),     ‖r(y)‖₂ → 0.

Here TV counts the absolute masses in a finite signed measure.
Locations and signs may depend arbitrarily on j. Moving one copy
costs at most two. An unknown finite set of spins can be dropped
by E94. For the E95 baseline, differences of discrete populations
are pushed forward under λ=t/j and averaged across the two signs.
The unrounded quadrature and integrated rounding errors are
absorbed by r. This decomposition concerns **the change to
a baseline**. The entire continuum discrepancy at a fixed spin
need not itself have finite variation.

### A limit forced by bounded repairs

Take s=0 in the joint law. For each fixed h≥1 the sum of the
products on positive spins tends to C(log h)/2. The explicit
part above has bounded ℓ² norm by partial summation, since
y Σ ‖μ_j‖² exp(−2pyj)=O(1). Drop the residual by Cauchy–Schwarz.
Then √h C(log h)/2 must have a finite limit as h→∞.

Here is the key compactness step, with
[isolated proof and escape control](einstein_log_average_referee_20261226.txt).
Take the logarithmic average over 1/N≤y≤1 of the explicit product
sum multiplied by √h. Integrate the exponentials first. This
gives, up to o(1) at fixed h,

    ∫ h/[p(λ+hη)] dρ_N(λ,η),
    ρ_N = (1/log N) Σ_{j≤N} (μ_j ⊗ μ_j)/j.

For j≤N the missing lower interval costs O(1/log N) by the
prefix bound. The upper tail costs that much by exponential
decay and the same bound. For j>N, summing on dyadic blocks
above N gives O(1/log N) using exp(−pj/N). The measures have
bounded variation and a common weak subsequential limit ρ on
[1,∞]². The kernel extends continuously by zero on the infinite
faces for each h. Thus the displayed integral against ρ equals
√h C(log h)/2 for every h. Now send h→∞ by domination by 1/p,
keeping both infinite faces zero. This proves the finite limit.

### A forbidden limit for a full spectrum

By right rotation invariance the Haar coefficient C(d) is the
inner product with the radius-d circular mean. The spectral
measure σ of the centered B for Δ_H=1/4+r² is finite positive.
It gives C(d)=∫φ_r(d) dσ(r), where

    φ_r(d)=(√2/π)∫₀ᵈ cos(rt) / √(cosh d−cosh t) dt.

For the [spherical formula and circular mean see Golubev, §§2–3](https://arxiv.org/pdf/1908.11613#page=6).
Equivalently, averaging in geodesic polar coordinates gives
the radial equation φ″+coth(d)φ′+(1/4+r²)φ=0 with regular
value one at zero. Apply the spectral theorem first on bounded
spectral intervals and then use contraction of circle averages.
[E73](einstein_radius_20261226.md) forces nonzero discrete
cuspidal projections in B, including some real frequency a>0.
The centering does not touch them. Here a denotes frequency
only. This is where the gapped trace, beyond mere invariance,
enters the contradiction.

The [second isolated proof](einstein_atom_referee_20261226.txt)
handles both a continuous background and arbitrary accumulation
near r=0. On the real spectrum put W(t)=∫ cos(rt)dσ(r),
K(u)=(1−exp(−u))^(−1/2) for u>0. The scaled coefficient
F(d)=exp(d/2) C(d) equals

    (2/π) ∫₀ᵈ K(d−t) K(d+t) W(t) dt.

K−1 is integrable. Dropping K(d+t) costs an integrable
function of d by the endpoint square-root bounds at zero and
exponential decay at infinity. The real contribution is O(1+d).
Any positive complementary mass r=iκ, κ>0, would already
force exponential growth by restricting to κ bounded away
from zero. Otherwise form the Abel average

    lim_{s↓0} s ∫₀^∞ exp(−(s+ia)d) F(d) dd
        = σ({a}) Γ(ia) Γ(1/2) / [π Γ(ia+1/2)] ≠ 0.

Indeed the convolution transform of K is the beta integral,
continued to ia by subtracting one before taking the boundary
value. The cosine transform with the extra factor s selects
half the atom by bounded convergence. An integrable error
vanishes in this average. A finite limit of F would give zero
at every nonzero a. This contradicts the repair implication.

These arguments make no claim against E62's joint rounding
unless the required repair representation can be proved there.
An unbounded budget is necessary in the indicated class. It
does not guarantee success.
