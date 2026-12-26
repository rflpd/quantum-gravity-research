# Four distinct dimensions at every signed spin

26 December 2026 · [Project Einstein](project_einstein.md) · E47–48

**Conditional result.** If the milestone spectrum exists, then for
every integer J, at least four different primary dimensions satisfy

    max(8, |J| + 21/4) ≤ Δ < |J| + 24.

This holds separately for +J and −J, including small spins. Counting
many copies at one dimension cannot satisfy the requirement. The
proof needs positivity but does not use integrality of multiplicities.
It gives no lower bound on the spacing of the four levels.

There is also a count with a common dimension cutoff. Entries give
the number required **per signed spin** in each column. The total
counts distinct pairs (J,Δ). Dimensions can coincide between spins.

| Strict upper cutoff | 0, ±1, ±2 | ±3, ±4 | ±5, ±6 | ±7 | ±8, ±9 | ±10 through ±13 | Total at least |
|---|---:|---:|---:|---:|---:|---:|---:|
| 15 | 1 | 1 | — | — | — | — | 9 |
| 18 | 2 | 2 | 1 | 1 | — | — | 24 |
| 24 | 4 | 3 | 3 | 2 | 2 | 1 | 64 |

Dashes are inconclusive. In particular the two-level target below
15 was missed. The proposed question about both even residues modulo
four below 24 was already settled by [E9–10](einstein_feedback_20261223.md).
Those tests counted copies and bounded the first level. E47 instead
limits degeneracy as an explanation of the population. Both
[E46 examples](einstein_angular_20261226.md) lack the eight required
signed sectors of absolute spin 10 through 13 below 24. Even moving
**all** other levels arbitrarily cannot rescue a spectrum with those
sectors still absent there.

## Setup and rank argument

Assume cL=cR=64, one Virasoro vacuum, no additional currents,
ordinary Virasoro characters, positive locally finite spectrum,
integer spins, absolute thermal convergence at every positive
inverse temperature and exact torus S and T invariance. Use

    p=2π, a=21/4, c₀=πa, t=Δ−a≥max(11/4,|J|), u,v=(t±J)/2,
    V(l,r)=exp[c₀(l+r)] (1−exp(−pl))(1−exp(−pr)),
    P(l,r)=Σ N exp[−p(lu+rv)],  Z=V+P,
    Z(l,r)=Z(1/l,1/r)/(√l √r).

This is the reduced trace with eta factors removed. The [continuation
argument](einstein_threshold_20261223.md#proof-and-numerical-certificate)
applies for both real parts positive. Roots use the branch positive
on positive reals. Absolute convergence justifies all projections.

Take any sum of positive weights times outer products of real vectors
f(x), each multiplied by a scalar function positive below a cutoff,
zero there and negative above. Its number of positive eigenvalues
is at most the number of distinct x below the cutoff. Indeed on
the orthogonal complement of the span of the positive vectors the
quadratic form is nonpositive. Repeated copies contribute along
one direction. This works with infinitely many negative terms by
absolute convergence. The signed spin stays fixed when converting
x to dimension.

**Numerical certification.** For a symmetric matrix enclosed by midpoint
B and entry radii E, take wᵢ=1/√Eᵢᵢ. A lower bound in quadratic-form
order is B−diag((Ew)ᵢ/wᵢ). This follows by bounding 2|zᵢzₖ| by
zᵢ²wₖ/wᵢ + zₖ²wᵢ/wₖ. The checker computes the inertia of this
lower matrix by symmetric elimination with interval arithmetic,
rejecting any pivot of uncertain sign. No numerical eigenvalue
tolerance enters the conclusion.

**Unknown transformed primaries.** Write A(y)=P(y,y), g=11/4.
The self-dual derivative of √y Z(y,y) vanishes at one, so

    A(1) ≤ F = V(1,1) [1/2+pa+2p/(exp(p)−1)]/(pg−1/2).

The gap then gives A(y) ≤ U(y)=F exp[−pg(y−1)] for y≥1.
For 0<y<1 take U(y)=[V(1/y,1/y)+U(1/y)]/y−V(y,y).
If the two inverse arguments have real parts at least b>0,
the unknown transformed sum is bounded by U(b) in modulus
since u,v≥0. Include the modulus of the square-root prefactor
separately. In every finite Fourier sum the checker averages these
absolute errors. The vacuum is evaluated with both null factors.

## E47. Low spins with an exact residue projection

At b=k/40, k=14 through 37, sample l=b−ix, r=b+ix with
x running over a complete period in steps of 1/128. Multiply
by exp(−ipjx), average and subtract the direct vacuum. Its
coefficient is exp(pab) times 1+exp(−2pb) for j=0, −exp(−pb)
for j=±1 and zero for the other tested spins. Evaluate the full
sum via S. The transformed vacuum is real and even, so its
projection uses a cosine. The unknown primary error bounds the
full complex sum including its phase. No reflection symmetry
is assumed.

The result mₖ is exactly Σ N exp(−pb t) over spins J≡j mod 128.
For |j|≤13, every other spin in this sum has |J|≥115. It can
only give a negative contribution in the following test. Put
Y=exp(−pt/40) and q=exp[−p(C−a)/40]. Form the 12 by 12 matrix

    m₁₅₊ᵢ₊ₖ − q m₁₄₊ᵢ₊ₖ,     0≤i,k<12.

Its vectors have components Yⁱ, times a common positive weighting
of the outer product by N Y¹⁴. The sign is that of Y−q. This
proves the count table using C=15,18,24. For |j|≤9 the matrix
has at least four positive directions with C=24+|j|. This starts
the all-spin argument without extrapolation.

## E48. Extending to all higher spins

For j positive take l=d−ix, r=R+ix, and project with exp(−ipjx).
The continuous mean over a period gives, for j≥2,

    Cⱼ(R)=exp(−pdj) Σ_{J=j} N exp[−p(d+R)v].

The vacuum has no such direct mode. With q=exp(−ph·75/8),
form the four by four matrix with entries

    Cⱼ((Rᵢ+Rₖ)/2+h) − q Cⱼ((Rᵢ+Rₖ)/2).

The vectors are exp(−pRᵢv/2), and the sign is positive exactly
for v<75/8, equivalent to Δ−j<24. Exchanging chiral labels
gives the same argument for −j, with no identification of counts.

### 10 ≤ j ≤ 167

Use h=3/40 and Rᵢ=3/5+2ih for i=0,1,2,3. Use d=0.38,0.26,
0.18,0.14 on the closed integer ranges 10–22, 23–49, 50–100,
101–167 respectively. A finite average with n=2048 includes
other spins. If j≤jmax in the range, each such spin has
t≥|J|≥n−jmax. Since R≥d, the total extra contribution is at most

    exp[−pd(n−jmax)/2] U(d/2).

Add this to the primary error. This controls all omitted modes
of both signs. Conjugation pairs the nodes x and −x, including
the Fourier phase. The endpoints 0 and 1/2 are counted once.
All 158 lower matrices are positive definite.

### j ≥ 168

Use Rᵢ=0.66,0.97,1.58,2.55 and h=0.12. Put D=√(2j/a)≥8,
d=1/D, s=1/√D. Multiply each projection by D exp(−c₀D),
a common positive constant. Use the [E7 saddle identity](einstein_spin_20261223.md#uniform-proof-for-an-unbounded-set-of-spins)
with the new join D=8. Writing x=s³w, z=1−isw and y=R+is³w,
the retained dual vacuum integral is twice the integral on
0≤w≤2 of the real part of

    exp(−c₀w²/z+c₀/y) (1−exp(−p/y)) / (√z √y).

There is no oscillatory approximation in the exponent. The
linear term cancels because pj=c₀D². The checker covers the
whole rectangle using 16 intervals in s from zero to 1/√8
and 512 in w. It forms the matrix separately in each s strip.

For A=4 exp(c₀/R)/√R, H=R+1/(4R), G=17/64 the three added
absolute errors are bounded by the following expressions at D=8.

    2A exp[−pD/(1+4/D)]
    A [exp(−2c₀)/c₀ + D^(3/2) exp(−c₀D/2)]
    D² √(GH/R) [exp(c₀(H−(1−G)D)) + B(1/2) exp(−c₀D)]

The first restores the omitted left null subtraction. The second
bounds the arcs 2≤|w|≤√D and beyond √D using respectively
Re(w²/z)≥w²/2 and ≥D/2. The last bounds the entire transformed
primary contribution. As in E7, use L=D/4+1/D≤GD, apply S to
P(1/L,1/H) and bound P(L,H) by the
[E4 diagonal bound](einstein_threshold_20261223.md#proof-and-numerical-certificate)
B(1/2). The decreasing terms achieve their upper bounds at eight
by logarithmic differentiation. Every strip gives four positive
directions. This covers the join j=168 exactly and arbitrarily
large spins without a finite spin truncation.

## Interpretation and comparison

The twist ceiling 24 is a mathematical cutoff. In the classical
AdS₃ dictionary Mℓ=Δ−16/3, it bounds Mℓ−|J| above by 56/3.
The interval includes configurations on either side of the
classical threshold. The result does not identify four black
holes, calculate an entropy, or establish a gravity dual.

[Pal and Qiao](https://arxiv.org/abs/2307.02587) prove accumulation
at sufficiently large spin. [Pal, Qiao and van Rees](https://arxiv.org/abs/2505.02897)
establish large-spin density and shrinking gaps under weaker
assumptions. Those results give substantially more detail in the
asymptotic regime. [E18](einstein_spacing_20261223.md) is also
asymptotic. The useful distinction for this project is explicit
coverage down to spin zero with a common numerical cutoff.
[Ferragatta, Russo and van Rees](https://arxiv.org/abs/2612.22731)
study separating scalar and spinning gaps and the obstruction
from solutions without a vacuum. Our bound uses the unit vacuum
and assumes the gaps. These comparisons do not establish novelty.

## Review and reproduction

The initial projected error estimates and loose transformed
bounds lost positive directions. The weighted error subtraction
and the direct thermal bound at the smaller reciprocal real part
are sufficient. No optimizer is required for verification.

Two isolated internal referees received the formulas and proposed
test, with the implementation and verdict withheld. Both first
verdicts passed for the all-spin twist statement. The first
checked |J|≥168 with separate bounds, eight strips through s=0.354
and a normalized matrix. The second checked 0≤|J|≤167 twice,
including a full-grid Fourier calculation, four vacuum terms
and determinant signs at 512 bits. The three common dimension
cutoff rows are lead calculations only. No external review.

Run from the repository root under the AGENTS.md quota rule.
The [checker](../scripts/einstein_rank.py) uses python-flint 0.9.0
at 70 decimal digits. The tests include a replay at 66 digits.

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_rank.py
python -m unittest tests/test_einstein_{rank,angular,feedback,joint}.py
```
