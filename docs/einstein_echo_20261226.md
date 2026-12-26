# Exact modular symmetry with prescribed rotating signals

26 December 2026 · E88–89 · [Project Einstein](project_einstein.md)

**Result.** Within smooth modular functions, a correction can give
arbitrary prescribed contributions of nonzero spin through any fixed
finite energy at large height. The correction has exactly zero scalar
Fourier coefficient, can have arbitrarily small hyperbolic L² norm,
and is exactly modular. It need not come from any positive spectrum.
In particular a single prescribed spin-two signal can survive even
as the entire correction tends to zero in norm.

The scalar sector behaves differently. The normalized modular average
below, applied to **any finite seed with the required vacuum**, produces
a scalar term incompatible with discrete multiplicities. No correction
with vanishing scalar coefficient can repair this defect. This rules
out the stated averaging family. It leaves the milestone open.

## Setting and comparison

Use z=x+iy, p=2π, a=21/4, t=Δ−a. The desired trace is

    F(z)=√y Σ N exp(−pyt + ipJx).

The four vacuum contributions have t=l+r−a, J=l−r,
N=(−1)^(l+r) for l,r=0,1. Other terms have t≥max(11/4,|J|),
integer J and positive integer N, with local finiteness and
convergence for y>0. Here we work in a larger space of functions
to understand what exact symmetry by itself can achieve.

[E86–87](einstein_sample_20261226.md) gave positive discrete
examples on finite tests which fail modular invariance elsewhere.
[E69](einstein_cusp_20261226.md) started with an exactly invariant
trace having continuous and signed parts. [E73](einstein_radius_20261226.md)
used a Hecke operator minus a wave to diagnose a necessary cusp
response. The operator and construction high in the cusp are due
to [Lindenstrauss and Venkatesh, §2](https://arxiv.org/pdf/math/0503724#page=4).
Here we work out the action on compact bands of Laplace data,
the unwanted modes, the size of the correction and the failure
of positivity. No priority claim.

## E88 · A scalar obstruction to normalized averaging

For a finite seed F with the specified vacuum let

    A F(z) = Σ_γ w(u) F(γz) / Σ_γ w(u),
    u = Im γz,   w(u)=u^s exp(−κ/u),   κ>pa,   s real.

Take left cosets of translations in PSL(2,Z), one primitive bottom
row (c,d) modulo overall sign, with identity (0,1) and c≥1 otherwise.
The seed is periodic and

    D = 1/u = c²y + (cx+d)²/y.

On compact sets D dominates a positive multiple of c²+d², so the
sums and all fixed derivatives converge locally absolutely. The
denominator is positive and reindexing gives exact invariance.
At large y the identity dominates. The nonidentity relative
weights are y^(−s) exp(κ/y) D^(−s) exp(−κD).

Write P f=y^(−1/2)∫₀¹f(x+iy) dx. For B=κ/p−a>0,

    P(A F−F) = −√(π/κ) y^(1/2−2s) exp(−pBy)
                × [1+(κ−s/(2κ))/y + O(y⁻²)].

To see this, expand the denominator once in the small sum of
relative weights. Only the product of that sum with the leading
vacuum contributes at the displayed rate. Nonidentity seed
values are O(y⁻¹/²) as u≤1/y, whereas the leading vacuum is
√y exp(pay). The negative vacuum terms are exponentially smaller.
Terms with c≥2 cost a polynomial times exp(−4κy) in the relative
weight sum, by Gaussian summation. At c=1 all d occur. Integrating
over x unfolds their sum to the real line. With v=(x+d)/√y
the integral remaining after taking out y^(1/2−2s) exp(−κy+κ/y)
is ∫ exp(−κv²)(1+v²/y)^(−s) dv. Its first correction relative
to the leading Gaussian integral is −s/(2κy). Taylor remainders
are dominated by a polynomial times a Gaussian for fixed s.
The same Gaussian bounds before integration show uniformly in x
that any fixed lower band can be protected in the large-y expansion
by taking κ sufficiently large.

A nonzero difference of two locally finite discrete scalar traces
has a least energy b with nonzero net coefficient. After rescaling
by exp(pby) the limit is that coefficient, with exponentially small
error by the next gap and thermal convergence. Here b must be B.
The proposed limit diverges or vanishes unless s=1/4. In that case
it lies strictly between −1 and 0. Even for real counts the next
relative correction (κ−1/(8κ))/y is incompatible with a gap.
This comparison permits deletions and coincidences at occupied
levels. For example κ=16π gives B=11/4 and s=1/4 would remove
a quarter copy. See the [isolated derivation](einstein_average_referee_20261226.txt).
The argument depends on the finite-seed bound at small u. An
infinite seed may grow there on the vacuum scale.

## E89 · A construction restricted to nonzero spin

Let T>1, j a fixed nonzero integer and μ any finite signed Borel
measure on [|j|,T], total variation M. For primes q≥5 with q>T+1
there exist smooth invariant functions C_q with exactly vanishing
scalar mode at every height and, for each fixed q,

    C_q(x+iy) = √y exp(ipjx) ∫ exp(−pty) dμ(t)
                 + O_q(exp(−p(T+1)y))                       (1)

uniformly in x as y→∞. Also ‖C_q‖₂→0. Complex functions are
allowed. For real traces pair j and −j with conjugate data. Sum
the construction over the finitely many desired spins. At the
level of (1), this can remove known compact pieces of spinning
continua and replace them by prescribed atoms. The scalar data
are untouched. There is no claim that the error in (1) has an
inverse Laplace transform which is a measure.

### Construction and size

Take s=0, κ=p q²(T+2) in the preceding average, now applied to

    S(z)=√y exp(ip q j x) ∫ exp(−p q t y) dμ(t),   B_q=A S.

This seed has no vacuum. Define

    T_q f = [f(qz)+Σ_{b=0}^{q−1} f((z+b)/q)]/√q,
    U_h = 2 cos(h √(Δ_H−1/4)),   h=log q,
    Δ_H=−y²(∂x²+∂y²),   C_q=(T_q−U_h)B_q.

Use the entire continuation of the cosine for eigenvalues below
1/4. Both operations preserve automorphy. If f₀(y) is the x
average, its wave evolution after removal of √y is free translation
in log y. At time h the two translates give the same scalar
q^(−1/2)f₀(qy)+q^(1/2)f₀(y/q) as T_q. Thus the cancellation
is exact, including at small y. This is the cuspidal property.

Use hyperbolic measure dx dy/y². On the standard fundamental domain
y≥√3/2>0.86. Images with u≥1/2 contribute in absolute value
at most M exp(−πq)/√2 to B_q by the normalized positive weights.
When u<1/2, D>2 and D−1/y≥1/2+D/8. Divide by the identity
weight. The remaining Gaussian sum over c≥1,d∈ℤ is bounded by

    (1+√(πy/b)) exp(−by)/(1−exp(−3by)),   b=κ/8.

Use the shifted Gaussian sum bound 1+√(πy/b), then the first
term and consecutive ratio for c². The expression decreases here
and is below one already at y=0.86. Thus the second contribution
is bounded by M exp(−κ/2). Each operator has L² norm at most
(q+1)/√q, by the normalized Hecke correspondence and the
nonnegativity of Δ_H respectively. The domain area is π/3. Hence

    ‖C_q‖₂ ≤ 2(q+1)/√q · √(π/3) M [exp(−πq)/√2 + exp(−κ/2)].

### Propagation and the exact leading terms

The q lower Hecke branches on S give the desired term in (1)
exactly. The other branch gives spin q²j, energy q²t and unit
weight. For the wave on the seed, write v=arcosh(t/|j|),
r=log y and k=pq|j|. Removing √y and the angular phase
conjugates Δ_H−1/4 to −∂ᵣ²+k² exp(2r). Its application to
exp(−k exp(r) cosh v) equals minus the second v derivative.
The two translates v±h thus give the exact wave by uniqueness,
including at v=0. Their spins are qj and their energies are

    [(q²+1)t ± (q²−1)√(t²−j²)]/2 ≥ q|j|.

These terms enter C_q with negative signs. All unwanted terms
lie strictly above T+1. Compact support justifies differentiating
the seed and integrating the resulting identity.

The normalized average error E=B_q−S is defined on the cover.
For each fixed derivative order its hyperbolic derivatives are
O_q((1+√y) exp(−κy/2)) at y≥2. In the relative weights absorb
polynomials in D from differentiation into half the Gaussian
exponent, then sum as above. Derivatives of the seed are bounded
in the invariant metric. At height y the wave depends only on
a radius-h ball. On the cover cut E off outside that ball with
collar log 2. Heights there are at least y/(2q). The L² wave
bound on the plane, commutation with the Laplacian and local H²
point evaluation then give O_q((1+√y) exp(−κy/(4q))). The
Hecke error decays at least as fast. Since κ/(4q)>p(T+1), this
proves (1). See the [independent internal proof](einstein_echo_referee_20261226.txt)
for the local wave argument and an alternative norm estimate.
A speed-of-propagation estimate alone on S would be insufficient.

## Positivity and the order of limits

Set T=3, j=2, μ one unit atom at t=11/4 and q=17. The
[arithmetic check](../scripts/einstein_echo.py) gives ‖C_q‖₂
below 4.04×10⁻²³. A nonnegative Laplace measure in that signed
mode containing that atom requires norm at least

    [∫₁^1.1 exp(−2pty) dy/y]^(1/2)
        ≥ exp(−1.1pt)/√11 > 1.67×10⁻⁹.

The strip lies inside a fundamental domain up to translation and
the bound follows from Fourier projection. Positivity would force
an atom of exactly that size from (1), by excluding lower mass
and using dominated convergence after rescaling. Therefore the
correction on its own cannot have the required positive spin-two
measure. It could only be used with compensating contributions.
No assertion about the spectrum of an arbitrary sum follows.

At fixed q the atom has coefficient one. The norm goes to zero
with q. A common onset height and a q-independent constant in
(1) would contradict the norm bound on a fixed sufficiently high
strip. In particular an iterative construction that only controls
L² convergence may lose every prescribed atom. The next construction
must address scalar discreteness and positivity at finite heights
at the same time. These facts concern the two-dimensional modular
model, with no gravitational correspondence or observation inferred.

Under AGENTS.md run python scripts/einstein_echo.py and
python -m unittest tests/test_einstein_sample.py with python-flint.
The checks cover selected constants, threshold coincidences and
the numerical E86–87 certificate. The operator arguments are analytic.
