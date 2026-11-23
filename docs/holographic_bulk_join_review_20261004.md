# Independent Analytic Join Audit

October 4, 2026. Bounded audit; sole written artifact is this file.
No parent numerical module/suite or additional agent was run. The
standalone symbolic checks below passed in memory.

Status: final bounded review frozen. The final section records subsequent
parent-reported numerical evidence separately from the analytic proofs.

## Result and Domain

The isolated join has a unique distributional regulator limit at a fixed
observation point `y=(T,rx,Yx)` with

```text
0 < |T| < a = arccoth(rx),   rx>1.                              (1)
```

For the actual smooth, source-gapped preparation, the exact endpoint
products and the discontinuity contracted with frozen initial data have
the SAME limit on this domain. Their finite-regulator values need not
agree. There is no additional endpoint contact from the converging source
jets. This statement does not cover a subsequent singular causal fold or
a simultaneous infinite-boost/boundary limit.

An exact simplification is available: throughout the relevant causal
ball, the COMPLETE corrected TT kernel's discontinuity is algebraic.
Its hypergeometric term has no discontinuity there. Five explicit
coefficients below reduce the integral to radial finite parts; a second
reduction needs only angular harmonics 0, 1 and 2 of the initial scalar.
Neither reduction substitutes a homogeneous Einstein mode sum.

There is also a controlled local result: for reflection-even data,
the spatial join starts as minus one half of `N T^2` times the spatial
traceless Hessian of `F0`. For the actual nonzero compact source this
cannot vanish identically. This establishes nontriviality near the join,
not a value or sign for every component at the parent's `T=.2` point.

## Inputs and Conventions

Read [research state](RESEARCH_STATE.md), the complete
[cap/exchange review](holographic_bulk_exchange_review_20261004.md), the
[inverse argument](holographic_bulk_inverse_argument_20261004.md), and
[causal review](holographic_bulk_causal_review_20261004.md). Primary local
sources inspected were [hep-th/9902042v1](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt),
especially (5.6), (5.13), (5.16)-(5.23), (5.43)-(5.51);
[0805.0150v2](../data/derived/holographic-bulk-causal-v1/0805.0150v2.txt),
its action-stationarity matching equation (2) and scalar example; and
[2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt),
(4.30), (4.41)-(4.44). Source definitions were checked in the compact
source protocol and the parent's source-grid implementation, read only.

Use `N=r^2-1`, `ds^2=-N dt^2+dr^2/N+r^2 dY^2`, and the complete
trace-reconstructed `G2` of the inverse audit, without `32pi G`.
`C2=i(U_upper-U_lower)` is observation-first. The upper relative argument
is `T-i eta`, its source is at `+i eta`; the lower is the converse.
All indices in what follows are Lorentzian. Thus

```text
J_eta = i integral r dr dY [U(T-i eta) dF(+i eta)
                           -U(T+i eta) dF(-i eta)],
J     = integral r dr dY C2_mn{}^{tb}(y;0,r,Y) partial_b F0.
```

The last notation includes the separate initial time derivative. Let
`n` be the future unit normal, `Pi0=n.F`, and `D` the slice derivative.
With `dSigma=r dr dY/sqrt(N)`, the invariant formula is

```text
J_mn = integral dSigma [C_mn,nn Pi0 - C_mn,ni D^i F0].            (2)
```

This fixes the normal sign and lapse. Reflection gives `Pi0=0`, but
does not remove the second term.

## Compact Support: Exact Geometry

Write `ax=sqrt(rx^2-1)`, `A=ax sinh T`, `B=ax cosh T`, and
`K=sqrt(1-A^2)`. On the initial hyperbolic plane,

```text
Z = rx r cosh(Y-Yx) - B sqrt(r^2-1) = K cosh chi.                (3)
```

The last equality follows by an H2 isometry: the spatial projection of
the observation embedding vector has squared norm `-K^2`. Its normalized
projection is the center of the `chi` coordinates. The direct causal
support is `Z<=1`, hence `chi<=chi_c=acosh(1/K)`. On this ball `K<=Z<=1`;
there is no antipodal branch `Z=-1`.

The distance `d` of the center from the wedge's geodesic boundary obeys
`cosh d=rx/K`. Since `rx>1`, `d>chi_c`: the entire closed causal ball
lies strictly inside the Rindler slice. Equivalently its sharp coordinate
bounds are

```text
coth(a+|T|) <= r <= coth(a-|T|),
|Y-Yx| <= asinh(ax sinh(|T|)/rx).                               (4)
```

For the radial extrema set `Y=Yx`, write `r=coth u`, and solve
`cosh(a-u)=cosh T`. For the Y bound, minimize (3) over r; the minimum
is `sqrt(rx^2 cosh^2(Y-Yx)-B^2)`. These are proofs of the parent's
proposed bounds, not quadrature observations.

At `(.2,2.4,.35)`, `a=.4436515975`, `K=.8983583667`,
`chi_c=.4713176023`, `d=1.6387756455`, and
`1.7624848787<=r<=4.1851185563`. Thus the parent's box
`[1.2,6] x [-2,2]` contains the support with a positive margin.

The parent's polar chart is also exact. With `c=rx/K=cosh d` and
`b=B/K=sinh d`, set
`X0=c cosh chi+b sinh chi cos theta`,
`X2=b cosh chi+c sinh chi cos theta`, `X1=sinh chi sin theta`.
Then `r=sqrt(1+X2^2)`, `Y=Yx+atanh(X1/X0)` and
`r dr dY=X2 sinh chi dchi dtheta`. The proposed smooth window equal
to one below `.55` and zero above `.8` contains the complete causal
support and is strictly inside the wedge, since `.471318<.55<.8<d`.

## Exact Algebraic Discontinuity

Take `T>0`; negative T reverses the scalar discontinuity sign while
retaining the corresponding geometric tensor factors. Put `x=(1+Z)/2`.
The complete invariant scalar is

```text
g(x)=3(2x-3)/(32pi x^(5/2) sqrt(x-1))
     -3/(10pi) 2F1(2,4;7/2;1-x).
```

For `K<=Z<1`, `x>1/2`. The hypergeometric argument lies between 0 and
1/2, where that branch and its derivatives are analytic and real.
The physical upper value has `Z+i0`, so `sqrt(x-1)=+i sqrt(1-x)`.
Consequently

```text
i Disc g = 3(Z-2)/(2pi (1+Z)^(5/2)) (1-Z)_+^(-1/2).             (5)
```

This is the discontinuity of the FULL g on this domain, not a replacement
of the Euclidean inverse by a separately integrated scalar-projector
branch. In particular the regular hypergeometric contribution is still
needed for the Euclidean inverse and other continuation domains.

Here is a directly usable full bitensor formula. Define
`p_m=partial_m Z`, `q_a=partial'_a Z` and the continued parallel propagator

```text
P_ma = -partial_m partial'_a Z + p_m q_a/(1+Z),
T1 = g_mn g_ab,
T2 = p_m p_n q_a q_b,
T3 = P_ma P_nb + P_mb P_na,
T4 = g_mn q_a q_b + p_m p_n g_ab,
T5 = (P_ma p_n+P_na p_m)q_b + (P_mb p_n+P_nb p_m)q_a.
```

Then `C_mn,ab=sum_i A_i(Z) Ti`, with
`w_j=(1-Z)_+^(-j-1/2)` and

```text
A1 =  (2Z^3+4Z^2-3Z-2) w0 / [8pi(1+Z)^(5/2)],
A2 = -(Z-2)(2Z^2+1)    w2 / [8pi(1+Z)^(9/2)],
A3 = -(2Z^3+4Z^2-Z-6)  w0 / [8pi(1+Z)^(5/2)],
A4 =  (2Z^3+4Z^2-7Z+6) w1 / [8pi(1+Z)^(7/2)],
A5 =  (2Z^3+2Z^2-5Z+4) w1 / [8pi(1+Z)^(7/2)].                 (6)
```

These follow by reconstructing all five corrected coefficients and
absorbing the geodesic-vector denominators into them. In particular
`G2_coefficient=4G5-3G4`; the retained erroneous printed coefficient must
not be used. Source indices must subsequently be raised with `g_L`.

The powers `w1,w2` are distributions, NOT integrable positive functions:
`w1=2 partial_Z w0`, `w2=(4/3) partial_Z^2 w0`. This canonical extension
is fixed by the analytic boundary values and has no adjustable null-shell
delta term. The half-integer analytic families give (6) distributionally,
including the light cone. In particular, direct integration of only the
timelike pointwise values would give a spurious divergence.

## Radial Reduction and Conserved-Source Reduction

In the boosted polar coordinates, `dSigma=sinh chi dchi dtheta
=dZ dtheta/K`. After angular integration, every term of the direct
formula (2),(6) is a one-dimensional finite part on `[K,1]`. It can be
evaluated with no small imaginary regulator. For example,

```text
FP integral_K^1 h(Z) w1 dZ
 = integral_K^1 [h(Z)-h(1)]/(1-Z)^(3/2) dZ
   -2h(1)/sqrt(1-K),

FP integral_K^1 h(Z) w2 dZ
 = integral_K^1 [h(Z)-h(1)-(Z-1)h'(1)]/(1-Z)^(5/2) dZ
   -2h(1)/[3(1-K)^(3/2)] +2h'(1)/sqrt(1-K).                    (7)
```

Both remaining integrands are integrable. The substitution
`u=sqrt(1-Z)` removes their residual square-root endpoint behavior.
There is no artificial surface at `chi_c`: its terms are already in
these finite parts.

A further exact reduction uses transversality, not an assumption that
conserved sources annihilate all projector terms. The initial slice is
totally geodesic. Extend n by normal geodesics. Source transversality
therefore implies `D_i C_n{}^i = nabla_n C_nn` on the slice. Since the
causal support is compact in its interior, distributional integration by
parts in (2) gives

```text
J_mn = integral_H2 dSigma [C_mn,nn Pi0 + F0 nabla'_n C_mn,nn].    (8)
```

One may insert a smooth compact window equal to one near the causal ball
before this integration by parts. There is then no horizon, conformal,
or artificial light-cone boundary term to discard.

Formula (8) needs only low angular moments. On the initial slice
`n.Z=A` is constant. Put `v_m=P_ma n^a=-partial_m A+A p_m/(1+Z)`.
The full normal-normal contraction is

```text
C_mn,nn = (-A1+A^2 A4)g_mn + (A^2 A2-A4)p_m p_n
          +2A3 v_m v_n +2A A5(v_m p_n+v_n p_m).                 (9)
```

For the normal derivative in (8), use `Z'=A`, `A'=-Z`,
`p_m'=partial_m A`, `(partial_m A)'=-p_m`. These follow from the source
normal geodesic `X(sigma)=X cos sigma+n sin sigma`; they include the
normal's parallel transport. Differentiating (9) is an exact prescription,
although it can introduce `w3`, requiring one more Taylor subtraction.

At fixed chi, `p_m` is affine in `cos theta,sin theta`. Equation (9) and
its normal derivative are thus polynomials of angular degree at most two.
Only moments 0, 1, 2 of `F0` (and `Pi0`, when present) are needed. For
each dimension-three boundary kernel, orient the angle so its initial
denominator is `d-e cos theta`, with `d>|e|`. The moments of its inverse
cube are exactly

```text
<1/D^3>          = (2d^2+e^2)/(2(d^2-e^2)^(5/2)),
<cos theta/D^3>  = 3de/(2(d^2-e^2)^(5/2)),
<cos 2theta/D^3> = 3e^2/(2(d^2-e^2)^(5/2)).                     (10)
```

Brackets mean angular average; rotate the moments back for general
orientation and retain the original kernel's normalization. For a
source point, `d=a_b cosh chi`, `e=b_b sinh chi`, with `a_b>|b_b|`
from the Euclidean source gap. Integrating these expressions against
the actual boundary profile gives its moments without spatial angular
quadrature. Equations (7)-(10) are an evaluated analytic reduction, not
a claimed elementary value for the remaining source/radial integrals.

## Why the Exact Endpoint Jets Have the Same Limit

At a fixed point satisfying (1), the null sphere is a regular level set:
`partial_chi Z=K sinh chi_c=|A|>0`. Each boundary value `U_+eta,U_-eta`
therefore converges separately as a distribution on the source slice.
Equations (5)-(6), or the corresponding analytic boundary values, exhibit
its finite order. On a compact neighborhood of the causal ball, the
source gap gives `dF(plus/minus i eta)->dF(0)` in every smooth-test
seminorm. A convergent family of distributions is uniformly bounded on
test functions there. It follows that

```text
U_+eta [dF(+i eta)-dF(0)] -> 0,
U_-eta [dF(-i eta)-dF(0)] -> 0.                                (11)
```

This is stronger than pointwise convergence of the jets. Although the
kernel's absolute value grows near the null sphere, that growth cannot
turn these vanishing smooth tests into an additional contact. For even
F, `F_t(+i eta)=i eta F_tt(0)+O(eta^3)` is generally nonzero at finite
eta; (11), not reflection alone, removes its contribution in this limit.

The noncompact remainder also vanishes. Choose a box containing the ball
with a positive margin. On its complement `Z>1` uniformly away from the
cut, and the two endpoint integrands agree at eta=0. Their first eta
derivatives admit an integrable majorant in regular source frames.
The source gap yields `|grad F|=O((r cosh Y)^-3)` there, uniformly for
small complex endpoint shifts. The complete kernel and its observation
derivatives obey the continued spacelike bound
`O((1+log(r cosh Y))/(r cosh Y)^2)`. The uniform complex version follows
from the same large-Z expansion in a sector about the positive axis;
the strict inequality in (1) keeps that sector away from its cuts.
An observation derivative also controls the endpoint displacement by
stationarity. Source-jet derivatives obey the same source-gap bounds.
Consequently a sufficient density bound for the endpoint difference is

```text
C eta * r/sqrt(r^2-1)
      * [1+log(r cosh Y)]/(r cosh Y)^5 dr dY.                    (12)
```

At infinity this is `O(eta r^-5 log r)` and exponentially integrable in
Y. At the bifurcation surface the normal and radial frames are regular;
`F_r` can be `O((r-1)^-1/2)` and `F_t=O(sqrt(r-1))`, but (2) leaves
only the integrable slice density `O((r-1)^-1/2)`. Thus (12), enlarged
on compact regions, proves an `O(eta)` exterior contribution. It does
not assert that a finite-eta integral vanishes outside the box.

For a fixed smooth window of the kind above, the interior convergence
also has an `O(eta)` bound, with a finite but unevaluated constant. On
a collar of the null sphere, Z is a valid transverse coordinate; the
analytic boundary-value families and their first eta derivatives are
uniformly bounded distributions of finite order. Equivalently use
`partial_eta U(T-i eta)=-i partial_T U(T-i eta)` and the smooth dependence
of the pullback on T in a compact subinterval of (1). Pairing this
derivative with the smooth source/window and integrating in eta gives
the bound. Off that collar ordinary analytic estimates suffice. Combining
with (12) proves `J_eta=J+O(eta)` for both endpoint prescriptions. This
does NOT give a numerical error bar without bounding its constant, and
does not establish nonzero `J_YY` at `.2` from the parent's finite-eta
sequence. A local window and the full slice have the same limit.

No relation between eta and an added free initial datum is needed or
available to adjust J: the complete inverse and its boundary values
already fix it. The general action-matching prescription in 0805.0150
does not supply an independent adjustable datum for this specified
covariance, nor justify replacing its projector by an Einstein-only one.

## Controlled Small-Time Nonzero Test

For an interior point, take T sufficiently small that the causal ball
lies in a fixed normal neighborhood. The complete inverse's leading
short-distance symbol is `P_TT(k)/k^2`, with

```text
P_ab,cd = (pi_ac pi_bd+pi_ad pi_bc)/2 - pi_ab pi_cd/2,
pi_ab = g_ab-k_a k_b/k^2.
```

This is the local symbol of the specified covariant inverse, not a
homogeneous Einstein Fock projector. Its causal equal-time jet is

```text
partial_T C_ij{}^{kl}|0 = N/r * S_ij{}^{kl} delta(r-rx)delta(Y-Yx),
S_ij{}^{kl} = delta_(i^k delta_j)^l - gamma_ij gamma^kl/2.        (13)
```

Temporal-source components have zero first jet. One direct check of the
normalization is to integrate the complete flat singularity over its
small causal disk. The three analytically continued radial/angular
moments, divided by proper time, are `M0=2pi`, `M2=-2pi`, `M4=2pi/3`.
The trace and symmetric coefficients are respectively
`(M0+3M4+10M2)/(32pi)=-1/2` and
`(M0+3M4-6M2)/(32pi)=+1/2`, giving precisely S. Curvature corrections
are higher order. This uses finite parts, including the null shell.

Stationarity and source transversality then give
`partial_T C^{ti}=r^-1 partial_j(r C^{ji})+Gamma^i_ab C^{ab}`.
Insert (13), integrate against `r partial_i F0`, and obtain, for even F,

```text
J_ij(T,x) = -N(x) T^2/2
             * [D_i D_j F0-gamma_ij D^2 F0/2](x) + O(T^4).      (14)
```

The expansion is on compact interior sets for the analytic gapped data.
The reflection parity makes these spatial components even in T. The
normal components start later; (14) must not be interpreted as a formula
for `J_tt`. In particular `J(0)=0` and its first time jet vanish, while
the second spatial jet generally does not. Initial value/first-jet
agreement cannot identify the cap leg with `3G H[F]` at finite time.

For the actual angularly uniform cylinder preparation, F0 is a positive,
nonzero, real-analytic radial function on the global H2 initial slice
and decays at its conformal boundary. If its spatial traceless Hessian
vanished on the open wedge, analyticity would make it vanish globally.
For a radial function this requires `f''-coth(R) f'=0`, hence
`f=A0 cosh R+B0`. Decay forces both constants to zero, a contradiction.
Thus the actual join cannot vanish identically near T=0. This proof
does not fix its value at the parent's particular observation point,
or exclude component zeros and cancellations in the selected diagram.

## Pinches, Horizons and the Full Diagram

The direct null sphere is the only cut relevant to this isolated,
pre-boundary join. It is handled by (6)-(7); the gapped source adds no
second singular factor there. At `|T|=a`, K vanishes and the compact-ball
argument fails as support reaches the conformal boundary. At infinite
boost the causal support can accumulate toward the horizon. Constants
in (11)-(12) are not uniform in those limits. A vanishing finite-time
spatial face therefore does not remove a later modular horizon term.

Likewise (4.41)-(4.44) of 2512.11754 retain region-labelled vertices.
Shrinking contour pieces in the full two-vertex product requires control
of their simultaneous singularities. The proof here does not exclude a
pinch in that later product and cannot replace its common-contour
prescription by a product of separately sharpened distributions.

The selected placement remains, in the review's normalization,
`-9G/(32pi) integral (H[F]+J_F):H[c_f]`, with unit composites dividing
by two. The physical observation-first sign used in (5),(14) agrees with
that convention. The printed opposite discontinuity changes all signs
together. No cancellation with the HW charge, completed causal fold,
full order-G entropy, or new physical mode is inferred here.

## Executable Symbolic Checks

This block writes no files and imports no parent modules. It checks all
five coefficients, finite-part derivative factors, the local TT jump,
and the three exact source angular moments. Distribution existence,
tail estimates and domain qualifications are the arguments above, not
claims proved by SymPy.

```python
import sympy as s
z = s.symbols('z', positive=True)
x = (1+z)/2
d = x*(x-1)
g = 3*(z-2)/(2*s.pi*(1+z)**s.Rational(5,2)*s.sqrt(1-z))
gp, gpp = 2*s.diff(g,z), 4*s.diff(g,z,2)
c1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
c3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
c4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
c5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
c2 = 4*c5-3*c4
w = lambda j: (1-z)**(-s.Rational(1,2)-j)
expected = [
    (2*z**3+4*z*z-3*z-2)*w(0)/(8*s.pi*(1+z)**s.Rational(5,2)),
    -(z-2)*(2*z*z+1)*w(2)/(8*s.pi*(1+z)**s.Rational(9,2)),
    -(2*z**3+4*z*z-z-6)*w(0)/(8*s.pi*(1+z)**s.Rational(5,2)),
    (2*z**3+4*z*z-7*z+6)*w(1)/(8*s.pi*(1+z)**s.Rational(7,2)),
    (2*z**3+2*z*z-5*z+4)*w(1)/(8*s.pi*(1+z)**s.Rational(7,2)),
]
actual = [c1, c2/(z*z-1)**2, c3, c4/(z*z-1), c5/(z*z-1)]
assert all(s.simplify(a-b) == 0 for a,b in zip(actual,expected))
assert s.simplify(2*s.diff(w(0),z)-w(1)) == 0
assert s.simplify(s.Rational(4,3)*s.diff(w(0),z,2)-w(2)) == 0
beta = lambda a,b: s.gamma(a)*s.gamma(b)/s.gamma(a+b)
M0 = s.pi*beta(1,s.Rational(1,2))
M2 = s.pi/2*beta(2,-s.Rational(1,2))
M4 = s.pi/8*beta(3,-s.Rational(3,2))
assert s.simplify((M0+3*M4+10*M2)/(32*s.pi)) == -s.Rational(1,2)
assert s.simplify((M0+3*M4-6*M2)/(32*s.pi)) == s.Rational(1,2)
a,b = s.symbols('a b', positive=True)
R = s.sqrt(a*a-b*b)
q = (a-R)/b
moments = [(2*a*a+b*b)/(2*R**5), 3*a*b/(2*R**5), 3*b*b/(2*R**5)]
assert all(s.simplify(s.diff(q**ell/R,a,2)/2-moments[ell]) == 0
           for ell in range(3))
h,c,t = s.symbols('h c t', real=True)
X0 = s.cosh(h)*s.cosh(c)+s.sinh(h)*s.sinh(c)*s.cos(t)
X2 = s.sinh(h)*s.cosh(c)+s.cosh(h)*s.sinh(c)*s.cos(t)
X1 = s.sinh(c)*s.sin(t)
det = s.diff(X2,c)*s.diff(X1,t)-s.diff(X2,t)*s.diff(X1,c)
for v in [det-X0*s.sinh(c), X0*X0-X1*X1-X2*X2-1]:
    assert s.trigsimp(s.simplify(s.expand(v))) == 0
print('PASS: causal coefficients, TT jump, angular moments, polar chart')
```

The first polar-chart replay left an unsimplified trigonometric identity
and failed an exact-zero assertion. Expansion followed by algebraic and
trigonometric simplification reduced it to zero; no formula was changed.

## Addendum: Spectral Finite Parts and Independent Small-Time Challenge

The proposed Chebyshev method is mathematically consistent. This is an
audit of its functional and local coefficient, not a run or acceptance
of the parent's source samples, degree sequence, or numerical value.

Set `u=1-Z`, `L=1-K`, and define the interpolant with its ACTUAL
coefficients by `p(u)=sum_n c_n T_n(2u/L-1)`. If
`T_n(2v-1)=sum_k a_nk v^k`, then exactly

```text
Lambda_j[p] = FP integral_0^L u^(-j-1/2) p(u) du
 = L^(1/2-j) sum_n c_n mu_jn,
mu_jn = sum_k a_nk/(k+1/2-j).                                  (15)
```

Analytic continuation of each monomial integral proves this formula;
no denominator vanishes for integer k,j. Computing the polynomial and
the entire sum for mu in exact integers/rationals avoids cancellation
inside those moments. Only then convert the resulting moments to the
working precision. Useful dimensionless checks for `n=0,1,2` are

```text
j=0:   2,   -2/3,   -2/15
j=1:  -2,      6,   -38/3
j=2: -2/3, -10/3,    94/3.                                    (16)
```

The challenge is approximation error, not the polynomial functional.
Let `e=h-p`, with derivatives below taken in u. Taylor subtraction gives
the explicit bounds

```text
|Lambda_0[e]| <= 2 sqrt(L) ||e||_infinity,
|Lambda_1[e]| <= 2|e(0)|/sqrt(L) +2 sqrt(L)||e'||_infinity,
|Lambda_2[e]| <= 2|e(0)|/(3 L^(3/2))
                 +2|e'(0)|/sqrt(L) +sqrt(L)||e''||_infinity.     (17)
```

Thus uniform value accuracy alone does not control the last two
functionals. Exact Lobatto interpolation sets `e(0)=0`, but does not set
`e'(0)=0`; inaccurate angular/source samples also spoil the first
equality. Analyticity of the exact angular averages gives spectral
convergence in the needed derivative norms, but degrees 12/20/32 alone
are convergence evidence, not a certified error bound. For coefficient
noise a direct condition bound is
`L^(1/2-j) sum_n |mu_jn| |delta c_n|`. Exact moments do not remove
floating-point cancellation in the final weighted sum.

Four implementation details deserve explicit guards:

1. `u=0` is the NULL endpoint and maps to Chebyshev argument -1. A
   transform instead using `2(Z-K)/L-1` reverses every odd coefficient.
   Apply DCT endpoint half-weights only as required to produce the
   actual coefficients in (15), not again during moment contraction.
2. Interpolate the smooth coefficients h_j after removing w_j, using
   (6) directly. Reconstructing singular geodesic vectors and dividing
   by `Z^2-1` at the endpoint reintroduces removable numerical poles.
3. At `Z=K`, individual polar expressions may contain
   `sqrt(Z^2-K^2)` or a degenerate angular frame. The COMPLETE angular
   average in regular coordinate components is smooth in Z there:
   a Taylor expansion about the polar center leaves only even radial
   powers after angular averaging. Evaluate that endpoint by its regular
   limit, and preserve this cancellation in the angular sampling.
4. Carry the measure consistently: (2) uses `dZ dtheta/K`; the original
   coordinate contraction uses `X2 dZ dtheta/K`. An angular average
   rather than integral adds `2pi`. These are different representations
   of the same lapse factor, not optional normalizations.

For either proposed window, its value is exactly one on a neighborhood
of the ENTIRE causal support. Hence (15) is exactly window-independent;
there is no transition-window term in the removed distribution. At
finite eta the two windows can have different O(eta) slopes. Comparing
both to the unfitted (15) tests that distinction without changing the
finite-part extension.

An independent check of (14) uses the full flat Fourier projector rather
than the earlier position-space moments. In local inertial coordinates
let `Q=omega_E^2+|p|^2` and
`A_ijk=p_i delta_jk+p_j delta_ik-delta_ij p_k`. Direct contraction of
the covariant TT projector gives

```text
(G_E)_ij,tau k = -omega_E A_ijk/(2Q^2)
                 +omega_E p_i p_j p_k/(2Q^3).                  (18)
```

With the source time index RAISED in Lorentzian signature,
`U_L^{tk}=-i U_E^{tau k}`. Continuing the Fourier kernel makes
`omega_E` act as `-partial_t`. Put
`c1=sin(pt)/p`, `c2=-partial_(p^2)c1`,
`c3=(1/2)partial_(p^2)^2 c1`. The physical discontinuity is consequently

```text
C_ij{}^{tk} = -(i/2) A_ijk partial_t c2
               +(i/2) p_i p_j p_k partial_t c3,
partial_t c2 = t^2/2+O(t^4),
partial_t c3 = t^4/24+O(t^6).
```

Contracting with `i p_k Fhat0` yields
`Jhat_ij=t^2(p_i p_j-delta_ij p^2/2) Fhat0/2+O(t^4)`.
This is precisely MINUS `t^2/2` times the spatial traceless Hessian.
The direct projector contraction and both time-series factors were
independently checked with exact SymPy algebra, along with all nine
moments in (16); all passed, without parent imports or quadrature.

To fix the curved-coordinate coefficient, use source transversality and
the equal-time jet (13): integrating its spatial divergence against
`r partial_i F0` gives `partial_T^2 J_ij|0=-N STF(D_i D_j F0)`.
The Christoffel term supplies the spatial covariant Hessian; derivatives
of the lapse in the kernel density cancel under that integration by
parts. Equivalently proper time is `t=sqrt(N) T` at leading order.
Thus the factor N and minus sign in (14) survive this independent
challenge. Reflection permits the O(T^4) spatial remainder. This is
the REMOVED join followed by the small-T limit: a fixed-eta or arbitrary
joint eta,T limit is not this test, and no value at T=.2 follows from it.

## Final Bounded Assessment and Freeze

The final [parent protocol](holographic_bulk_join_protocol_20261004.md)
was inspected. The following results were supplied by the parent after
the analytic and spectral-method challenges above. They were NOT rerun
by this reviewer; this is not an independent numerical implementation
audit. The parent also reports successful replay of the review's
standalone SymPy assertions.

**Spectral method accepted within the stated domain.** Equations (6)
and (15) evaluate the specified complete-kernel distribution, rather than
fit an eta extrapolation. Exact Fraction arithmetic fixes the polynomial
finite-part moments; source/angular approximation and the final weighted
sum remain numerical. Reported degree 12-to-20 agreement is about
1e-12 in tensor norm, degree 20-to-32 agreement a few e-12, and angular
144-to-216 agreement about 1e-12. These are strong convergence controls,
but do not replace the derivative-error bounds (17) by a certified
interval. No certified-digit claim follows from the displayed precision.

At `(T,rx,Yx)=(.2,2.4,.35)` the reported regulator-free result is

```text
J_YY = 0.00010151639322189985.
```

This is accepted as the parent's converged numerical evaluation of the
isolated join in the analytically qualified domain. Its nonzero value is
numerical evidence at this point, not an interval-certified exclusion of
zero. At eta=.00125 the two reported localized exact-endpoint values
are `1.00461699219e-4` and `1.0096387738e-4`. Their distinct approach to
the same unfitted value is consistent with the proved window-independent
limit and window-dependent O(eta) errors. The existence/equivalence proof
comes from the support and distributional estimates above, not those
two numbers.

**Small-time coefficient independently supported by the full tensor
evaluation.** For spatial component order `(rr,rY,YY)`, the parent's
unfitted prediction for `J_spatial/T^2` is
`[-9.92430579e-5,-9.32268616e-5,.00272100647]`. The relative errors from
the actual finite-part kernel are reported as

| T | Relative Error |
| --- | --- |
| .1 | .0167023209951 |
| .05 | .00417056798083 |
| .025 | .00104238067863 |

The approximately fourfold decrease on halving T agrees with the
O(T^2) error in `J_spatial/T^2` implied by (14). It checks the sign,
normalization and lapse factor against the full tensor calculation,
independently of the local Fourier derivation. It does not promote a
small-time truncation to the finite-T result above.

**Finite-cap Ward control accepted as reported, with failure retained.**
The 36-point volume/six-face discrepancy `1.63225e-5` failed the frozen
`1e-5` target. On the unchanged domain the 54-point discrepancy
`3.44347e-7` passes it. The reported exact time-face flux is
`-2.55034434255e-6`, while substituting frozen initial gradients gives
`-2.6583990374e-6`, a `4.23687%` discrepancy. These are the finite-cap
`rr` control's time faces at the protocol's endpoint regulator, not
components of the removed full-slice J. The comparison supports keeping
the full complex endpoint jets at finite eta; it does not contradict
their common removed limit.

This closes the bounded analytic join review: compact causal support,
exterior control, the canonical finite-part reduction, its spectral
functional, and the local small-time coefficient have been addressed.
The reported numerics supply convergence evidence for the actual source
and finite-cap identity, without adjusting those analytic targets.
The later causal fold and its products, horizon/surface matching, full
same-order interacting ledger and entropy comparison remain open. No
homogeneous Einstein factorization, reflection-only cancellation,
completed selected diagram, or full order-G claim is accepted here.
