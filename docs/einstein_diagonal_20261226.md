# Can the first hundred thermal equations fool us?

26 December 2026 · Project Einstein · E140–144

**Yes.** A positive continuous input with the protected count, the
E138 floors and the required high-spin populations passes all 100
thermal equations at once. It fails the full temperature symmetry.
Separately, an exactly temperature-symmetric family necessarily fails
positivity unless its exterior correction has variation above 2.26·10²³.
No all-support exclusion, full spectrum, CFT or gravitational result.

Use p=2π, a=21/4, g=11/4, α=p√10.5, β=p√6.5, t=Δ−a and j=|J|.
Counts are per signed spin. Vacuum V has weights 1,−2,1 at
−a,1−a,2−a on the diagonal. Put N=166000000000000000000.
The only protected primaries for E140's fixed-count test and E142
are N scalars at g. E144 releases this assumption.

## E140. How much of the leading image fits?

In [E121](einstein_occupation_20261226.md) use h=H and f=−F in
the normalized polynomial convention, with exp(−p(t−g)) included
when integrating. At g their values are +1,−1. The total required
moments are B≈2.38092·10²⁰ and −A≈−1.43515·10²⁰. Both tests are
nonnegative above 3 and their sum is nonnegative from g.

The [leading image](einstein_cusp_20261226.md) has density
L(X)L(s)/(Xs) against dt, X=√((t+j)/2), s=√((t−j)/2),
L(x)=cosh(αx)−cosh(βx). Integrate over every spin and t≥T.
With arbitrary low data, retaining a fraction λ of this measure
above 3 plus any positive remainder requires λ<0.42941 by the sum
test. With the fixed protected count, f alone gives λ<0.14667
for T=3 and λ<0.89953 for T=7. These are bounds on keeping a
component of a measure. They do not require a discrete spectrum
to have any density. At T=8 the entire leading image above the cut
plus the [E138 floor](einstein_blocks_20261226.md) throughout t>3
can satisfy both tests. Add uniform scalar packets of radius 10^-12
at 3.0001 and 4 with masses near 6.6933·10²⁰ and 3.17995·10²⁵.
The interval solve includes uncertainty in the actual floor integrals.
[E20](einstein_farey_20261223.md) already precludes this additive
tail at large odd spin under full modular invariance.

For each integer k=3,...,199 take t=k+z², 0≤z≤1. Use 80-point
Gauss–Legendre quadrature. On |z−1/2|≤1 we have |z²|≤9/4 and
Re z²≥−7/8. For k±j≥1 the reciprocal square root factors are
bounded by 4. At j=k cancel the zero denominator with the Jacobian
analytically. The product including Jacobian costs at most
192 exp(p√(21(k+9/4))) per sign by Cauchy–Schwarz on |X|+|s|.
Multiply by the shifted absolute polynomial and exponential caps.
Taylor at 1/2 through degree 159 costs at most 4·2^-160 times
the disk cap in the integral minus the rule. From 200 use the
[E139](einstein_blocks_20261226.md) tangent argument with density
≤2 exp(p√(21t)) per dω. Combined absolute errors are below 10^-9.

## E141–142. A single control for all 100 odd Laguerre tests

Moving the 49 double roots in the order-100 lower test gave only
a numerical change to about 1.43672·10²⁰. We used the root search
to find packet centers instead. With g and 3.1 fixed, solve for
weights on their Laguerre columns and the 49 value and derivative
pairs, starting from E15. Add each derivative weight divided by
its value weight to the node and repeat. The final decimal centers
in the code serve as exact inputs. Splitting by ±0.003 gave a
negative weight in the pilot. Use ±0.05 and add 3.01 and 3.11.

For every spin take k=max(3,j), v=t−k>0. Use density against dt

    [10^9 + C_j cosh(α√v)
     + 1_{j≥11} exp(α√j) L(√(v/2))/√(2j)] / √v,

where C_j=10^-6 for j≤3 and 10^-7 exp(α√j)/(j+1) otherwise.
All terms are locally integrable and the growth is thermally summable.
The [independent review](einstein_fluid_referee_20261226.txt) verifies
both floors per dω and the E59 and E132 mass windows. The last term
alone gives the E134 limiting density after division by W. The two
other terms vanish in that normalization on each fixed interval as
j increases.

Write y=(1+x)/(1−x). For each term cosh(b√v)/√v the generating
function for the moment columns is

    √(π/p) exp(pg−pky+b²/(4py)) / √(1−x²).

Indeed integrate the Gaussian in √v and multiply by exp(pg)/(1−x).
For |x|=1/10, Re y≥9/11 and Re(1/y)≤11/9. The sum for j≥K=320
at any order through 199 is bounded by

    8·10^199 exp(pg+11α²/(36p)+α√K−9pK/11)
      / (1−exp(α/(2√K)−9p/11)).

This follows from Cauchy's estimate and tangency of √j. The factor
8 covers both signs and all components since 10^9<exp(α√K).
Solve the 100 odd rows including vacuum, N and this background
for masses of uniform scalar packets with the 100 centers above.
Enclose each average by the Laguerre recurrence over its whole
interval. The first 270-decimal radius attempt lost signs for 26
weights. At radius 10^-490, 580 digits and K=320 all weights are
strictly positive. This proves existence for the finite system.

For the unscaled thermal sum Z, y exp(−pa/y) Z(y) tends to zero
instead of the required one. The spin sum of the C term contributes
at most O(√y log(1/y)) after normalization. The edge term loses
an exponential factor exp(−pa/(4y)) up to powers. The independent
review derives both estimates. No finite compact packets can fix it.

## E143–144. A necessary repair cost at all temperatures

Let H have kernel p J₀(2p√(tu)) against dt, with I₀ for negative
tu. Consider μ=HV+(I+H)σ with any finite signed seed measure σ
on [0,∞). The Laplace transform of Hδ_u at py is exp(−pu/y)/y
by the Bessel series, with the finite signed extension justified
by |J₀|≤1. Thus V+μ has exact temperature symmetry. Require μ
positive and supported at t≥g. No spin assumption is used.

Put A=[0,3], E=(3,∞), w=1_[3.15,3.25]. Solve for q on A with
q=H(w−q1_A) there. Write ψ=w−q1_A and F=Hψ. Interval results give

    q≤0 on [g,3],       ∫F dV < −6.20·10²³,
    p²∫tψ² dt − ∫_A t(q′)²dt <68.

Then ψ≥0 on the physical support and ψ+F vanishes pointwise on A.
Consequently

    0 ≤ ∫ψ dμ = ∫F dV + ∫_E (w+F) dσ.

This excludes all seeds confined through 3 with any allowed low
population. In particular a lift prescribing low data supported on
[g,3] and no exterior seed forces negative mass in the w interval.
The same invertible band equation gives such a signed lift by
subtracting the vacuum and prescribed images on A.

Planar Plancherel at t=|x|²/2 gives ∫_E F²=0.1 and
∫_E t(F′)²<68 by the Fourier gradient identity. Integrating (F²)′
to infinity yields |F(t)|²≤2√(6.8/t) outside A. Thus the exterior
seed has variation >2.26·10²³ and, if absolutely continuous, density
L² norm >9.80·10²³. The [independent conditional check](einstein_hankel_referee_20261226.txt)
derives stronger constants. No assumption that a general solution
has a finite seed is warranted.

### Interval verification

Use x=t/3. Truncate H to n=156 powers with coefficients
d_i=p(−9p²)^i/(i!)² in (tu/9)^i. The matrix on the band is
δ_ij+3d_i/(i+j+1). To bound its inverse on all continuous inputs,
first apply the truncated kernel to the input, solve for the
polynomial correction and subtract it. The norm costs at most
1+3 max|d_i| times the sum of absolute inverse entries with the
1 added separately. The omitted geometric kernel tail T(X) uses
|tu|≤X. The operator error is ≤3T(9). The resolvent bound in
the code gives sup error <10^-60. Differentiating the omitted
series on A costs ≤(n+1)/3 times its tail cap since the successive
ratio is below 1/2. The full kernel derivative costs ≤3p³ by the
J₀ angular integral on the band. The derivative error is <10^-55.
For the vacuum use the continued kernel tail up to a·3.25 and
charge the band solution error separately by 3p exp(2p√(3a)).
The signed polynomial test uses positive transformed coefficients
on [g,3]. Integrate the squared polynomials exactly with Arb balls.

Exploratory signed steps on [5,9] failed a sampled linear program.
For larger bands 5 through 8, nulling a few exterior values could
still leave large negative oscillations between them. These are
failed searches. They establish no additional exclusion.

## Replay

Use [the setup and commands](../CLAUDE.md) and run
`python scripts/einstein_leading.py` for E140. Three targeted tests
passed. Internal reviewers checked the stated parts independently.
The two higher level implications still require full angular
invariance and an independent check of all numerical inputs.
