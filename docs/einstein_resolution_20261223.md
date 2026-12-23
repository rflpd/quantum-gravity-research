# How closely must the levels at one spin be spaced?

E23–E25, 23 December 2026. Conditional theorems for the first
[Project Einstein milestone](project_einstein.md). No example of a
full modular spectrum is assumed to exist. We use its necessary
properties to reject proposed supports.

## E23. A simultaneous high-energy and high-spin estimate

Use the [E17 torus conventions](einstein_inverse_20261223.md) with
any fixed common central charge c>25, a=(c−1)/12, C=πa, p=2π.
Write Z=Z₀+P, with ordinary unit Virasoro vacuum
Z₀(l,r)=exp(C(l+r))(1−exp(−pl))(1−exp(−pr)) and a locally finite
primary sum P of positive integer multiples of exp(−p(lU+rV)).
Assume U,V≥0, J=U−V integral, thermal convergence at every positive
temperature and torus S and T covariance as in E17. Only positivity
of weights is used in the estimates. We count distinct primary
dimensions for the gap claim. Treat one signed spin at a time,
swapping U,V if necessary, so j=|J| and Δ=j+a+2V.

**Result.** Let X→∞ be a real center in V, with j any nonnegative
integer, possibly varying arbitrarily. Set

    d=√(a/(2(X+j))),  r=√(a/(2X)),  B=d+r,  w=d/B,
    k=1/w²−1/(1−w)²=pjB²/C,  n=1/[w(1−w)],  H=n+kw,
    F=n+kw/2−1/[2w(1−w/2)].

For any ε>0 the following open interval contains a primary of the
prescribed spin for all sufficiently large X, uniformly in j:

    |V−X| < (1+ε)/(2λ),
    λ = 2                         for 1/3 < w ≤ 1/2,
    λ = max(2,√F)                 for 0 < w ≤ 1/3.

Consequently the limsup of consecutive **dimension** gaps at fixed
signed spin is at most **one**, including spin zero. At j/X→∞
the open interval has dimension length asymptotic to
2(1+ε)(X/j)^(1/4). This is a sufficient length, with no assertion
that any gaps attain it. For any fixed limiting ratio 0<w<1/2
one can also take λ strictly above 2. At X=j we certify λ=2.01.
We do not claim a common onset as ε decreases to zero.

### Projection and the exponential error budget

Let T_j(z)=Σ_{J=j} N exp(−pzV), in the chosen orientation. For
0<u<1 put l=uB−ix, m=(1−u)B+i(x+θ). Integrate exp(pjl)Z(l,m)
over any unit x period. This gives T_j(B+iθ) up to the direct
vacuum Fourier coefficient. At z=B+iθ this coefficient is
exp(Cz)(1+exp(−pz)) for j=0 and −exp(Cz) for j=1. It is bounded
in both cases as B→0 and vanishes at every higher spin.
All continuations use the product of right half-planes with roots
positive on the real axes. Absolute convergence on compacta follows
from the thermal trace. The projection is periodic since J is integral.

Under S write Z=D+R, where D=(lm)^(−1/2) Z₀(1/l,1/m) and R is
the corresponding transformed P. For A=max(1,uB+x²/(uB)) and
G=max(1,(1−u)B+(x+θ)²/((1−u)B)), positivity and U,V≥0 imply

    |P(1/l,1/m)| ≤ P(1/A,1/G) ≤ √(AG) Z(A,G)
                  ≤ √(AG) [exp(C(A+G))+P(1,1)].

Hence up to polynomial factors in 1/d the integrand exp(pjl)R
has exponential bound exp(C Q/B), with

    Q(x,u,θ)=ku+x²/u+(x+θ)²/(1−u)
            =ku+θ²+(x+uθ)²/[u(1−u)].

The cap at one costs only a bounded factor. We give contours below
with Q≤H−η/w for some η>0 on the retained pieces. The factor 1/w
ensures a saving exp(−Cη/d) even when j exceeds any exponential in X.

The full real line integral of exp(pjl)D is independent of u. It is

    I(B+iθ)=∫₀^∞ K(j+v) K(v) exp(−p(B+iθ)v) dv,
    K(v)=√(2/v)[cosh(2√(pCv))−cosh(2√(p(C−p)v))].

Indeed the Laplace transform of K is l^(−1/2) exp(C/l)(1−exp(−p/l)).
Apply Fourier inversion to the difference of the two chiral energies.
The kernels extend continuously by zero at the origin. Their damped
transforms decay as |x|^(−3/2) by the null factors, so the inversion
is absolutely convergent. The saddle size at v=X is

    A_X=K(j+X)K(X)exp(−pBX) ∼ (dr/a) exp(CH/B),

using 2C/d+2C/r−pBX=CH/B. We will prove a uniform error
T_j(B+iθ)−I(B+iθ)=O(poly(1/d) exp(CH/B−c₁/d)) for some c₁>0
on each band |θ|≤ρλ, 0<ρ<1.

### Widely separated energies

For w≤1/3 use u=w/2 on |x+uθ|≤1/2. Then
Q≤H−(1−ρ²)F when |θ|≤ρ√F. Here

    wF=1/(1−w)+1/2−w²/[2(1−w)²]−1/(2−w).

Thus 3/4≤wF≤2, wF→1 at w→0 and wF>4/5 for w≤1/5.
Consequently √F covers the band up to 2 for w≤1/5. The prefactors
are polynomial since B≤1 eventually, w≥d, uB≥d/2 and
|θ|≤√(2/w). On the omitted rays |x|≥1/2−1/√6>0 since u²F≤1/6.
The exponent of exp(pjl)D in C/B units there is at most

    ku+1/(1−u)+O(u B²).

This leaves a margin ≥const/w since H−ku≥1/w. For all real x
each chiral prefactor including its null factor is bounded by
2 times the inverse square root of its temperature modulus, and
by p times the inverse 3/2 power for large modulus. The product
integrates with at most polynomial cost, splitting at 2+2|θ|.
This proves the claimed error for the √F band.

### Comparable energies and an exact smoothed projection

Now w∈[1/5,1/2]. By conjugation take θ≥0. For θ≤3/2, use u=w on
|x+wθ|≤1/2. Then H−Q≥3n/4−9/4≥3/4. On exterior rays at least
one of |x|,|x+θ| is ≥1/2. Thus B Re(1/l+1/m)≤1/w+4B²,
leaving a fixed positive margin to n.

For 3/2≤θ≤Λ<2, choose u=w at x=−1 and a sufficiently small fixed
u₀>0 at x=0. The endpoint margins H−Q are

    [1−(θ−1)²]/(1−w),      H−ku₀−θ²/(1−u₀).

Both are uniformly positive by compactness, H≥4 and Λ<2.
The function Q is jointly convex in (x,u) by convexity of the
quadratic divided by a positive variable. Interpolate affinely
between the endpoints. Extend to both sides a small fixed distance
δ>0 while keeping positive margins and u bounded away from 0 and 1.

**Why smoothing matters.** Simply moving the endpoints of a sharp
period can leave uncontrolled vertical integrals. Following the
isolated fixed-spin review, convolve its indicator with the entire
Gaussian √(M/(πB)) exp(−Mz²/B), giving a window W(z). Its real
integer translates sum to one, hence integration of the periodic
projected Z against W over the real line is exact. For complex z,

    |W(z)| ≤ exp(M(Im z)²/B) W(Re z).

On the original real line with u=w, the absolute projected Z is
at most poly(1/B) exp(CH/B) by positivity on the direct sum and
real S. For the vacuum D, |θ|≥3/2 implies one of |x| and |x+θ|
is ≥3/4 everywhere. Its projected absolute integral, with or without
W, is exponentially smaller by the same one-large-coordinate estimate
as above. Thus the weighted D may be replaced by the full-line I.
The real portion of the R integral outside the enlarged interval
costs an extra O(exp(−Mδ²/(2B))) relative to the absolute bound,
using the Gaussian tail.

Inside that interval deform only W times the projected R, from real
x to x+iB(u(x)−w). This realizes precisely the split used in Q.
The whole deformation stays inside the analytic strip. The window
costs at most exp(O(MB)) on the graph and its Jacobian is bounded.
On the two vertical connectors Q is bounded by a fixed constant
because all possible splits are in a compact subinterval of (0,1).
There the window supplies exp(−Mδ²/B+O(MB)) up to polynomial factors.
Choose M sufficiently large and fixed after δ. This proves the
required exponential saving. Uniformity in 1/d follows from w≥1/5.

**Going above 2.** For any fixed w<1/2 with w≥1/5, H>4. At θ=2
the left margin is zero but ∂Q/∂x at (−1,w) is
−2/w+2/(1−w)<0. Translate both endpoints to the right a small
positive distance. Over 3/2≤θ≤2 the worst values are at 2.
Both margins are now positive, also in a neighborhood of this w
and up to some Λ>2 by continuity. The smoothed proof applies to
the translated period. For w<1/5 the straight proof already suffices.
At X=j, w=√2−1, use the period [−.93,.07] enlarged by .01 at
each end and affine splits joining (−.94,.39) to (.08,.03).
At θ=2.01 both margins exceed .04, with the same monotonicity.
All these gains are conditional on the assumed support.

### From the trace to a local measure

Use the Fourier convention exp(−ipθx). For integrable continuous f
with continuous transform supported in a compact subset of (−1,1),

    λ/A_X Σ_{J=j} N exp(−pBV) f(λ(V−X)) → ∫ f(t) dt.                 (1)

Indeed inversion costs at most the transform L¹ norm times the
uniform exponential error. The prefactor λ/(dr) is at most polynomial
in 1/d. For I change variables to t=λ(v−X), extending by zero at
negative v. The tilted integrand divided by A_X tends to one at
each fixed t and is uniformly bounded. To see this for either
chiral factor, write Y=X or X+j, q=Y+t/λ≥0 and b=√(a/(2Y)).
Then K(q) exp(−pb(q−Y))/K(Y) is bounded by a constant times

    √((1+Y)/(1+q)) exp(−pb(√q−√Y)²).

Use the leading cosh term at large Y and K(q)=O(√q) at zero.
For q≥Y/2 the prefactor is bounded, and for q<Y/2 exponential
decay absorbs it. Bounded displacements give ratio tending to one.
Apply dominated convergence. The same estimates bound the left
side of (1) uniformly for all translates of a fixed test, since
its L¹ norm and the transform L¹ norm do not change.

Apply the [E22 sign test](einstein_farey_20261223.md) in t with
R=(1+ε)/2 and bandwidth strictly between 1/(2R) and one.
Its integral is positive while it is nonpositive for |t|≥R.
This proves the claimed open-interval result. For j=0,1 the
bounded direct vacuum subtraction is negligible throughout.

## E24. A first variable-spacing test

At c=64 use the proposed positions V=m²/(bD)² up to j, with
D=√(2j/a), then V=j+ms, m positive integer. Allow arbitrary
positive multiplicities and even missing knots. At X=j+o(j) the
spacing below the join tends to h=√(2a)/b. The upper spacing is s.
For b=2,3, h>1. Take X at the midpoint of the last complete lower
gap strictly below j. E23 with λ=2.01 excludes the empty interval
for large j, independently of s. Likewise s=1/2 fails on its own
above the join. This conclusion uses the strict gain over 2.

## E25. Rigidity across a change of spacing

At X=j, normalize the translated measures on x=V−j by the weight
N exp(−pBV)/A_X. Equation (1) with a change of scale says their
integrals against every Schwartz test with transform compactly
supported in (−L,L), L=2.01, tend to the Lebesgue integral.

**Claim.** If the limiting positions on the two open half-lines are
contained in translates of lattices of steps h,s with irrational h/s,
then 2L max(h,s)≤1. The assertion uses local containment only.
Missing lattice points, a possible atom at the origin, and varying
phases with subsequential limits are allowed.

**Proof.** Take a nonnegative Schwartz test of this bandwidth at
least one on [−1,1], obtained by squaring a sufficiently dilated
band-limited function and rescaling. The uniform translate bound
after (1) bounds mass on every unit interval by a common constant.
Extract a vaguely convergent subsequence μ, passing Schwartz tests
to the limit by summing their uniform tails. Thus μ̂=δ₀ on (−L,L)
as distributions. In particular translates of the positive test
always integrate to the same positive number. The support of μ
cannot be bounded on either side.

Suppose the left lattice is α+hℤ and q=1/(2h)<L. Then
ν=sin(2πq(x−α))μ is supported on [0,∞). Its Fourier transform
vanishes on |ξ|<min(q,L−q), since both shifted transforms see
only the central delta, now at ±q outside this smaller interval.
A half-line measure with this gap vanishes. Indeed divide ν by
(1+x)² to get a finite measure. Its Fourier transform is continuous
on the real boundary and analytic below it. In the gap the boundary
function solves (1−∂ξ/(2πi))²F=0 distributionally. Hence it agrees
there with an entire exponential times a linear polynomial.
Subtract that function and reflect across the zero boundary values.
Analytic continuation implies the ODE on the entire lower half-plane,
so the transform of ν vanishes there. Finite-measure Fourier
uniqueness after exponential damping gives ν=0.

Now all of μ lies on the left lattice. Only one point at most on
the right lattice can lie on it, by irrationality. This contradicts
unbounded support to the right. Reflect for s. No conclusion follows
from the sine argument at equality.

**Application.** For the lower knots set m₀=floor(bD√j).
After taking a subsequence of the fractional parts of bD√j, the
positions m=m₀+O(1) translated by −j converge to a translate of
hℤ by expansion of the square. They exhaust the possible positions
in any bounded interval below zero. At a=21/4 and integral b,
h=√(21/2)/b is irrational relative to rational s. All 21 pairs
b=6,…,12 and s=1/2,1/3,1/4 fail since 2L s≥1.005. In particular
the two separate spacings for b=12 and s=1/4 are both smaller than
1/L. Each full lattice on its own, weighted by its spacing, reproduces
Lebesgue measure in the band by Poisson summation. The obstruction
comes from their junction. The limiting argument excludes even
vanishing position errors on bounded windows. It does not exclude
a smooth change spread over an increasing number of levels.

As a compatible control, a full comb of spacing 1/3 is contained in
the lattice of step 1/6 on the left and 1/3 on the right. With
weights 1/3 it passes this band despite 2L/3>1. The irrationality
assumption cannot simply be dropped when points may be missing.

## E26. How much thermal weight can share one phase?

Use the [AdS₃ dictionary and its limitations](einstein_threshold_20261223.md).
In units ℏ=1 and circle circumference 2πℓ, the conventional cylinder
energy of a primary is

    E_phys ℓ = Δ−c/12 = j+2V−1/12.

The classical BTZ horizon criterion is Δ−j≥c/12. Removing the
Virasoro descendants gives the shifted support Δ−j≥(c−1)/12 used
here, which is weaker by 1/12. The large X probes are above either
threshold. The following observable counts **only primaries of one
signed spin**, without descendant contributions. For β=πℓB and
t=πℓθ the thermal phase average equals

    ⟨exp(−it E_phys)⟩ = exp(−it(j−1/12)/ℓ) T_j(B+iθ)/T_j(B).

The absolute square is a normalized primary spectral form factor.
At X=j and θ=2 the magnitude is O(exp(−c₂√j)) for some c₂>0.
Indeed 2 is strictly inside the band 2.01. The full-line vacuum is
itself exponentially suppressed there by the separated peaks estimate
above. At θ=0 use the positive integral and (1), or the lower bound
below. All polynomial factors are absorbed into the exponent.

Thus a unit-spaced dimension comb giving a full revival at t=2πℓ
is impossible in this regime. If a fraction f of the normalized
thermal weight has Δ within δ<1/4 of the same class modulo one,
rotate its common phase to one. The real part is then at least
f cos(2πδ)−(1−f), so f≤(1+O(exp(−c₂√j)))/(1+cos(2πδ)).
This allows half the mass at exact alignment in this single test.
Two equal antipodal point masses give zero first harmonic and show
why a single time cannot do better on its own.

### Many harmonics when j/X→∞

For X→∞ and j/X→∞ jointly, a stronger estimate is

    sup_z Prob(Δ ∈ z+ℤ) ≤ (2+o(1))/λ,    λ=√F ∼ (j/X)^(1/4).

The probability refers to the same primary thermal measure, with
B determined by X,j above. This tests even a comb carrying part of
the total weight. It imposes no requirement that all primaries have
distinct dimensions.

**Uniform normalization.** Put E=CH/B=pjd+C/d+C/r. On
X≤v≤X+r^(−3/2) the tilted product defining I(B) is at least
a constant times dr exp(E). Indeed each chiral exponent loses
pb(√q−√Y)²=O(b³(v−X)²)=O(1) with b=d or r. The square-root
prefactors stay comparable. Integrating and subtracting the
exponential error gives T_j(B)≥const d r^(−1/2) exp(E).

**Uniform harmonics.** Use the full-line vacuum at u=w. For
2≤θ≤ρλ with ρ<1 fixed, on |x|≥d the left exponential loses
at least C/(2d). Integrated prefactors cost at most powers of 1/d.
On |x|<d the real left exponent is at most C/d−Cx²/(2d³)
and the left prefactor is ≤2/√d. Its Gaussian integral including
the prefactor costs O(d). The right exponential costs exp(O(r))
since |x+θ|≥θ/2, and its prefactor with null subtraction is
O(θ^(−3/2)). After division by T_j(B) this gives

    |T_j(B+iθ)/T_j(B)| ≤ O(√r exp(−C/r) θ^(−3/2)) + O(exp(−c₃/d)).

Consequently the sum of these magnitudes at θ=2,4,…,2N is o(1)
for N=floor(ρλ/2). This remains true if j grows faster than any
exponential in X. A pointwise o(1) alone would not suffice.

**Positivity.** The mean of
|Σ_{m=0}^N exp(2πim(Δ−z))|²/(N+1) is at most one plus twice
the sum just bounded, uniformly in z. The kernel is nonnegative
and equals N+1 on z+ℤ. First take the joint limit, then let ρ↑1.
This proves the claim. A uniform distribution over N+1 equally
spaced residues has zero first N harmonics and atom 1/(N+1).
That is a control for the inequality, not an admissible spectrum.

**Limit of the physical claim.** A candidate black-hole
microstate count that is also claimed to furnish this precise
primary spectrum can be falsified by a macroscopic concentration
on one dimension class in the joint limit. The cheapest check is
the first harmonic at X=j, then the phase histogram as j/X grows.
The estimates are for changing temperature and spin. They do not
establish late-time behavior at fixed temperature, a bulk geometry,
random-matrix statistics, or unitary black-hole evaporation.

## Prior work, challenges and replay

* [Mukhametzhanov and Pal, §§6–7](https://arxiv.org/pdf/2003.14316#page=18)
  project both signs together in (90). The cutoff following (104)
  approaches π in dimension frequency, giving length above two for
  fixed absolute spin with (129). Their hypotheses are weaker.
  [Perlmutter, §7](https://arxiv.org/pdf/2509.21672#page=48)
  already states a bound of one and cites [91,108] in that paper.
  We did not locate the stated fixed-spin version in those references.
  The second is [Mukhametzhanov and Zhiboedov, (6.8)](https://arxiv.org/pdf/1904.06359#page=22),
  a spin-unresolved analysis. Treat the overlap as unresolved.
* [Pal, Qiao and van Rees, Corollary 4.7](https://arxiv.org/pdf/2505.02897)
  prove shrinking gaps at large signed spin on bounded half-twist
  intervals under weaker assumptions. Here X grows without bound.
  [Pal and Sun](https://arxiv.org/pdf/1910.07727) study joint limits
  with two-dimensional counting regions. Compare the precise spin
  projection before drawing priority conclusions.
* [AdS₃/RMT₂ Duality](https://arxiv.org/abs/2307.03707) addresses
  spectral statistics and a coarse-grained ramp. E26 is a constraint
  at specified times in a sequence of thermal ensembles. No claim
  of a ramp or a microscopic level-spacing distribution follows.

**First internal verdicts.** The fixed-spin referee flagged the
sharp endpoint problem and supplied the Gaussian partition argument.
A second referee accepted the separated estimate including arbitrarily
fast spin growth. A third independently checked the combined compact
contour with both exceptional spins and the gain at X=j. A fourth
accepted half-line rigidity and suggested an endpoint construction
that remains unverified and is not used. A fifth accepted the harmonic
bound conditional on the stated trace estimate. A separate literature
search raised the overlapping fixed-spin statement above. All were
internal AI reviews. The briefs exposed the targets and proposed routes,
not the other reviews. No publication, external review or priority claim.

Run from the repository root with the environment in the
[E20–E22 replay](einstein_farey_20261223.md). In addition to its
42+7 regression tests, run

```sh
python scripts/einstein_resolution.py
python tests/test_einstein_resolution.py -v
```

All five additional tests passed. They cover rational enclosures,
endpoint safety, limiting constants, grid controls and phase units.
Of the 21 E25 cases, nine already fail spacing and twelve require
the join check at the stated bandwidth. Initially the regression
expected b=6 to require the join for s=1/3,1/4. In fact
√(21/2)/6>1/2.01, so spacing already excludes both. Correcting
that classification changed no inclusion verdict. The script
returns undecided for the finer b=14, s=1/5 example. It cannot
verify modularity or replace the proofs of the limiting claims.
