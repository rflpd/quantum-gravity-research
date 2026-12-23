# Testing the first published replacement at c=64

23 December 2026. Use [Chang, Liu and Ma v2](https://arxiv.org/pdf/2609.39930v2)
(CLM), Sections 2–5, with a=(c−1)/12=21/4, B=3 and t=Δ−a.
The [earlier band analysis](einstein_repair_20261223.md) concerned
short starting cells. Here the first step is exactly the scalar
row of CLM Table 1, fixed-cutoff branch, U=3072. The cell is
(3,V] for some V in [3072,3073], moment degree k=126 in √t and
repair cutoff B₀=6148. Counts refer to primary copies.

**Decision.** The local moment problem succeeds. The explicit
choice of nodes violates a necessary thermal inequality. Even if
we change that choice and update every initial spin row together,
a modular repair with this initialization and protection cutoff
must leave negative spectral weight at higher energy. This stops
the positive intermediate construction at 64. It leaves the
general existence question open.

## E31. The first moment problem is feasible

A concrete starting example has 166000000000000000000 scalar
copies at t=11/4 and no other primaries through 3. We allow more
generally **any** retained band population in [11/4,3] on allowed
spins with total ≤1,027,686,414,889,880,877,018, the necessary
[E15](einstein_clear_20261223.md) upper bound including t=3.
Use exactly the CLM clearing, insertion and anchor at B=3.
A generalization to multiple insertions uses linearity of (3.29).
Scalar observations depend only on the spin-even projection.

### Bounds on the initialized density

Here are explicit costs inherited from E28–30. In the weighted
supremum norm their enclosed clearing solution, response to a unit
band atom (including the edge), and response to a scalar anchor
input in [6,9] are each bounded by 2·10⁷². This includes the
perturbation error. The measure of each such inverse density in
total variation is below 16·10⁷². The threshold functional on
densities has norm below 17. Direct atoms contribute at most four
in absolute threshold. Thus the coefficient multiplying the unit
anchor in the full correction is below 10⁹⁵ in absolute value.
The anchor uses ζ with |ζ|<10⁷⁴ and N>10⁻³², so its external
seed ζ/N has total variation at most 1/√N<10¹⁶ by Cauchy–Schwarz
on [6,9] with du/u. Its pointwise density is below 10¹⁰⁶.
Including the inverse of this seed, the total correcting seed
has variation below 10¹⁹⁰, support in 0<t≤9, and direct exterior
density below 10²⁰⁵ relative to dt/t. All these bounds are loose.

Write p=2π and A(t)=2p√(at). For scalar output the continued
arithmetic term vanishes. By |S|/m≤1 and
|1−cos x cos y|≤(x²+y²)/2, the correcting kernel is bounded by
2p²tu ζ(2)+12√(tu), for seed energy u. This is below 4·10⁶
through t=3073. The complete correction C, including its direct
part, satisfies |C|≤2·10²⁰⁵ on the cell.

The scalar MWK terms are nonnegative individually after grouping
the four vacuum seeds at each m. Indeed let f=cosh(p√(at)/m),
g=cosh(p√((a−2)t)/m). The m term is

    (2/m) [φ(m)(f−g)²+2(φ(m)−μ(m))(fg−1)],

where φ and μ are the totient and Möbius functions. This keeps
the subtracted constants of (3.7). At m=1 and √t≥45 we have
g≤exp(p√(at))/4 and f≥exp(p√(at))/2. The scalar density from
that term alone exceeds exp(A(t))/8>10⁵⁶¹. For an upper bound,
cosh x cosh y−1≤(x+y)² exp(x+y)/2 for x,y≥0. Summing m≥2 gives
at most 4 A(t)² exp(A(t)/2). Together with m=1 the bound on the
cell is 2·10⁷ exp(A(t)) since A<1600.

### Endpoint and every nonnegative polynomial

The density is strictly positive throughout [3072,3073], adding
more than one unit of mass. For any endpoint V in this interval
write u=√t and s=(u−√3)/(√V−√3). For a nonnegative polynomial
f(s) of degree ≤126 let P be its maximum and H its maximum on
45≤u≤55. Expand in Chebyshev polynomials of x=(u−50)/5. On
that slice the coefficients have absolute values ≤2H by
orthogonality (≤H for the constant). On the full interval
|x|≤10 gives |Tᵢ(x)|≤20ⁱ by the hyperbolic cosine formula. Thus

    P ≤ (1+2 Σᵢ₌₁…₁₂₆ 20ⁱ) H.

On the slice |df/du|≤DH with D=(2/5)Σᵢ₌₁…₁₂₆ i² by the
Chebyshev derivative bound. From a maximum there is a one-sided
interval of length 1/(2D) where f≥H/2. Its contribution to
∫f dt/t is at least H/(110D). Dropping the rest of the positive
vacuum term and charging the entire possible correction gives

    Λ(f) ≥ 10⁵⁶¹ H/(110D) − 14·10²⁰⁵ P ≥ 10³⁸⁰ P.

In particular the mass at V=3072 is positive. Continuity and
strict increase on the endpoint interval allow (4.3), taking M
to be the ceiling of that mass. The variation of f is ≤126P by
counting its monotone pieces. This proves (4.6). Proposition 4.1
supplies a replacement with positive integer multiplicities with the prescribed
moments. It gives no exterior bound at this charge.

## E32. The explicit tie-breaking rule cannot work here

Put h=1/(64M·127³). Subtract 10³⁷⁰ evaluations at h from Λ.
The residual functional still dominates the variation for every
nonnegative polynomial and has positive integer mass M′. Apply
Proposition 4.1 again. Its nodes lie above h because h′>h.
Prepending 10³⁷⁰ copies of h therefore gives a sorted member of
(4.8). The lexicographically least member must have at least
that many copies of its smallest allowed coordinate. They give

    3 < t* = (√3+(√V−√3)h)² < 3.01.

The protected updates (4.14)–(4.16) keep all these atoms. On
the imaginary axis S symmetry forces the derivative at y=1 to
vanish. For the reduced partition function the negative derivative
of √y exp(−pyt) gives K(t)=(pt−1/2)exp(−pt). It is positive
throughout the allowed nonvacuum region, and K(t*)>10⁻⁸.
The vacuum √y exp(pay)(1−exp(−py))² has derivative <10¹⁷.
Absolute thermal convergence justifies differentiation by
domination at a smaller height. The protected copies alone cost
more than 10³⁶². This excludes that selector even if arbitrarily
large later repairs are permitted away from the protected atoms.

## E33. Exterior cost of that selector

Let ν denote the entire modular change including its exterior.
For this vacuum-free difference ∫K dν=0. The starting scalar
cell contributes less than 10²¹¹ in absolute K variation by
A(t)−pt≤pa and the two density bounds above. The change in the
exterior must therefore cancel at least 10³⁶²−10²¹¹.

Use dωⱼ=dt/√(t²−j²), summed over signed spins. On each shell
[n,n+1] for integer n≥3 the total reference measure is at most
2(2n+3). The endpoint spin integrates to acosh(1+1/n)<2 and
all smaller spins cost less. Suppose the exterior density obeys
(5.3) with coefficient ε and envelope exp(7√(at)). For integer
b and t≥b, put d=py−7√(a/b). For the cases below d>0 and

    tail(y,b) = 2(2b+3) exp(−db) / [1−(1+1/b)² exp(−d)]

bounds the envelope integral with thermal weight exp(−pyt).
This sums the shell bounds by a geometric majorant. For K at
y=1 include a further factor p(b+1) in the numerator, already
allowed in the ratio. At b=6148 this bound is below 10⁻¹⁶¹⁹⁰.
Thus ε>10¹⁶⁵⁰⁰ for the lexicographic step.

## E34. A positive test for every choice of replacement

Let X=exp(−p(t−3)), v=exp(−6π), and define

    η = v√(14/13) − v²√(14/12) > 0,
    W(t) = X¹² − X¹³ + ηX¹⁴ = X¹²(1−X+ηX²).

On the whole cell W>0. The initialized signed scalar measure μ₀
satisfies **∫cell W dμ₀ < −4·10²⁰** uniformly over the band inputs
above. Hence for every positive replacement Q, the change from
μ₀ to Q has W integral greater than 4·10²⁰. No moment condition
or integrality on Q is needed for this implication.

### Enclosing the integral

Use the [E28–30 operator and perturbation analysis](einstein_repair_20261223.md)
with the output row changed to Xʸ integrated from 3 to infinity.
For λ=py the √t slot is √(π/λ) exp(3λ) erfc(√(3λ)).
For the tⁿ slots I₁=1/λ and Iₙ=(3ⁿ⁻¹+(n−1)Iₙ₋₁)/λ by parts.
This integrates the kernel series with an absolute remainder.
For λ≥24π take λ₀=24π and H=16π²·9. Bound the weight by
exp(−λ₀(t−3)) on t≥3, then extend each positive majorant
integral to zero. The omitted scalar terms cost at most

    Σ_{n≥225} 1000 exp(3λ₀) Γ(n) (H/λ₀)ⁿ / (2n)! < 10⁻¹⁷⁵

by the E28 coefficient bound and ratio <H/(900λ₀). The
calculation checks the same 10²¹ observation norm and 10²⁶
squared response norm bounds needed for those perturbation
radii. The table omits the direct anchor. Its absolute integral
is below 10¹¹¹ exp(−72π)<10¹³ per height since it starts at 6.
The extension beyond V costs less than one per height. Indeed
A(t)≤t for t≥3072, each regular vacuum term is bounded using
cosh(A/m)−1≤(cosh A−1)/m², and the correcting kernel grows
at most linearly there. Together they are below 10²⁰⁰ t exp(t)
relative to dt/t.

Use just y=12,13,14 from the nine exposed heights 12 through
20. Combine the signed coefficients **before** bounding interval
maxima on the same 256 subintervals as E30. The intercept is
approximately −1.33477983861·10²¹. Upper responses per added
copy for |J|=0,1,2,3 respectively are −0.0276, 0.844944,
0.549188, 0.000039. Charging the full count cap, the largest
positive upper response, and 4·10¹³ for the omitted contributions
gives an upper bound below −4.66·10²⁰.

## E35. Modular comparisons at a common image height

Take even projection in spin throughout. For a signed change ν
with finite absolute thermal mass at every height, write

    Fν(x,y) = √y Σⱼ cos(pjx) ∫ exp(−pyt) dνⱼ(t).

This is the average at x and −x, so modular S still acts by
(x,y) ↦ (−x,y)/(x²+y²). First assume ν is modular, equals
Q−μ₀ in the scalar cell, and is otherwise supported at t>b
for a protecting cutoff b≥V. Put

    d₁₂=v√(13/12),   d₁₃=−1,   d₁₄=1−d₁₂,
    L=exp(39p)/√13.

Choose xᵧ=√(y(14−y)). The S images all have height 1/14.
Take the sum of the three modular differences weighted by Ldᵧ.
On the image side the protected scalar contribution cancels
because Σdᵧ=0. On the original side it equals ∫W d(Q−μ₀).
Consequently the exterior must cover the entire E34 deficit.
Since Σ|dᵧ|=2, both heights are ≥1/14 and their square roots
sum to <10, a density bounded as in E33 requires

    4·10²⁰ < 10 · 2 · exp(39p) ε tail(1/14,b).

At 6148 this implies ε>10⁵⁵⁹. Bounding the support from below
by 3072 instead still gives ε>10¹²⁰. This rules out rescue by
moving just the protecting cutoff anywhere down to V.

## E36. Allow simultaneous changes on every initial row

Allow other arbitrary signed changes at 0<|j|≤15 below the
cutoff, keeping the same scalar change. In particular the sum
of the 31 initial updates in Table 1 has this form. For
0≤i,ℓ<32 set

    yᵢ = 14−i/4,  qℓ = 14+(27ℓ+5)/D,
    xᵢℓ = √(yᵢ(qℓ−yᵢ)).

The image has height 1/qℓ and angle −xᵢℓ/(yᵢqℓ). Solve for
weights wᵢℓ with these constraints for 0≤j≤15, setting d=0 at
all other original heights.

    Σℓ wᵢℓ cos(pj xᵢℓ)         = d(yᵢ) 1{j=0}   for each i,
    Σᵢ wᵢℓ cos(pj xᵢℓ/(yᵢqℓ)) = 0              for each ℓ.

For each row solve for its first 16 weights in terms of the last
16. Set the last free weight to zero. The final image constant
equation follows by summing the original constant equations and
using Σdᵧ=0. Solve the remaining 511 equations by Arb interval
linear algebra. Invertibility and finite solution bounds are
required, since a small residual would leave arbitrary protected
spin contributions. With D=1031, qℓ<15 and the sum of absolute
weights is <2·10⁶⁷ (approximately 1.934153·10⁶⁷).

The weighted differences multiplied by L leave precisely the
same scalar contrast. In E35 replace 2 by 2·10⁶⁷ and 1/14 by
1/15. The necessary ε is above 10⁴¹² at 6148, and above 10¹³
even using 3072 as lower support bound. CLM (5.5) would give
a total ≤1/8. This fails before the later tail stage.

## E37. Even an unrestricted exterior must go negative

Now remove (5.3) altogether and keep the actual cutoff T=6148.
Require positive replacements on the changed regions below T.
The spin-even change is supported at t>3 and has finite absolute
thermal mass. Use D=9001 for the joint comparison. Arb gives
Σ|w|<2·10⁹⁸ (approximately 1.367597·10⁹⁸), now with qℓ<14.1.
Write (b,C)=(1/14,2) for scalar alone or (1/14.1,2·10⁹⁸)
for the joint case. Put r=0.03 and let Vₜ denote absolute
variation of ν above T weighted by exp(−prt). For every height
y≥b the exterior contribution to |Fν| is bounded by

    √y exp(−p(y−r)T) Vₜ ≤ exp(−p(b−r)T) Vₜ,

since 1/(2b)<pT and b<1. The contrast forces

    Vₜ > 4·10²⁰ √13 exp(p[(b−r)T−39]) / (2C).

Real S at r gives a vanishing ν integral with kernel
exp(−prt)[1−exp(−p(1/r−r)t)/r]. The bracket lies between 1/2
and 1 on this support. Hence the positive thermal mass is at
most twice the negative mass. At least Vₜ/3 must occur as
negative mass somewhere. On changed regions below T the negative
part of ν costs at most the initial positive mass there. Above
T it can be offset by at most the initial positive mass there.
Using even twice the following full initial allowance, we get

    ∫_{t>T} exp(−prt) d(μ+ν)⁻ > 10⁶⁰⁸   for the scalar step,
                               > 10⁵⁰²   for the joint step.

The measure here includes both spin signs after even projection.
This is a statement about a signed intermediate spectrum. Later
changes could still remove the negative part.

### Initial thermal allowance in E37

Here is an effective bound using CLM's canonical continuation. For
t>3 the even initial measure has no direct atoms. The retained
atoms at t=3 are unchanged and excluded throughout this estimate.
The only direct exterior seed is the anchor density. We claim

    |ρⱼ(t)| ≤ 100 exp(A(t)) + 10²¹⁵ (1+t)³

relative to dωⱼ. For the four unit vacuum seeds the sum of
absolute hyperbolic arguments is ≤A(t)/m by Cauchy–Schwarz,
since −t′≤a and |j′|≤−t′. Each regular kernel costs at most
2ζ(2)(cosh A−1). For physical seeds of energy u the regular
kernel costs ≤300tu by the cosine estimate and |j|≤t, |j′|≤u.
The added constant of (3.9) costs at most 12√(tu).

For completeness, the continued arithmetic part can be bounded
without estimating an unspecified implied constant. Use CLM
(A.6), (A.9), (A.12) and the even average of the canonical
unit seed P at (t′,j′)=(1,1), divided by √y. Write

    F(x,y)=B(x,y)+2Σ_{k≥1}Dₖ K₀(2πky) cos(2πkx),
    Dₖ=Z_{k,1}(1/2)+Z_{−k,1}(1/2).

Here B includes the direct term, threshold 2 and regular kernels.
With w=√(t²−j²), t dωⱼ=dw and 2t≥w+|j|, so for y≥1/2

    |B| ≤ 3 + 300/(πy) [1+2/(exp(πy)−1)] < 320.

Let M₀=sup |Dₖ|K₀(πk), finite by Fourier extraction at height
1/2. At that height |x|≤1/2 maps to 1≤Y≤2, with normalization
factor √(Y/y)≤2. The integral formula gives K₀(u+v)≤exp(−v)K₀(u)
for u>0,v≥0. Extracting a complex coefficient at height 1/2 gives

    M₀ ≤ 320 + 2[320 + 2M₀/(exp(π)−1)],  so M₀<1200.

Hence |F|<600 on the fundamental domain (Y≥√3/2). Reduction
from y=1/k has Y≤k by the modular height formula, so
|F(x,1/k)|≤600k. The direct and regular terms of that kth
coefficient cost at most 1+300k/(2π). As
K₀(2π)≥exp(−2π cosh 1)>exp(−10), |Dₖ|<2·10⁷ k.
Use even projection before taking absolute values. For nonzero
j,j′ the divisor formula (A.17) therefore bounds the arithmetic
part by 10¹⁶ |jj′|³ ζ(6), using a deliberately weaker cubic
estimate. It vanishes for either spin zero. Combining |j′|≤9,
the E31 seed variation and direct bound gives the claimed envelope.

Sum by the same integer shells as E33. Up to 30000, the weighted
exponential has maximum exp(pa/r) by completing the square.
Beyond that point use rate pr−4π√(a/30000)>0 and sum geometrically.
For the polynomial part use
2(2n+3)(n+2)³≤64(n+1)⁴≤64·24 binomial(n+4,4).
The total initial absolute thermal mass above 3 at r is below
1.23·10⁴⁸⁹, within the allowance 10⁴⁹⁰.

## Reproduction and limits

Use the E28 replay to regenerate the Niebur input for a full
check of the upstream data. With python-flint 0.9.0, assertions
enabled, a live guard and the project watcher for long runs:

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
work=$(mktemp -d)
python scripts/einstein_wide.py
python scripts/einstein_laplace.py data/derived/einstein/niebur-94.json "$work/table.json"
cmp "$work/table.json" data/derived/einstein/laplace-12-20.json
python scripts/einstein_laplace_check.py "$work/table.json"
python scripts/einstein_angles.py 15 200 1031
python scripts/einstein_angles.py 15 230 9001
python scripts/einstein_negative.py
python tests/test_einstein_wide.py -v
```

The table SHA256 is
`ebf4be57e0bbe58e3a8cf86177f05e38c96302a6468c3edb5cf46ab96a1ff7be`.
The repeated solve from the retained Niebur input reproduced it
byte for byte. Both angular solves reproduced their norm bounds.
Direct substitution with freshly evaluated cosines enclosed
zero residual for every equation including the omitted one.
The cheap tests assume the retained table and full-size angular
bounds. In the reduced eight-height test, 100 digits gave an
inconclusive interval for D=9001. Repeating at 230 digits resolved
it. Seven new and 62 existing regression tests passed.

The internal challenges separated the cell and selector questions,
the scalar angular cancellation, the integrated response, the
joint matrix equations, the signed mass implication and the even
arithmetic estimate. The five latter first verdicts passed
conditionally. The scalar review assumed the deficit, the integral
review assumed E28–30, the matrix review required the full interval
solves, the sign review assumed the comparison identity and the
arithmetic review assumed regular canonical continuation. These
reviews had access to the proposed arguments. This is a
computer-assisted argument with shared upstream assumptions.
Independent external replication and originality are open.

CLM's theorem applies for sufficiently large charge. These tests
concern one attempted specialization to 64. They leave open
other initializations, different ways of coupling the sectors
and signed schemes with later compensation. They supply no full
modular spectrum, CFT operator algebra, gravitational dual or
observational signal.
