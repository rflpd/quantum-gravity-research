# Clearing the scalar and spin-one gaps in a signed modular trace

26 December 2026 · E100–103 · [Project Einstein](project_einstein.md)

**Result.** With the E69 continued vacuum completion as input, there
exists a real, exactly modular invariant signed trace with the specified
vacuum, no threshold atom, support t≥|J| outside the vacuum and no
scalar or spin-one states below Δ=8. It has absolute thermal convergence
at every positive height. The construction is an existence proof by
interpolation. We do not have a finite list of coefficients realizing it.

**Failure.** Spin two has strictly negative density on an open interval
inside the forbidden band. Higher energies include continua. Thus this
is not a positive integer spectrum, a CFT or evidence about nature.
Ordinary absolutely integrated circle mixtures cannot even clear the
scalar band. The distinction is a precise volume subtraction at large
radius. After this subtraction each resulting thermal measure is
well-defined without a regulator.

## Inputs and comparison

Use cL=cR=64, p=2π, t=Δ−21/4, g=11/4. The reduced trace includes
√y and individual states have weights exp(−pyt+ipJx). The unit
Virasoro vacuum has the usual four signed terms. For the initial
invariant M use the [E69](einstein_cusp_20261226.md) conventions for
[Chang, Liu and Ma, (3.4)–(3.7)](https://arxiv.org/pdf/2609.39930v2).
We use absolute thermal
integrability of the continued measure at every positive height.
Indeed the [E75 envelope](einstein_window_20261226.md) bounds
the continuum by 9002√t exp(2p√(21t/4)) per dt/√(t²−j²).
Absorb the exponential into half the thermal damping, bound the
remaining algebraic factor by 1/√(t−|j|), integrate and sum
the geometric spin tail. The atom at t=J=0 has mass −6. In signed spin j>0 the continuum is
m_j(v)dv at t=j cosh v, v>0, with even smooth extension at zero.
See [E72](einstein_radius_20261226.md). Reflection gives the other
sign. At j=0 put z=√(2t). The [E91](einstein_scalar_reference_20261226.md)
scalar density becomes F(z) dz/z where

    F(z)=Σ_{k≥1} c_k z^(2k),
    c_k=2^(1−k) [(A^(2k)+B^(2k))ζ(2k)−2(P^(2k)+Q^(2k))]
                   /[(2k)! ζ(2k+1)],
    A=p√21, B=p√13, P=(A+B)/2, Q=(A−B)/2.

In particular F is entire with positive coefficients. The factor
2^(1−k) converts both the powers and dt/t. The scalar gap endpoint
is Z=√(2g)=√5.5. Set L=log Z.

Prior work includes [harmonic analysis of Narain theories](https://arxiv.org/abs/2107.10744)
and [scalar bootstrap equations using zeta zeros](https://arxiv.org/abs/2208.02259).
Our question concerns signed repairs of this specific vacuum, with
a different positivity problem. The argument does not assume the
Riemann hypothesis, simplicity of zeros or any priority claim.

## E100 · Sharp cutoff for ordinary mixtures

The modular circle at R≥1 is

    Θ_R = √y Σ_{a,b∈ℤ} exp(−πy(a²/R²+b²R²)+ipxab).

It has unit origin and scalar axes with multiplicity two at each
nR,n/R in z, n≥1. Allow signed radius measures ν satisfying
∫R d|ν|<∞, exactly the absolute thermal integrability condition
on the radius at fixed positive height by the Gaussian axes and
a product upper bound. Even arbitrary additional discrete scalar
changes and terms of zero angular mean cannot clear the scalar
continuum on 0<z<Z when Z>1.

Indeed consider only the absolutely continuous part relative to
dz/z. The direct and reciprocal images of 2ν give an inversion
symmetric density H there. Singular parts remain singular under
countably many dilations and cannot change the density. The full
scalar tower of this part has density Σ_{n≥1} H(z/n).
The absolute mass through any finite endpoint b is bounded by
integrating floor(b/z) against the absolute base measure. This
is finite by the first moment condition.

If the sum equals −F on (0,Z), apply the finite product over primes
q≤P of (1−D_q) with D_q f(z)=f(z/q). On the tower this retains
indices with no prime factor through P. On any (0,b), b<Z, the
limit is H in L¹(dz/z) by the absolute mass bound. On the other
side the k-th coefficient gains the finite Euler product tending
to 1/ζ(2k), with domination by F. Thus necessarily

    H(z)=−G(z),     G(z)=Σ c_k z^(2k)/ζ(2k),       0<z<Z.

Inversion on (1/Z,Z) contradicts strict increase of G. This
argument avoids a divisor-weighted summability assumption.
For Z≤1 the continuum alone can be cleared with

    dν₀=f₀(u) du,    u=log R≥0,    f₀(u)=−G(exp(−u))/2.

This has finite first moment and gives the desired tower by
summing the positive series on the reciprocal axis. There is no
claim here that its origin is correct. See the
[isolated sieve review](einstein_sieve_referee_20261226.txt).

## E101 · An invariant beyond the first-moment condition

For a nontrivial zeta zero ρ with 1/2≤Re ρ<1 put

    U_ρ = ∫₁^∞ (Θ_R−R) R^(−ρ) dR/R + 1/(ρ−1).

The volume term is a constant in the modular coordinates.
By Poisson summation over a the remaining lattice is
R Σ' exp(−πR² |k−b(x+iy)|²/y), omitting (0,0).
This decays with a Gaussian in R locally uniformly on the
upper half-plane. The integral defines an invariant, even for
a complex parameter s replacing ρ. Adding 1/(s−1) agrees
with ordinary integration for Re s>1.

The thermal measure of U_ρ is as follows.

* The origin has mass 1/ρ.
* At J≠0 take exactly the ab=J pairs and push forward
  exp(−ρu)du under t=(a² exp(−2u)+b² exp(2u))/2 for u≥0.
  Thus t≥|J|, endpoints allowed. No endpoint has an atom.
* On z>0 the scalar density against dz/z is

      2 Σ_{1≤n≤z} [ (n/z)^ρ − (z/n)^ρ ].

  In particular it is zero below 1. Entry of a term at z=n
  has zero value and carries no point mass.

To check the continuation, start with Re s>1. Separating both
axes gives the same finite sum with s in place of ρ and an
additional 2 z^s ζ(s). Integrated against √y exp(−πyz²) the
extra term is Γ(s/2) ζ(s) π^(−s/2) y^((1−s)/2), whose pole
accounts for the returned volume. Analytic continuation to
Re s>0 follows by domination on compact parameter sets for
the finite-sum expression and the nonzero spins. The additional
term vanishes at ρ. Adding another volume constant after this
step would be incorrect.

Uniformly on the chosen zeros the scalar density is O(z²)
above 1 by the triangle inequality. At each nonzero spin the
unweighted total variations are bounded by twice the number
of ordered signed pairs ab=J. The Gaussian thermal weights
then give a summable majorant across spins since t≥|J|.
The origin is bounded on a high tail of zeros. Thus conjugate
paired ℓ¹ mixtures give locally finite real signed measures
with absolute thermal convergence. A cutoff t>T costs at most
exp(−πyT) times the absolute mass at y/2 before the √y factor.
These same arguments apply on compact domains and their modular
images. The volume subtraction precedes radius integration.
No exchange of the two divergent unregularized axes is required.

The [independent integral review](einstein_regularized_referee_20261226.txt)
derived the same normalization. The [Arb controls](../scripts/einstein_theta_tail.py)
compare the Poisson and thermal formulas for the first and ninth
zeros at y=1/2,1,2. Writing

    H(a,b)=Σ_{k≥1} ∫₁^∞ R^a exp(−bk²R²) dR/R,

the first evaluation is 1/(s−1)+2H(1−s,π/y)+2√y H(−s,πy).
The second without its zeta term is √y/s plus
2√y [H(−s,πy)−H(s,πy)]. Integrate via the upper incomplete
gamma function. At Re a≤2 the omitted k≥K cost at most
exp(−bK²)/[2bK²(1−exp(−b(2K+1)))]. The evaluations agree
within 10⁻⁵⁵ at the tested zeros. At s=0.75+14i and y=1 the
omitted term exceeds 4×10⁻⁶ in modulus and restoring it gives
agreement. These small tests do not determine the high zeros
used in the existence argument.

## E102 · An interpolation lemma with two independent moments

Choose A₀=0.87>L=0.852374… . There are distinct conjugate
paired nontrivial zeros ρ_n, one for every sufficiently large
|n|, with

    1/2≤Re ρ_n<1,     |Im ρ_n−π n/A₀|≤0.64.

Indeed [Bellotti and Wong's zero-count estimate](https://arxiv.org/pdf/2412.15470#page=1)
gives N(T)=T log(T/(2πe))/(2π) with error at most
0.10076 log T + O(log log T). The lower bound for the
difference across T±0.64 has positive log T coefficient
0.64/π−2·0.10076>0.002. The intervals for distinct n are
disjoint. Use reflection about the critical line, then complex
conjugation for negative ordinates. No practical cutoff for
this choice is asserted.

For **any real H¹ function g on [−L,L] and any real D** there
are conjugate paired complex a_n on this tail with Σ|a_n|<∞,

    Σ a_n exp(−ρ_n u) = g(u)   on [−L,L],     Σ a_n/ρ_n = D.     (1)

Use continuous representatives. Here is the proof.

1. On [−A₀,A₀] let λ_n=0.75+iπn/A₀, filling missing low
   entries with ρ_n=λ_n temporarily. Divide the exponentials
   by the common multiplier exp(−0.75u) and normalize by
   √(2A₀). Relative to orthonormal Fourier synthesis the
   operator-norm perturbation is at most

       exp(A₀ √(0.25²+0.64²))−1 < 0.82.

   Indeed expand exp(−(ρ_n−λ_n)u) and bound the kth term by
   the product of a diagonal multiplier on sequences and the
   multiplication operator u^k/k! on the interval. The bound
   is below one, giving invertibility by the Neumann series.
   Restoring the common bounded invertible factor and deleting
   the finitely many low columns leaves closed range of finite
   codimension. Restricting to the shorter interval retains
   this property, since restriction is onto and the sum of its
   kernel with a closed finite-codimensional subspace is closed.

2. Call the restricted synthesis S. Append the two bounded
   rows Σ d_n/ρ_n and Σ d_n/ρ_n² to S on ℓ². The resulting
   map has closed range. On the orthogonal complement of
   ker S it gives a graph over ran S by the bounded inverse
   there, and on ker S it adds a finite-dimensional space.

3. A complex-linear functional annihilating this range gives
   h in L²[−L,L] and constants P₀,Q₀ such that the entire function

       E(w)=w² ∫ h(u) exp(−wu) du + P₀ w + Q₀

   vanishes at every retained ρ_n. If nonzero, remove any
   zero at zero. The integrated zero count through radius R
   is at least 2A₀R/π−O(log R) by the two tails and
   |ρ_n|≤π|n|/A₀+O(1). Jensen's formula bounds it above by
   2LR/π+O(log R), since the angular mean of |cos θ| is 2/π.
   This is impossible. Evaluation at order zero and one then
   gives Q₀=P₀=0 and Fourier uniqueness gives h=0. Closed
   range and trivial annihilator imply surjectivity.

4. Choose d with outputs (g′,−g(0),−D). Average it with
   conjugate index reversal. Put a_n=−d_n/ρ_n. Cauchy–Schwarz
   gives absolute summability. The series in (1) converges
   uniformly on the compact interval by the factor exp(L).
   Its derivatives converge in L² by bounded synthesis.
   Integrate finite sums from zero, pass to the limit by
   Cauchy–Schwarz, and use the first moment row for the value
   at zero and the second for D. This proves (1) pointwise.

The [first basis review](einstein_basis_referee_20261226.txt)
checked the odd-function variant with one moment. The
[joint review](einstein_profile_referee_20261226.txt) checked
both moments and the full profile with the zero windows given.
The synthesis may be extremely ill-conditioned. Neither
ℓ¹ summability nor the small perturbation in step 1 bounds the
cost of inverting the restricted augmented map in practice.

## E103 · Solve three constraints and identify the next one

Use (1) with

    g(u)=−m₁(2u)−f₀(u),       D=6−∫₀^∞ f₀(u) du.

Here f₀(u)=−G(exp(−u))/2 extends smoothly to negative u.
The required D is 6+Σ c_k/[4k ζ(2k)]. Put

    f(u)=f₀(u)+Σ a_n exp(−ρ_n u),
    M* = M + ∫₀^∞ f₀(u) Θ_{exp u} du + Σ a_n U_{ρ_n}.

Every coefficient is paired with its complex conjugate at the
conjugate zero. No restriction to individually real coefficients
is made. The resulting measure is real. The ordinary integral
and series are separately defined as above, both modular. In
particular we did not replace them by the generally divergent
ordinary circle integral against f. At nonzero spin they do
combine into that simple pushforward. The scalar sector is
different.

* **Origin.** Its mass is −6+∫ f₀+Σ a_n/ρ_n=0. There are no
  other contributions at zero and the direct vacuum is unchanged.
* **Scalars.** The formal identity
  F(z)+2Σ_{k≥1} f₀(log(k/z))=0 holds by absolute summation of
  the positive coefficients. The ordinary axes use the absolute
  value of the logarithm in f₀. Thus only k≤z require a correction.
  Combine these finite differences with E101 to get the exact
  remaining density

      2 Σ_{1≤k≤z} [f(log(z/k))−f(−log(z/k))].

  This is zero throughout 0<z≤Z by evenness on [−L,L].
  In fact f is defined for any finite real u by local uniform
  convergence. At z=k the entering summand is zero. No endpoint
  atom has been generated.
* **Spin one.** In either sign the two simultaneous choices of
  signs give weight 2 f(u)du at t=cosh(2u). Writing v=2u the
  density correction is f(v/2)dv. Since cosh(2L)=125/44>11/4,
  the choice f(u)=−m₁(2u) on that interval cancels the entire
  forbidden density. The derivative dt/dv vanishes at zero,
  but the pushforward of the continuous measure has no atom there.
* **Spin two.** Put h=log 2, V=arcosh(11/8). The pairs (2,1)
  and (1,2) with simultaneous sign changes yield v=|2u−h|
  and v=2u+h respectively at t=2 cosh v. Each branch has
  multiplicity two and Jacobian 1/2. Across 0<v<V the total
  correction is f((h+v)/2)+f(|h−v|/2), including the change of
  branches at v=h up to a measure-zero endpoint. Since
  h+V<arcosh(11/4), spin one already fixes both arguments.
  The signed density per dv remaining in each sign is

      m₂(v) − m₁(h+v) − m₁(h−v).                                 (2)

  The [E72 bound](einstein_radius_20261226.md) makes (2) less
  than −2.09×10¹² throughout 0<v≤log(101/100). The joint
  reviewer derived the formula without the E72 sign input.
  The earlier independent bound and the repeated radius
  regression supply that sign separately. There is no free
  parameter within this repair that changes it.
* **Higher spins.** The twist support t≥|J| holds for every
  contribution. For |J|≥3 this implies the primary gap. This
  check says nothing about positivity of the signed measures.

In particular E101–103 address the scalar difficulty identified
in [E99](einstein_imitation_20261226.md) within a class that
fails independently at spin two. The construction is outside
[E88](einstein_echo_20261226.md)'s normalized averaging procedure.
A bounded number of extra discrete levels cannot cancel a
continuous negative density on an interval.

## A precise remaining equation in the signed model

One can add a cuspidal correction **before** prescribing f.
If its signed spin j density in v is a_j(v), replace m₁ above
by m₁+a₁, requiring enough regularity for (1). Its scalar
average is zero. The new condition for a full gap is exactly

    a₂(v) − a₁(h+v) − a₁(h−v)
       = m₁(h+v) + m₁(h−v) − m₂(v),       0<v<V.                   (3)

For a simultaneous real even Hecke eigenmode normalized to
first Fourier coefficient one, the density at j is its j-th
coefficient times cos(rv), by the integral representation of
K_{ir}. Hence the left side for that mode is
[λ(2)−2cos(rh)] cos(rv) in the E73 Hecke normalization.
This identifies a scalar interpolation problem on an interval.
Actual frequencies and Hecke multipliers are required. The
existence argument for the zeta windows does not apply to those
multipliers without a new estimate. Even a successful solution
of (3) would only clear the signed gap. Higher continuum densities
and integer multiplicities would still require separate work.

## Replay and scope of checks

Run in the bootstrap environment with the AGENTS.md guard.

    python scripts/einstein_theta_tail.py
    python -m unittest tests/test_einstein_{theta_tail,radius}.py
    python scripts/review/e99/review.py

The [independent E99 replay](../scripts/review/e99/FIRST_VERDICT.md)
uses log-convexity and 128 panels. It gives a margin above
222,992,521. The [E97 grid review](einstein_grid_transfer_referee_20261226.txt)
confirms a slope at least 3.56×10⁻¹⁵ per step given the previously
derived spectral input. Neither constitutes a test of the new
interpolation by numerical approximation.
