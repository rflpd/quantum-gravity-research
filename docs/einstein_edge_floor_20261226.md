# A uniform high-energy lower bound with a computable cutoff

E108–109 · 26 December 2026 · [Project Einstein](project_einstein.md)

**Conditional result.** We give an explicit signed modular
construction with a unit cL=cR=64 Virasoro vacuum, integer
spins and nonvacuum support t=Δ−21/4≥max(11/4,|J|).
Its density is positive uniformly for t≥37, or Δ≥42.25.
The construction fails positivity at low energies and has
continuous weights. The cutoff is sufficient and may be loose.
This is a different solution from E107. It cannot establish a
spectrum of states or anything about physical black holes.

The argument starts with E109's high-spin correction, gives
the uniform bound for a family of compact changes, then checks
the E108 compact correction against that bound. The inputs
include the continued modular kernel and the E28 error analysis.

## A modular correction with many vanishing moments

Use the signed-spin convention and the fixed c=64 modular vacuum
completion M of [E69](einstein_cusp_20261226.md). Set p=2π,
α=p√10.5, β=p√6.5, t=Δ−21/4. All densities below are relative
to dω_J=dt/√(t²−J²). Use [E107's](einstein_edge_transport_20261226.md)
Poincaré construction with the following new seeds. For **each**
signed spin k with j=|k|≥23 let

    w=1/4,   n=700+ceil(21√j),   u=j+w b²,   0≤b≤1,
    dν_k=√(2w/j) exp(α√j)/(20 n^(5/2)) · P_{2n}(b)/P_{2n}(0) db.

Here P is the Legendre polynomial with P(1)=1. Instead of a
move over exponentially shrinking intervals, we cancel many
moments on one fixed width. Orthogonality and evenness give
∫(u−j)^m dν_k=0 for every 0≤m<n. The total variation V_j is
bounded by exp(α√j) since |P|≤1 on the real unit interval
and |P_{2n}(0)|=binom(2n,n)/4^n ≥ 1/(2√n). The last inequality
follows by induction since (2n+1)/(2n+2)≥√(n/(n+1)).

At transformed height Y the seed trace per sign, including √Y,
costs ≤√Y V_j exp(−pYj)(pwY)^n/n! by Taylor remainder. Using
exp(pYj)≥(pYj)^(n−1)/(n−1)! bounds this by
pw Y^(3/2) V_j (w/j)^(n−1)/n. The coefficient of Y^(3/2)
is summable since w/j<exp(−1) and α<20.4. E107's lattice
argument gives locally uniform absolute convergence after each
seed integral. Identity variations converge at every positive
height.

For the nonidentity density D_J use E107's single-seed transform
Φ. The m-th derivative of cos √x on x≥0 costs ≤m!/(2m)! by
differentiating its first derivative −½∫₀¹ cos(r√x)dr. By the
product rule and √(t+J)+√(t−J)≤2√t, the Taylor remainder
after the cancelled moments bounds the kernel integral by

    V_j (4p² t w/q²)^n/(2n)! ≤
        exp(−700−0.6√j) q^(−2) (11² t) exp(11√t).

Indeed p√e<11 and one can drop the first two factorial factors
and sum the remaining exponential series. Sum over both signs
and q with |S|/q≤1, using Σ_{j≥1} exp(−0.6√j)≤2/(0.6)². Thus

    |D_J(t)| ≤ 10^(−290) t exp(11√t).                           (1)

The same bound applies to the absolute sum after grouping each
seed. Substituting r=√(t²−J²) gives t dω_J=dr. Absorb exp(11√t)
into half of any fixed thermal damping, then use t≥(|J|+r)/√2
to integrate and sum. Hence the transformed series has finite
thermal variation, no edge or origin atom and converges on both
sides of every modular identity. The [image review](einstein_legendre_images_referee_20261226.txt)
checks this independently given the single-seed formula.

## Lower bound before the low-band repair

Write x=√t, N=701+21x, H(t)=exp(αx)/N^(5/2).
For j=|J|, s=√((t−j)/2), X=√(j+s²), D=α(X+s) and
L(y)=cosh(αy)−cosh(βy), the leading M density is 2L(X)L(s).
By [E106](einstein_signed_gap_20261226.md), (1) and E69, the
absolute error from the other M terms and the new images is at most

    4 exp(D/2)+4+8000√j+8α² t exp(D/3)+10^(−290) t exp(11x).

The hyperbolic-product estimates hold for every j, including j=0
where the continued term is absent. Use D≤α√2 x to bound this
by 0.00003 H for t≥23. Each normalized term is decreasing
since the positive part of its logarithmic derivative in x is
at most 4.5/x and the decay rate is at least α(1−1/√2)>5.

* Outside a direct packet at t≥23 we have t−j≥1/4, including
  j≤22. Since exp(−αy)L(y) is a product of two increasing
  positive factors divided by two, it exceeds 0.3 at s≥√(1/8)
  and 0.4 at X≥1. This gives at least 0.24 exp(D).
* Within a packet, dω_J=√(2w) db/X. The direct density is

      (X/√j) exp(α√j)/(20 n^(5/2)) · P_{2n}(b)/P_{2n}(0).

  Here 1≤X/√j≤1.01, n≤N and exp(α√j)≥exp(αx)/2 since
  x−√j≤1/(8√j). For 0≤b≤1/(4n) the polynomial ratio is
  at least 3/4. Indeed the series in b² starts at 1 and the
  ratio of successive absolute terms is

      (2n−2i)(2n+2i+1)b² / ((2i+2)(2i+1)) ≤ 3/16.

  This follows directly from the Legendre differential equation.
  Thus the addition alone exceeds 0.015 H.
* For 1/(4n)≤b≤1 the absolute direct density is at most
  0.101 exp(α√j)/n². Since L(s)≥8π²s² and s²=b²/8,
  the leading term is at least 0.45 exp(α√j)/n². The difference
  again exceeds 0.015 H.

So the sum of M and the high-spin correction has density
**at least 0.01 H for t≥23**, including both sides of each
packet endpoint in the sense of lower limits. There is no
extra atom. The [isolated sign review](einstein_legendre_edge_referee_20261226.txt)
checks this with a second estimate for the central lobe.

## Stability under compact repairs

For an additional compact seed σ supported at 0<u≤9, |k|≤2,
|k|≤u, apply the repair operator R and threshold functional
of [Chang, Liu and Ma, (3.4)–(3.7) and Appendix A](https://arxiv.org/pdf/2609.39930v2#page=16)
using the [E28 normalization](einstein_repair_20261223.md).
For every t>9,

    |(Rσ)_J(t)| ≤ 6000 √t ‖σ‖TV.                                   (2)

The cosine product minus one is bounded by min(2,2p²tu/q²).
Including the outer factor two, comparison with the integral
from zero to infinity gives 8p√(tu). The scalar addition costs
≤36√t. At jk≠0 use the Selberg divisor identity (A.17) and E69's
|Z_{J,1}(1/2)|≤1200√j with both signs. At |k|≤2 the continued
term costs at most 2400(√2+1/√2)√j. Their sum gives (2).
There is no direct compact seed above 9. This bound and E75
also imply absolute thermal convergence of the additional
measures, including at the scalar origin by the √t bound
on the induced continuous density.

In particular a budget **‖σ‖TV≤6·10³⁹** leaves a density of
at least **0.005 H for t≥37**. The machine check uses the
unrounded pre-repair bound of 0.015 H before all errors.
The (2) cost divided by H at 37 is below 0.00711 and decreases
thereafter. This is a reusable sufficient condition for changes
within the same budget. No bound on the size of an arbitrary
solution of modular crossing follows from it.

## E108 · A concrete solution inside the budget

We use the earlier 675-dimensional inverse as a **certified
approximation to an infinite operator**. The statements below
are conditional on the arithmetic continuation, input tables
and truncation estimates of [E27–30](einstein_repair_20261223.md).
They do not use the non-effective interpolation of E105.

Clear all 0<t≤3 after adding the new images, retaining only
h=166000000000000000000 scalar copies at g=11/4. In the notation
of E28 write P=I+R_band, l=P⁻¹M_band, L(u)=P⁻¹R_band(·,u),
d=P⁻¹D_band, c the threshold functional, t₀=−c(l),
ζ(u)=−1−c(L(u)). Add an external scalar seed λZ(u)du/u on
[6,9], where Z=ζ_N is the *finite* E28 threshold polynomial
(order 225, unrelated to N(t) above). Use the exact price

    λ = (6−t₀−hζ(g)+c(d)) / ⟨ζ,Z⟩,     ⟨a,b⟩=∫₆⁹ ab du/u.

Then the combined compact seed σ consists of the h copies,
the external seed and the negative of this band density

    l + h L(g) + d + λ ∫₆⁹ L(u) Z(u) du/u.                       (3)

Applying the full modular completion of σ cancels the band by
the inverse identity. The scalar atom is exactly
−6+t₀+hζ(g)−c(d)+λ⟨ζ,Z⟩=0. No other edge atoms occur.
The direct vacuum is unchanged. This uses a fixed polynomial
profile with the true normalization, so no omitted tail is
declared to be zero.

In the E28 weighted sup norm with z₀=√(t/3) and z₁=z₂=1,
(1) gives ‖D_band‖<10⁻²⁸⁰. Since ‖P⁻¹‖<2·10⁴⁵,
‖d‖<2·10⁻²³⁵. This costs less than 10⁻²⁰⁰ in the numerator
because ‖c‖<17. The E28 errors in t₀, ζ are below 10⁻⁵⁰.
The finite norm squared ⟨Z,Z⟩ lies between 2·10⁻³² and
3·10⁻³², so replacing ⟨ζ,Z⟩ by this norm squared requires
less than 3·10⁻⁶⁶ radius. The enclosed price numerator has
magnitude below 7·10⁹. The direct anchor variation is bounded
by |λ|‖Z‖₂<4·10²⁵ by Cauchy–Schwarz since log(3/2)<1.

For the truncated part of (3) without d, write the normalized
coefficient column B+λA. Integrate its square against dω/z
with both spin signs. For scalar powers (t/3)^(p/2) and
(t/3)^(q/2) this Gram entry is 2/(p+q−1). Spinning entries
are those of E28. With W this matrix the squared integral is

    BᵀWB + λ (2 AᵀWB + λ AᵀWA) < 3.3·10⁷⁸.

This expression keeps the uncertain common multiplier outside
all matrix products. The earlier trial folded its uncertainty
into every coefficient and lost precision. Both intervals
straddled zero. Taking the square root of the entire interval
gave an invalid result. The exact integral is nonnegative so
use the upper endpoint only. Since ∫z dω<8, Cauchy–Schwarz
gives variation below 5.2·10³⁹. A second evaluation with the
coefficient center and separate absolute radii gives <1.8·10³⁹.
We retain the first bound for the certificate.

The correction to that variation from restoring the tails and d
is below 8[2·10⁻²³⁵+2·10⁻⁵⁷(1+h+4·10²⁵)]<7·10⁻³¹.
Adding the two direct terms gives **‖σ‖TV<6·10³⁹**.
The [static review](einstein_seed_norm_referee_20261226.txt)
takes the E28 inputs and the finite solve as given.

### A negative control that survives

For the original E29 profile ζ/⟨ζ,ζ⟩ at this h the signed scalar
mass on (3,3.05] is below −10²³. Changing to Z/⟨ζ,Z⟩
changes the unit profile by less than 10⁻¹⁷ in L². Indeed
subtract the numerators first, using ‖ζ−Z‖₂<10⁻⁵⁰, then the
reciprocal denominators, each original denominator >10⁻³²
and their difference <3·10⁻⁶⁶. The E28 unit input observation
b for this mass has norm <2·10¹³. Hence the profile change
costs <2·10⁶ in mass including the price. The price change
from d costs <10⁻²⁰⁰ times 2·10¹³ times 2·10¹⁶.
On (3,3.05] the direct D and the response to −d together
cost less than 10⁻²²⁰ using (1) and the kernel estimate in (2)
for the induced part alone. Thus the new solution still has
mass **below −9·10²²** in that interval.

The lower bound above 37 is compatible with this failure.
It controls the exterior while testing alternative compact
seeds. It does not imply that the remaining continuum can be
replaced by integers or that any low-energy repair succeeds.

## Replay

With AGENTS.md guard and watcher active, from the repository root
using the pinned bootstrap environment and assertions enabled,

```bash
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_seed_norm.py
python scripts/einstein_edge_floor.py
python -m unittest tests/test_einstein_{edge_floor,repair,signed_gap,theta_tail,cusp}.py
```

The [675-row replay](einstein_seed_norm_replay_20261226.txt)
took 130.05 user CPU seconds. The earlier two passes used
146.05 and 138.49. Use E28 for independent table generation.
The quick tests check constants, failed controls, small exact
moment examples and basis factors. They skip the large solve.
The [next test](einstein_anchor_cost_20261226.md) gives a lower
bound on the cost of leaving the failing example.
