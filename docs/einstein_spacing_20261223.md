# Distinct levels and the limits of a leading vacuum estimate

E18 and E19, 23 December 2026. Conditional mathematical results.
See [E20](einstein_farey_20261223.md) for the stronger test that
rejects *both* E19 examples. No conclusion of modular existence.

## E18. Fixed-spin counting with a moving endpoint

Use [E17 notation](einstein_inverse_20261223.md). The common central
charge c>25 is fixed. Set a=(c−1)/12, p=2π, c₀=πa, and use the
ordinary unit Virasoro vacuum. All nonvacuum primary copies have
U=h−a/2≥0, V=hbar−a/2≥0, integer spin J=U−V, positive counts
and finite thermal traces at positive temperatures. Assume full
torus modular invariance. Write j=|J|, D=√(2j/a), δ=Δ−j−a.
Treat the two signs separately, interchanging U,V when necessary.
For positive spin, δ=2V.

For **every** W→0 with jW→∞ the primary count satisfies

    N_j(0<δ<W) ∼ [2p²/(3√2)] exp(2c₀D) W^(3/2)/√j.

Endpoint inclusion does not change this equivalent. The number of
distinct dimensions in the open window is Ω(√(jW)). For example
W=1/√j forces at least a constant times j^(1/4) distinct dimensions.
The constant and asymptotic onset are not a numerical forecast for
moderate j. In a fixed compact interior interval of V>0 the maximal
spacing including boundary gaps is O(1/√j).

### Discrepancy estimate

Let d=1/D, y=exp(−pV), u=1−y=sin²(θ/2), 0≤θ≤π.
Use E17's normalized measure μ on this angle with atom weights
D exp(−2c₀D) N exp(−p(8+d)V). Let ν be its full-line vacuum
comparison, with density in v=V given by

    D exp(−2c₀D) k(j+v) k(v) exp[−p(8+d)v],

where k is the difference of cosh kernels in E17. Lift both measures
evenly to the circle by splitting every mass equally at ±θ, counting
coincident points only with their total weight. The [independent
derivation](einstein_spacing_referee.md) starts at the physical torus,
checks analytic continuation, and recovers the vacuum comparison.
The estimates below give another derivation of localization.

For n=floor(D/10), h=π/n, every interval in [0,b], b≤π, has

    |μ(I)−ν(I)| ≤ C h (b²+h²).

The same estimate applies with either choice of endpoint inclusion,
including a singleton. At c=64, Δ≥8 and D≥160 the following proof
permits C=6,000,000. This generous constant only certifies uniformity.

E17 bounds the error against y^k by 3D² exp(−3D) for 0≤k≤3n.
For fixed c>25 with the extra dimension floor removed, the corresponding
bound is O(D² exp(−0.198c₀D)). Write |t|_* for distance to 0 on the
circle. For the kernel

    L(t)=[sin(nt/2)/(n sin(t/2))]^6,

the degree is 3(n−1), 0≤L≤min(1,(h/|t|_*)⁶), and L≥(2/π)⁶
for |t|_*≤h. Integrals of a translate of L or of an indicator smoothed
by L/∫L differ between μ and ν by at most h³ for sufficiently large
D. Indeed each complex Fourier coefficient is bounded by 1, sine
terms integrate to zero, and the y-coefficient norm of cos(kθ) is
at most 7^k. Thus the cost is at most (6n+1)7^(3n), absorbed by
the exponential estimates for all fixed a>2. For the explicit case
[the checker](../scripts/einstein_spacing.py) verifies the comparison
from D=160 onwards.

The lifted comparison density is at most C₁ |θ|_*². For c=64
we may take C₁=50 using ρ(u)≤400√u and the Jacobian |sin θ|/4
including the split. For a center t integrate the translate of L
against ν. Using |θ|_*²≤2|t|_*²+2|θ−t|_*² gives the upper bound

    100 [ (12/5)h |t|_*² + (4/3)h³ ].

Here the two constants follow by integrating the kernel majorant
on the whole line, with weights 1 and x². Adding h³ and dividing by
(2/π)⁶ shows that a ball of radius h has mass ≤4096 h(|t|_*²+h²)
for either measure.

For a symmetric arc with endpoints ±b, convolution of its indicator
with L/∫L changes the indicator at a point of distance ≥kh from
the boundary by at most 4k⁻⁵ for k≥1. Use the bound 1 on the first
layer, including all endpoint atoms. At distances from kh to (k+1)h
from either endpoint, cover each side with a radius h ball whose
center has distance to 0 at most b+(k+1)h. Its mass is at most
3·4096 (k+1)² h(b²+h²). Summing the layers costs a factor at
most 1+16ζ(3)≤25. With two sides, two endpoints and two measures
and the convolution error, the cumulative discrepancy constant is
at most 2,457,601. Differences of two cumulative bounds give
the interval claim. The same proof with charge-dependent constants
applies in the extension.

### Consequences

For δ<W the right endpoint is b∼√(2pW). The discrepancy is o(b³)
as jW→∞. In the comparison integral k(v)∼2√2 p²√v and
D exp(−2c₀D) k(j+v)→1/√a uniformly for 0≤v≤W/2. The thermal
weight also tends uniformly to one. Integration gives the stated
equivalent. A single dimension has normalized mass at most
O(h b²), giving the distinct-level lower bound by division.
For any fixed v₀>0 the comparison density in angle is bounded
below locally. An empty interval there must have length O(h).
For shrinking widths w→0 with √j w→∞ this also gives

    N_j(v₀<V<v₀+w) ∼ exp(2c₀D) k(v₀) w/√(2j).

On compact angular ranges below π the comparison density is bounded
below by a positive constant times θ² for sufficiently large j.
Thus an empty angular interval ending at b has length O(h), since
the integral of θ² on it is at least its length times b²/3.
If b<h the same length bound is automatic. In V this is an empty
interval bound of order √V_right /D + D⁻².

### Prior mathematics

The endpoint scaling has important prior art. [Feldheim and Sodin,
Proposition 5](https://arxiv.org/pdf/0901.1620#page=7) control
discrepancy given approximate Chebyshev moments against a semicircle
weight, with the same endpoint and interior orders. Our argument
uses elementary smoothing with a comparison measure depending on
j. We do not claim the approximation principle as new.
[Pal, Qiao and van Rees](https://arxiv.org/pdf/2505.02897#page=23)
obtain fixed-spin counting and spacing results under weaker gap
assumptions. Their estimates are a close starting point. The stronger
support assumption allows moments at growing real temperatures to
be used here. Combining existing ingredients might independently
yield these results. No priority conclusion follows.

## E19. A positive integer counterexample to stronger inference from E17 alone

Here c=64 again. For every j≥67200, separately for both signs, use
one of b=2 or b=3 for the entire construction. Put h=1/(bD) and
for each positive integer m take

    x=mh,   v=x²,   Δ=a+j+2v,
    N=ceil(2 h x k(j+v) k(v)).

These are candidate high-spin tails. The thermal and support
conditions do not require any rounding of the real dimensions.
The shifted gap and positivity hold by inspection. The tail is
locally finite since j≤Δ and m≤bD√Δ. At a dimension cutoff X
there are O(X²) levels with individual counts bounded by a
polynomial times exp(O(√X)) from the two cosh kernels. This
proves convergence for all positive temperatures. Arbitrary
finitely many low-spin states with the right support and the
vacuum may be included for this particular comparison.

### Why the leading test accepts both

For B=d+r with d=1/D, 8≤r≤0.55D, define the unweighted-in-spin
trace T_j(B)=Σ N exp(−pBv) on the chosen row. Let I₁(B) denote
the integral against k(j+v)k(v) at that same B. Then

    D exp(−2c₀D) |T_j(B)−I₁(B)| ≤ 3D² exp(−3D).

Thus both examples meet the E17 comparison for *all* those real
temperatures, including every polynomial moment used there. Here
is a direct uniform estimate. Extend the normalized integrand in
x to an even function with factors

    D exp(−2c₀D) k(j+x²) · [2√2 (cosh(αx)−cosh(βx))] · exp(−pBx²).

It vanishes at zero. The first factor is holomorphic up to heights
σ=1,2 since j>σ². At z=x+iσ use |√(j+z²)|≥√(j−σ²) and
Re √(j+z²)≤√(j+x²), by the triangle inequality. At B≥8
the absolute line integral is at most

    32 √(π/(7p)) exp(α²/(28p)) exp(pBσ²) < 128 exp(pBσ²).

Indeed concavity supplies exp(p x²/D) on the left, and cosh on
the right contributes at most exp(α|x|) apart from constants.
The Gaussian also bounds the vertical sides on each fixed strip.
Poisson summation is applicable to the smooth rapidly decreasing
real integrand. Shift the Fourier contour up or down according
to frequency. Sum the geometric bound for the nonzero multiples
of 1/h and take half for the positive line. The error is at most

    128 exp(pBσ²)/(exp(pσ/h)−1).

Ceiling errors cost at most 3D² exp(−2c₀D) by comparison of a
decreasing Gaussian sum to its integral. For σ=1 the two bounds
together are within the claimed error at D=160. Dividing by the
allowed error gives decreasing bounds thereafter. For B=8 and
σ=2 their sum is below 10⁻¹⁰⁰ exp(−c₀D). These last constants
are checked by [the tower script](../scripts/einstein_tower.py).

### What the leading test misses

In the E17 window jδ=a m²/b². The b=2 example has exactly 140
distinct levels per spin, the b=3 example has 211. For fixed m,
the small-v and large-j limits in E18 give

    lim D⁴ exp(−2c₀D) N_j(window)
       = 4p² √(2/a) Σ_{m=1}^{L_b} m² / b³.

The rational factors are 462245/4 and 1051202/9 respectively.
The scaled counts disagree. A smaller region, 1/2<jδ<3/4,
contains a level only in the second tower. Thus neither distinct
level growth in the 1/j window nor an exact universal coefficient
there follows from this approximation alone.

The [separate referee](einstein_tower_referee.md) reproduced these
conclusions. The exact modular test in [E20](einstein_farey_20261223.md)
rejects each high-spin row by its missing parity-dependent correction.
The examples are counterexamples to a proposed inference from the
weaker tests alone.
