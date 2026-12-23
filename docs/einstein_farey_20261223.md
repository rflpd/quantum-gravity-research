# Rational vacuum images at one signed spin

E20–E22, 23 December 2026. Conditional analysis of the full torus
constraint. The [preceding examples](einstein_spacing_20261223.md)
show why a successful leading estimate can hide a failure.

## E20. The first missing term has an alternating sign

Use the [E17 torus assumptions](einstein_inverse_20261223.md) at
fixed a=(c−1)/12>2, p=2π, c₀=πa, integer j>1, D=√(2j/a).
For spin +j write V=(Δ−a−j)/2 and U=V+j. For negative spin
swap chiralities. Define the trace of a single signed spin by

    T_j(B)=Σ_{J=j} N exp(−pBV),     B>0.

Keep B in a compact subset of the positive reals in the large-spin
limit. Let e(x)=exp(2πix). For q≥1, sum over reduced residues h
modulo q. Let h' be the inverse modulo q, taking h=h'=0 for q=1.
For m=0,1 set

    g_{m,q}(v)=√(2/v) cosh(2√(p(c₀−pm)v)/q),   v>0,
    H_{q,h}(v)=g_{0,q}(v)−e(−h'/q)g_{1,q}(v),
    G_{j,q}(v)=Σ_h e(−jh/q) H_{q,h}(j+v) conj(H_{q,h}(v))/q,
    I_q(B)=∫₀^∞ G_{j,q}(v) exp(−pBv) dv.

Opposite residues give conjugates, so G is real. The first term is
the product k(j+v)k(v) of E17. In the second term the minus inside
each H becomes a plus, and the common phase is (−1)^j.

**Claim.** For 1≤K≤D integral, uniformly at large D,

    T_j(B) = Σ_{q≤K} I_q(B)
       + O( (1+D+K)^6 exp[c₀(2D/(K+1)+BK²)] ).

The constant may depend on the trace, a and the compact temperature
range. In particular K=floor(D^(1/3)) gives a remainder bounded
by exp(O(D^(2/3))). This need not resolve the last terms individually.
There is no convergence assertion at fixed j as K tends to infinity.

### Derivation

The [independent referee proof](einstein_farey_referee.md) gives
a tighter polynomial prefactor. Here are the key steps with a direct
bound. Use d=1/((K+1)D), r=B−d and project the reduced trace
Z(d−ix,r+ix) over one period against e(−jx), multiplying by
exp(pdj) to extract T_j(B). There is no direct vacuum at j>1.
The physical torus gives the identities on the real angle and height.
Holomorphic uniqueness successively in those two variables, followed
by continuation on the product of right half-planes, permits the
asymmetric temperatures. Convergence on compact subsets follows
from positive-temperature traces and nonnegative shifted weights.

Use all reduced fractions of order K and cut at consecutive mediants,
including the wrap around 0. In the arc centered at h/q, put
t=x−h/q, z=d−it, w=r+it. The endpoint towards a neighbor of
denominator q' has absolute offset 1/(q(q+q')), where
K+1≤q+q'≤2K. A modular matrix with bottom row (q,−h) has
top-left entry A≡−h' mod q. The transformed temperatures are

    1/(q²z)−iA/q,    1/(q²w)+iA/q,

with prefactor 1/(q√z√w). The positive physical denominator fixes
the branch. Expanding the two vacuum null factors gives precisely
the phases in G. For negative spin the variables exchange and
residues can be negated.

The inverses of the real parts above are bounded by
X=q²(d+t²/d)≤1+D/(K+1) and Y=q²(r+t²/r)≤K²B+O(1).
Take L=max(1,X), R=max(1,Y). Absolute values, monotonicity and
another application of S bound the dual nonvacuum sum by

    √(LR) [ exp(c₀(L+R)) + P(1,1) ].

Here P is the positive primary sum. The outside root prefactor is
at most 1/√(dr). The arcs have total length one. Using
pdj=c₀D/(K+1) proves the required nonvacuum bound.

For each vacuum term extend its arc integral to the full line.
On an omitted ray |t|≥T, one has Re(1/(q²z))≤4K²d≤4 and
Re(1/(q²w))≤1/r. Thus the amplitude and derivative are bounded
by C/(q|t|) and C(1/|t|²+1/(q²|t|³))/q. Integrate by parts
against e(−jt) on each ray separately. The cost per ray before
projection is O((1/T+1/(q²T²))/(qj)). Since T≥1/(2Kq),
even summing over K² arcs meets the claimed polynomial allowance.

The individual full-line terms need oscillatory inversion. A Gaussian
integral gives the Laplace transform of g_{m,q} as
exp((c₀−pm)/(q²z))/√z at parameter pz. The product on the
vertical lines is the Fourier transform of the difference of two
independent integration variables with these damped densities.
Their convolution after reflection is integrable and continuous
near j>0, with at worst an integrable square-root singularity at
the lower integration endpoint there. Multiply first by
exp(−ε|t|) for Abel inversion. Its Poisson kernel tends to a point
mass. The separate ray convergence just proved identifies the Abel
and ordinary improper integrals. The result contains exp(−pdj),
cancelling the projection factor and yielding I_q. Dropping the
oscillations before this last inversion would not work.

### The second image

With K=2 the remainder is exponentially smaller than exp(c₀D)/D.
At fixed B the first correction is

    T_j(B)−I₁(B) ∼ (−1)^j exp(c₀D)/D
                  · exp(c₀/(4B))(1+exp(−p/(4B))) / (2√(aB)).

In I₂ the left kernel multiplied by D exp(−c₀D) tends to 1/√a.
Concavity of √(j+v) bounds its additional growth by exp(pv/(2D)).
The Boltzmann factor absorbs this uniformly for large D. The right
kernel integrates exactly by the preceding Laplace identity. A
[second independent derivation](einstein_cusp_referee.md) used the
two half-Gaussians at the period endpoints with d=1/(2D), r=8.
The two choices of B differ by a vanishing amount and have the same
limiting coefficient. The full I₁ must be subtracted at the actual B.

### Explicit decision at c=64

Use B=8, K=2, d=1/(3D), j≥67200. On both arcs L≤D/3+1,
R≤33 and P(1,1)≤P(1/2,1/2)≤exp[c₀(D/3+34)] by the E17
gap estimate. The combined square-root factor is at most 4D.
The dual error after projection is bounded by
8D exp[c₀(2D/3+34)]. Each omitted ray starts at distance ≥1/8.
The absolute exponential factor is ≤exp[c₀(64/(3D)+1/7)]<100.
After summing four null terms one ray costs at most
400(16+64c₀)/(pj) before projection. The four rays together
cost less than 10. Multiplying both errors by D exp(−c₀D) after
projection gives less than 10⁻¹⁰⁰, decreasing for D≥160.

In I₂ retain 0<v<1/64. The left kernel is at least
exp(c₀D)/√(2(j+1)) and the right at least 2√(2/v). Including
the factor 1/2 gives

    D exp(−c₀D) |I₂| ≥ D exp(−p/8)/(4√(j+1)) > 0.05.

Thus the E19 bound below 10⁻¹⁰⁰ for the scaled difference
from I₁ excludes either proposed spin row, even with arbitrary
other-spin repairs. This is a signed, thermally weighted result.
No negative multiplicity or physical violation follows from the
negative sign of the odd-spin correction.

[Ball arithmetic](../scripts/einstein_farey.py) checks the constants.
At the saddle d=1/(qD) it also compares the angular and convolution
forms of individual images at B=8, including complex phases for q=3.
After scaling by D exp(−2c₀D/q), I₂ is about +0.235412 at
67200 and −0.235412 at 67201. In that check use t=w/D^(3/2)
on the angular side and v=x² in the spectral integral. Past |w|=3
use exp(−qc₀w²/2) through √D/q and exp(−c₀D/(2q)) up to
|t|=1. Beyond that use the oscillatory ray estimate. For v≥4
the scaled spectral integrand is bounded by 8 exp(−30v). These
spot checks do not replace the uniform estimates.

## E21. A repaired tail passes the large-spin expansion and fails at fixed spin

At c=64 keep every q≤Q=floor(D) in G_j=Σ G_{j,q}. Use
j≥67200, h=1/(bD) with b=2 or 3, and midpoint nodes
t=(m+1/2)h for integers m≥0. Set v=t², Δ=a+j+2v. Use
positive integers within one of 2htG_j(v). A midpoint grid avoids
sampling the singularity at v=0. For either sign these levels are
locally finite and give convergent thermal traces by the same
polynomial counting and exponential growth estimates as E19.

**Positivity.** Put α=p√(2a), β=p√(2a−4). In a ratio to the
first image remove the common square-root factors of the kernels.
The left cosh difference is at least exp(α√(j+v))/4.
For the right factor use

    cosh(αt)−cosh(βt)
      = exp(αt)(1−exp(−(α−β)t))(1−exp(−(α+β)t))/2.

Since t≥1/(6D) and α−β>1, each parenthesis is ≥1/(12D).
All other denominators together have absolute numerator at most
4D exp[α(√(j+v)+t)/2] by counting residues with their 1/q
factor. Their fraction of the first term is at most
4608 D³ exp(−c₀D)<1/2. The same exponential lower bound on
the first term after restoring the square roots and 2ht gives
more than one copy. For instance exp(α√(j+v))/√(j+v)
is increasing in v. The [sampler](../scripts/einstein_midpoint.py)
checks its rounding enclosure instead of assuming high-precision
floating point gets every digit right.

**Fixed positive B.** On compact positive B intervals, the proposed
row differs from Σ_{q≤Q} I_q(B) by O(D) as D grows. To see this
apply Poisson summation on the midpoint grid to the even continuation
of 2t G_j(t²) exp(−pBt²), including the finite value at zero by
continuity. The product t·H(t²) is extended as a cosh difference.
Each frequency gets a phase (−1)^k. Use the E19 strip bound at
height 4. For B bounded below and D sufficiently large, the sum
of the line integrals costs at most a polynomial in D times
exp(2c₀D), since B−1/D stays positive and the shift contributes
only a bounded factor exp(16pB). The quadrature error is exponentially
small because 4pb>2c₀. Rounding at most one per level costs O(D)
by the Gaussian sum. For a smaller K≤Q the omitted images have
combined absolute integral O(poly(D) exp(2c₀D/(K+1))) by the
same square-root bounds at height zero. In particular this family
passes the E20 remainder bound, including the alternating sign.

**High temperature with fixed j.** This is an independent condition.
Take d=r=B/2 and any fixed K. The same Farey partition now gives

    T_j(B) = Σ_{q≤K} I_q(B)
       + O_{j,K}(B⁻² exp(4c₀/[B(K+1)²])).

Indeed X=Y≤K²B/2+2/[B(K+1)²]. The prefactor and second S
bound cost O(B⁻²), and exp(pdj) stays bounded. On each omitted
ray both reciprocal real parts are O_K(B) since T is bounded
away from zero, so the oscillatory tails stay bounded.

For fixed q the leading vacuum factors give

    I_q(B) = [S(j,0;q)/(2√a) + o(1)] √B exp(4c₀/(q²B)),

where S(j,0;q) is the sum of e(−jh/q) over reduced residues.
In the variable t=√v the dominant product with its Jacobian has
prefactor 1/√(j+t²) and exponent
α(√(j+t²)+t)/q−pBt². The Gaussian peak is at
t₀=α/(pqB) after replacing √(j+t²) by t. The difference in the
exponent is O_j(B) within [t₀/2,3t₀/2]. Outside, the bounded
correction α√j/q cannot offset Gaussian suppression. Rescaling by
√B(t−t₀) inside gives the coefficient above after the 1/q factor.
The smaller exponentials from the cosh expansion are subleading.

At j=68891 we have Q=162. The next denominator 163 is prime
and does not divide j, so S(j,0;163)=−1. With K=163 the projected
trace must differ from the first 162 integrals by a negative term
asymptotic to −√B exp(4c₀/(163²B))/(2√a). The remaining
error is exponentially smaller even with its polynomial prefactor.

**Can the lattice error supply the missing term?** No. The
[independent hot-limit proof](einstein_hot_referee.md) bounds the
quadrature error by O_j(1) and rounding by O_j(B⁻¹ᐟ²).
The contour detail matters. For a Fourier frequency ξ=k/h,
k≥1, first shift by one towards decay. Keep the central segment
|Re t|≤1 there because of branch points at ±i√j. Move the two
rays farther to height ξ/(2B), including their vertical sides.
The central cost is O_j(exp(−pξ)). On the sides with imaginary
height s one has Bs²−ξs≤−ξs/2, and the real parts of the cosh
arguments are uniformly bounded there. On the high rays the cost
is O_j(B⁻¹ᐟ² exp[(4c₀−pξ²/4)/B]) by completing a Gaussian.
Here p/(4h²)>4c₀. The bounds sum over all k. Midpoint phases
do not affect them. This proves the hot failure for every allowed
rounding, regardless of all other spin rows. Agreement at fixed
positive B as j grows did not imply agreement as B falls at fixed j.

## E22. A fixed-spin gap bound rules out the support itself

For each **fixed signed spin** |j|>1, every sufficiently high open
interval of dimension length L>2/√3 contains a primary of that spin.
The onset may depend on j, L and the spectrum. Equivalently the limsup
of successive distinct dimension gaps is at most 2/√3. We make no
claim about occupancy at equality. This uses U,V≥0 for every nonvacuum
primary. It does not require the additional Δ≥8 gap.

**Uniform complex temperature estimate.** Take j positive, b=B/2,
|θ|≤Λ<√3. Project the reduced partition function Z on the period
I=[−1/2−θ/2,1/2−θ/2]. With l=b−ix and r=b+i(x+θ),

    T_j(B+iθ) = exp(pbj) ∫_I e(−jx) Z(l,r) dx.

The direct vacuum has no such spin. Apply S and separate the dual
vacuum. For the dual primary sum P, let M=max(1,b+x²/b) and
N=max(1,b+(x+θ)²/b). Absolute convergence and positive support give

    |P(1/l,1/r)| ≤ P(1/M,1/N) ≤ √(MN) Z(M,N)
                 ≤ C √(MN) exp[c₀(M+N)].

The last bound uses P(1,1)<∞. On this period M+N is at most
2+2b+(1+Λ²)/(2b). Including the S prefactor the error is
O(b⁻² exp[c₀(1+Λ²)/(2b)]), exponentially below exp(2c₀/b).
Extending the transformed vacuum integral to the real line costs
O(b⁻¹ exp(c₀/b)). Outside I at least one of |x| and |x+θ| is at
least 1/2, so the two dual real parts sum to at most 1/b+4b.
For |x|≥3 keep both vacuum subtractions for integrable O(|x|⁻³)
decay of the prefactor. The full line is exactly I₁(B+iθ) by the
E20 convolution, valid for positive real parts. All errors are
uniform over the band. The frequency cutoff is in units conjugate to V.

**Local test.** For the transform with phase e(−θx) take

    ψ̂(θ) = cos(πθ/Λ) 1_{|θ|≤Λ/2},    f(x)=(1−x²/R²)|ψ(x)|².

The transform of f is supported on [−Λ,Λ] by convolution and
differentiation. The endpoint zeros of ψ̂ give ψ=O(|x|⁻²).
Plancherel gives ∫f=(Λ/2)(1−1/(4Λ²R²))>0 if R>1/(2Λ).
Yet f≤0 outside (−R,R). Center at X=2a/B². Fourier inversion
replaces the trace by its full-line vacuum to exponentially small
relative error on the scale exp(4c₀/B)/X. For fixed j,

    G_{j,1}(v) ~ exp(2α√v)/(2v),    α=p√(2a),
    2α√v−pBv = 4c₀/B−pB(√v−√X)².

The ratio of exp(−pBv)G_{j,1}(v) to exp(4c₀/B)/(2X)
tends to one at v=X+x for fixed x. It is bounded on v≥0 uniformly
as B falls. Indeed G_{j,1}(v)≤C_j exp(2α√v)/(1+v), which suffices
on v≥X/2, and the Gaussian absorbs the extra X below X/2.
Extend by zero on v<0. Dominated convergence against f now gives

    Σ_{J=j} N exp(−pBV) f(V−X) ~ exp(4c₀/B) (∫f)/(2X) > 0.

Thus some state has |V−X|<R. Every sufficiently large X occurs.
Since Δ=j+a+2V, choose R=L/4 and 2/L<Λ<√3. Exchanging chiralities
covers the other sign. See the [independent two-variable saddle
derivation](einstein_hot_gap_referee.md) and the earlier
[atom and concentration argument](einstein_lattice_referee.md).

**Consequence.** A finite union of grids V=h²(m+η)², with fixed
positive steps at any one such spin, has O(√X) distinct levels below
X. Bounded gaps demand Ω(X). Arbitrary multiplicities, changes to
finitely many levels, or adding more images to the weights cannot
save E19 or E21. This leaves open spectra with additional levels.
The proof gives no uniform passage to the simultaneous large-j limit.

## Literature and verification

The vacuum image terms have precedents in [Benjamin, Ooguri, Shao
and Wang, equations 4.10–4.11](https://arxiv.org/pdf/1906.04184#page=12).
See also [Pal, Qiao and van Rees](https://arxiv.org/pdf/2505.02897)
on large-spin asymptotics. E20 addresses a finite truncation error
for a Laplace trace under strong support assumptions. It cannot
establish the sign of a pointwise density or convergence of an
infinite image sum. [Mukhametzhanov and Pal, equation 129](https://arxiv.org/pdf/2003.14316)
already give high-energy bounds for fixed absolute spin with weaker
hypotheses. Compare their cutoff π in the dimension variable to
πΛ here, with a fixed signed spin and the extra support assumption.
The proofs and comparisons are internal. Priority has not been established.

Reproduce from the repository root with python-flint 0.9.0 available.

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_spacing.py
python scripts/einstein_tower.py
python scripts/einstein_farey.py
python scripts/einstein_midpoint.py
python -m unittest tests/test_{einstein_farey,einstein_inverse,einstein_feedback,einstein_joint,einstein,modular_integer,modular_gap,modular_spin_pilot}.py
python tests/test_einstein_shared.py -v
```

42 tests passed in the first suite and 7 in the second. They check
computations and regressions. The all-energy assertions depend on
the analytic estimates above.
