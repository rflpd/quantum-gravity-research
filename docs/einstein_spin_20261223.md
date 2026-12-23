# A count at every large spin, with an explicit starting point

Project Einstein, E5–E7, 23 December 2026. Internal computer-assisted
result. [Earlier proof and physical assumptions](einstein_threshold_20261223.md).

## Conditional statement

Take equal central charges 64, a discrete modular invariant torus
trace with the usual Virasoro characters, one vacuum, no additional
currents, absolute convergence at every positive temperature and
positive integer multiplicities. For each non-vacuum primary require

    Δ ≥ 8,     τ = Δ−|J| ≥ a = 21/4,     J integer.

Let N(J) count primaries with that **signed** spin and τ < 16/3,
with multiplicity. For every |J| ≥ 948 set D = √(2|J|/a). Then

    N(J) > exp(2πaD)/(100D).

For J=+948 and J=−948 a separate direct calculation gives
N(J)>10^269 in each sector. Their dimensions are in
[953.25, 953⅓). No reflection symmetry is needed.

This replaces an aggregate requirement by an explicit infinite
sequence of conditions. The same interval is the one between
the shifted primary threshold and the classical BTZ horizon test.
This is a consequence of modular invariance under the assumptions.
We did not establish a full spectrum, operator algebra or dual gravity.
The statement can be vacuous if these hypotheses are impossible.

## E5. Can the old low-spin constraints and the aggregate bound coexist?

Yes for the specific finite equations. The [precommitment](https://github.com/rflpd/quantum-gravity-research/commit/1d2d386)
kept the 122 equations, support and integer pairing of E2. We also imposed
S exactly at the four temperature pairs used for E4, namely (1/17,16),
(1/17,8), (1/18,8) and (1/8,1/8). The search used a scalar at shifted
energy 336 and three high-spin pairs at (|J|,v)=(720,1/200),(720,1/16),
(900,1/16), where v is the smaller shifted chiral energy. The scalar
location is a thermal saddle estimate. The other nodes bracket two
spin and twist scales. A four-column solve for the extra counts was
positive. Round, keep pair multiplicities equal and adjust all 126
dimensions by Newton iteration. The largest first correction was
below 4.13 × 10⁻²³¹. No first-pass rejection occurred.

The [frozen packet](../data/derived/einstein/joint.json) at a18ca50
is an interval box of radius 10⁻³⁵⁰. SHA256 is
`57f3f769884df5796cb5d3f6156e933297a1febcb3846971cc0ad40999ea70c7`.
The [contraction argument](integer_pilot_20261223.md#why-an-exact-zero-exists)
gives displacement below 4 × 10⁻⁴⁷⁸ and Lipschitz bound below
5 × 10⁻²⁷⁴. The checker uses a cosh formula for the two orientations.
A fresh referee's first verdict was acceptance, independently verifying
the root, domain and count with a binomial cross-check. All low-twist
multiplicity in the E4 band occurs at |J|=720, about 2.575 × 10²³⁷
per sign, at Δ near 725.26.

After freezing, the ratios of the reduced direct trace to the transformed
trace were in (0.995,0.996) at (1/17,12) and (10⁻⁶,2 × 10⁻⁶) at
(1/10,1/10). Each must equal one. Neither temperature was fitted.
The root fails both tests and has no state at |J|=948.
Retire any exclusion attempt using just the 126 equations and these
support conditions. The same example cannot be a complete model.

## E6–E7. Projection at fixed spin

Use the [earlier conventions](einstein_threshold_20261223.md#proof-and-numerical-certificate).
Write c₀=πa, p=2π, u=h−a/2, v=hbar−a/2. Then u,v≥0 and u+v≥11/4.
Let Z(l,r)=V(l,r)+P(l,r), with

    V(l,r)=exp[c₀(l+r)] (1−exp(−pl))(1−exp(−pr)),
    P(l,r)=Σ n exp[−p(lu+rv)].

On the product of right half-planes, S gives
Z(l,r)=Z(1/l,1/r)/(√l √r) with the individual roots positive on
the positive real axis. Absolute convergence and local domination
justify continuation and termwise Fourier integration. Put j≥2 and

    C(r)=∫ Z(d−ix,r+ix) exp(−ipjx) dx,  −1/2≤x≤1/2.

The four vacuum terms on the direct side have spins 0 and ±1.
Integer spins therefore give exactly
C(r)=exp(−pdj) Σ_{J=j} n exp[−p(d+r)v]. Let R=27/2, m=10,
λ=exp[−p(R−m)/24]. The difference of weights at R and λ times
those at m is ≤1 for v≥0, zero at v=1/24, and negative above.
Consequently N(j)≥exp(pdj)[C(R)−λ C(m)]. Swapping chiral labels
gives the negative-spin case without identifying degeneracies.

### Absolute dual-primary error, all spins and dimensions

For each r define L=d+1/(4d), H=r+1/(4r). Real parts of the two
reciprocal temperatures are at least 1/L and 1/H. The modulus of
the prefactor is at most 1/√(dr). Thus the entire dual primary
integral is bounded by P(1/L,1/H)/√(dr). Apply S once more there,
discard the subtracted vacuum, and use L,H≥1/2. The resulting bound is

    √(LH/(dr)) [V(L,H)+B(1/2)],

where the [diagonal estimate](../scripts/einstein_tail.py) gives
B(1/2)=2V(2,2)/(1−2 exp[−p(3/2)(11/4)]). This is the step using
the dimension floor. Monotonicity uses the shifted twist condition
on every state. There is no truncation or sampled spin assumption.

### Single-spin calibration

At d=1/19 and j=948 divide both projections by exp(19c₀).
The checker encloses the dual vacuum integrand on 16384 intervals
over [0,1/64], doubles the real integral by conjugation, and bounds
the two outer arcs by their supremum times a length ≤1. There,
Re(1/(d−ix))≤d/(d²+1/64²), each null factor has modulus ≤2 and
Re(1/(r+ix))≤1/r. The lower difference after both dual errors is
>0.00070. Multiplication by exp(19c₀+pdj) gives >10^269.
A fresh referee's first verdict was pass by independent validated
complex quadrature and a second finite interval cover. The lead
replayed both. We retain the weaker common bound.

### Uniform proof for an unbounded set of spins

Now set d=1/D, D=√(2j/a). The smallest integer j giving D≥19
is 948. Normalize C(r) by multiplying by D exp(−c₀D).
Take s=1/√D, x=s³w, z=1−isw, y=r+is³w. Then the product of
the left exponential, Fourier phase and exponential normalization
is exactly exp(−c₀w²/z), since pj=c₀D². The Jacobian cancels
the remaining left scale. The normalized dual vacuum integrand is

    exp[−c₀w²/z+c₀/y] (1−exp(−pD/z))(1−exp(−p/y)) / (√z √y).

The range is |w|≤D^(3/2)/2. Work with the real part. The
[uniform checker](../scripts/einstein_uniform.py) uses four overlapping
closed interval enclosures covering 0≤s≤1/√19 and 2048 panels covering
0≤w≤2. Each interval evaluation encloses every value in its rectangle.
Both roots stay on the analytic branch with positive real part.
Double by conjugation. Include s=0 only in the regular part after
dropping exp(−pD/z). The following error bounds restore all omissions.

* Write A=4 exp(c₀/r)/√r. On the core, Re(D/z)≥D/(1+4/D).
  The integral of the dropped piece has magnitude at most
  2A exp[−pD/(1+4/D)]. Maximize this at D=19.
* On 2≤|w|≤√D the magnitude is at most A exp(−c₀w²/2).
  Integrating both tails gives at most A exp(−2c₀)/c₀ by bounding
  1 by w/2 on the positive side. Further out, w²/(1+w²/D)≥D/2,
  giving A D^(3/2) exp(−c₀D/2). This term decreases for D≥19.
* For the dual-primary error use L≤gD with g=0.253 and bound
  V(L,H)≤exp[c₀(L+H)]. The scaled error is at most

      D² √(gH/r) [exp(c₀(H−(1−g)D)) + B(1/2) exp(−c₀D)].

  Both summands decrease for D≥19 by logarithmic differentiation.
  Evaluate at 19. No pointwise replacement of the unknown spectrum
  by its asymptotic density is involved.

| r | Core enclosure | Dual primary error bound | Null and outer errors combined |
|---|---:|---:|---:|
| 13.5 | [0.14938, 0.15056] | 0.002680 | 2 × 10⁻¹⁵ |
| 10 | [0.33370, 0.33632] | 3 × 10⁻²⁸ | 2 × 10⁻¹⁵ |

The scaled lower bound at R minus λ times the upper bound at m
is >0.012. Take the conservative value 0.01. Undoing normalization
and using pdj=c₀D proves the displayed N(J) bound. A second cover
with twice as many subdivisions in each direction also passed.

## Interpretation and priority

[Pal, Qiao and Rychkov](https://arxiv.org/pdf/2212.04893#page=22)
establish accumulation at the shifted threshold. [Pal, Qiao and
van Rees, Corollary 4.6](https://arxiv.org/pdf/2505.02897#page=23)
give detailed fixed-spin asymptotics including shrinking windows.
The exponential rate here agrees with the established scale
exp(4π√((21/8)j)). The quantitative question addressed here is a
concrete lower bound starting at a specified finite spin, under
stronger hypotheses and for one fixed window. We have not verified
priority for these constants. The starting value is sufficient, not
a claimed sharp transition. A count with multiplicity supplies no
lower bound of the same size on distinct dimensions.

## Replay

Python 3.14, python-flint 0.9.0. Follow the live allowance rules.
The first three scripts use the frozen packet. The last two lines
are optional search reproduction in a fresh location.

```sh
python scripts/research_quota_guard.py
python scripts/einstein_joint_verify.py
python scripts/einstein_joint_referee.py
python scripts/einstein_joint_probes.py
python scripts/einstein_fixed_spin.py
python scripts/einstein_fixed_referee.py
python scripts/einstein_uniform.py
python scripts/einstein_uniform_referee.py
python tests/test_einstein_joint.py -v
work=$(mktemp -d)
python scripts/einstein_joint_search.py "$work/case.json"
```

## Independent uniform challenge

The third fresh referee, given the target and scaling but no numerical
results or source code, independently passed the uniform bound using
Gaussian moments instead of quadrature. All three first verdicts were
positive. The verifiers share Arb arithmetic. The lead replayed each
one. No external peer review has occurred.

For clarity, here is the argument behind the [Gaussian replay](../scripts/einstein_uniform_referee.py)
in the notation of this report. Let K=z^(-1/2) exp(−c₀w²/z) and
G(y)=y^(-1/2) exp(c₀/y)(1−exp(−p/y)). On |w|≤2 put b=4c₀/5.
Then |K|≤exp(−bw²), since 1+4/19<5/4. Its two phase terms
atan(sw)/2 and −c₀sw³/(1+s²w²) have opposite signs. The square
of their sum is bounded by s²w²(1/4+c₀²w⁴). Use cos θ≥1−θ²/2
and (1+s²w²)^(−1/4)≥1−s²w²/4. For the positive term bound the
exponential below by exp(−c₀w²). For losses use upper bounds.
Writing Iₙ(t) for the full-line integral of w^(2n)exp(−tw²), this
gives a lower integral for Re K on the core of

    I₀(c₀)−exp(−4c₀)/(2c₀)−I₁(c₀)/76−(I₁(b)/4+c₀² I₃(b))/38.

Multiply by G(R)−λG(m)>0. On Re y=r bound |G| by
Uᵣ=p exp(c₀/r)/r^(3/2) using the integral of the exponential difference.
Differentiation gives |G'|≤Mᵣ=exp(c₀/r)/√r ×
[(1/(2r)+c₀/r²)p/r+p/r²]. Thus the variation loss is at most
(Mᴿ+λMᵐ)/(19^(3/2)b), where superscripts label temperatures.
Use U=Uᴿ+λUᵐ for the left null loss 4U exp(−19p/(1+4/19)) and
twice U times the two outer Gaussian bounds from the main argument.

For the dual primary estimate take A=max(1/2,1/D+Dx²) and
T=r+x²/r before the second S transformation. For l=1/D−ix and
y=r+ix, A/|l|≤D and T/|y|≤√(1+1/400). Use the prefactor
1.01 D^(3/2), bound A+T by 1/D+D/4+r+1/(4r) and maximize at
D=19 by monotonicity. The replay gives a scaled lower bound
>0.0145101. We report only 0.01, supported by both methods.
