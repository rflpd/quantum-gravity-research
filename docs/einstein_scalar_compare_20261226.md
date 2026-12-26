# Scalar differences require compensation

26 December 2026 · E90 · [Project Einstein](project_einstein.md)

**Conditional result.** Compare any two solutions of milestone 1.
Cancel common scalar primaries at the same dimension with multiplicity.
If a scalar difference remains, it has both signs and infinite support.
Even a finite scalar change with compensating losses cannot work.
There is no restriction here on how many nonzero-spin levels change.

**Finite extension.** If one spectrum has an extra scalar copy at
some 8≤Δ≤8.25, there must be a deficit relative to the other at
some 8≤Δ<15005.25. The deficit can be inside the first band.
Interchange the spectra for the reverse implication. This is a
bound on the location of some compensation. It neither fixes the
net multiplicity in the band nor proves infinitely many changes
of sign. The cutoff was chosen to make the error easy to bound.

These are restrictions on comparisons. No pair of full solutions
has been constructed. [E68](einstein_reconstruct_20261226.md)
assumed agreement above a spin cutoff. This result allows arbitrary
changes there. [E89](einstein_echo_20261226.md) left the scalar
sector unchanged and did not produce a positive spectrum.

## Setup and literature

Use the [E85](einstein_census_20261226.md) weight-zero trace with
√y, t=Δ−21/4, p=2π, common unit Virasoro vacuum, no extra currents,
integer spins, t≥max(g,|J|), g=11/4, locally finite positive integer
populations and thermal convergence at every y>0. Both traces obey
full modular invariance. Write B for their difference, μ for the
signed difference of their J=0 primary measures, and

    B₀(y) = ∫₀¹ B(x+iy) dx = √y ∫ exp(−pty) dμ(t).

The common vacuum cancels. Absolute convergence at each y justifies
the angular projection. B is globally bounded by modular reduction,
since it decays exponentially at the cusp. Its modular integral A
uses dx dy/y² over a fundamental domain.

The logarithmic scalar equation below has a direct precedent in
[Benjamin, Chang, Fitzpatrick and Ramella, eq. (3.43) and following discussion](https://arxiv.org/pdf/2505.18314#page=18).
The ordinary termwise high-energy integral there requires c<7 even
at the optimal radius. Our c=64 is far outside this regime. We
apply the transform to the **difference** and retain the angular
average inside the integral. We use a level-by-level logarithmic
sum only under additional assumptions proved sufficient below.
No claim of priority.

## Full scalar comparison

Integrate B against the Gaussian lattice sum

    Θ_s(z)=Σ_{c,d∈ℤ} exp(−πs² |cz+d|²/y),    s>0.

The lattice has unit area and its dual is a quarter-turn of it.
Poisson summation gives Θ_s=s⁻²Θ_{1/s}. If I(s) denotes the
integral, s I(s) is invariant under s↔1/s. Unfold the nonzero
vectors by their positive gcd d and primitive row modulo sign.
Both signs contribute. The zero vector contributes A. Thus

    I(s) = A + 2 Σ_{d≥1} ∫₀^∞ exp(−πs²d²/y) B₀(y) dy/y².       (1)

For s on a compact subinterval of the positive axis the lattice
sum is O(1+√y) on a fundamental domain, by summing a shifted
Gaussian then the remaining Gaussian in c. Logarithmic derivatives
of fixed order obey the same bound with slightly weaker damping.
This justifies unfolding and differentiating against B. It does
not justify splitting the integral into individual states at zero.

Suppose μ is one-signed, reversing B if necessary. Apply Tonelli
after angular averaging. For finite support the same step follows
by a finite sum. The Gaussian integral in y of each term gives

    I(s)=A+2L(s)/s,   L(s)=−∫ log(1−exp(−ps√(2t))) dμ(t).

This converges absolutely for every s>0 under either assumption.
Derivatives converge locally by using a smaller positive s to
absorb polynomial factors. Set D=s∂s and apply D³−D to sI(s)
at one. Odd derivatives vanish by inversion and the A term cancels.
Divide by two. The response per copy with z=p√(2t) is

    W(t)=Σ_{d≥1} (dz)²(3−dz) exp(−dz)/d
        = z² r [3(1−r)−z(1+r)]/(1−r)³,   r=exp(−z).           (2)

This is strictly negative even at the gap edge. A nonzero
one-signed difference contradicts the required zero.

For finite support one also has L(s)−L(1/s)=A(1/s−s)/2.
As s↓0 the logarithmic growth forces A=0. Hence L(s) is
exponentially small in 1/s. The coefficient of log s vanishes.
The remainder is analytic at zero, so flatness forces L to
vanish identically. Its leading large-s exponential would detect
the lowest net change, a contradiction. See the [isolated first
verdict](einstein_scalar_compare_referee_20261226.txt) for an
independent proof of both statements.

## A finite comparison without termwise convergence

This extension is a lead calculation. Return to (1) for arbitrary
μ. Applying the same derivatives **inside (1)** gives

    0=∫₀^∞ G(y) B₀(y) dy/y²,
    G(y)=Σ_{d≥1} (−24x+36x²−8x³) exp(−x),   x=πd²/y.

Put ε=1/25, b=ε/2, T=15000. Define the truncated per-copy response

    Wε(t)=∫_ε^∞ G(y) exp(−pty) dy/y^(3/2).

The [checker](../scripts/einstein_scalar_compare.py) bounds the
two errors as follows.

* At y<ε, x>1. Bound the polynomial by 68x³. Substitution in
  each integral and Σd⁻²<2 give ∫₀^ε |G(y)| dy/y² ≤
  S=(136/π) exp(−X)(X³+3X²+6X+6), X=π/ε. Reduce the full
  difference to height Y≥√3/2. Since √Y exp(−ptY) decreases
  there, |B|≤2U(0.86), using the [E47 primary bound](einstein_rank_20261226.md)
  and √0.86<1. This costs <1.80×10⁻¹⁰.
* For all y, |G(y)|≤200√y by x^k exp(−x/2)≤(2k/e)^k and
  Σ exp(−πd²/(2y))≤√(y/2). At y≥ε the omitted t≥T parts
  of both traces therefore cost at most
  400 U(b) exp(−pT(ε−b))/(pTε) < 3×10⁻¹⁰².

Thus |∫_{g≤t<T} Wε(t) dμ(t)| < 10⁻⁸. For the sign, G≤0
through y=a=π/4 because x≥4. At t=g the portion beyond a
has absolute integral ≤R=200 exp(−pga)/(pga). The part below ε
costs ≤S also for one copy since √y≤1. Equation (2) is valid
for the kernel of one copy. Hence the negative integral on [ε,a]
has magnitude ≥−W(g)−S−R. At t≥g this negative magnitude retains
at least the factor exp(−p(t−g)a), whereas the absolute cost
beyond a grows by at most this same factor. Consequently

    −Wε(t) ≥ [−W(g)−S−2R] exp(−p(t−g)a).

The bracket is positive, and through t=3 the right side exceeds
0.00028. Integrality means even a single net extra copy there
forces a compensating loss below T. The proof makes no sign or
growth assumption on μ above T beyond the original hypotheses.

## Controls and next use

Run python scripts/einstein_scalar_compare.py in the bootstrap
environment under AGENTS.md. A single scalar at the gap yields
W(g)≈−0.0010156121. For a nontrivial check take the difference
of the circle [lattices](einstein_cusp_20261226.md) at radii 2
and 1. Their origins cancel. Each radius R has two copies on
each scalar axis at t=n²R²/2 and n²/(2R²) for n≥1. These have
polynomial counting growth, outside our gap hypotheses but valid
for (2). Summing through 60 and bounding the rest geometrically
encloses zero within 1.2×10⁻⁷⁵. This checks the kernel, not the
finite extension. The next issue is an absolute scalar constraint
on one solution by subtraction of a known modular reference.
