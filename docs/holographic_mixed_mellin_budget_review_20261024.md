**Independent model scrutiny of the complex Mellin error budget**

2026-10-24. The pointwise exact-arithmetic pole, mesh, and finite-window
inequality survives this audit. I found no counterexample under the
specified amplitude, logarithm, contour, and lattice conventions. The
narrow source-integration consequence proposed subsequently by the parent
also follows, including its factor `tanh(pi L)/2`. This is model scrutiny,
not human peer review. The scientific goal remains incomplete.

Two premises deserve explicit statements: the spectral truncation is of
the *reduced* amplitude with its exact regular constant; and a spatial
envelope used with a mesh estimate must cover its shifted contours.
Below is an exact counterexample to the alternative truncation convention,
and a counterexample to factoring the central spatial magnitude out of
the displayed mesh majorant. Neither invalidates the stated pointwise
argument or the parent's subsequently proposed source envelope.

The inputs are the [prospective argument](holographic_mixed_mellin_budget_argument_20261024.md),
the [October 1 amplitude and inverse review](holographic_mellin_inverse_review_20261001.md),
and the [continued-log contour review](holographic_mixed_interacting_contour_review_20261024.md).
I also inspected the formula implementations in
[the new evaluator](../scripts/holographic_mixed_mellin_budget.py), and
read [Locke's domain review](holographic_mixed_domain_budget_review_20261024.md)
for the definitions consumed by the source-integration consequence.
I did not duplicate its source-disk or modular-tail derivation or replay
its interval calculations. No prospective convolution algorithm is
reviewed here.

The object bounded must be the coefficient of physical G. To remove a
possible ambiguity in the argument's notation `M`, write

```text
mathcal M = M_1/G,
S_N(t) = sum_(m=0)^(N-1) w_m/(t-2m),
w_m = (1-D)_m^2/[m!(m+1)!],
mathcal M_N(-2alpha,2(alpha+beta))
  = [8D^2/Gamma(D)^2] alpha beta S_N(2(alpha+beta)) - C0,
C0 = 2D^2 Gamma(2D-1)/Gamma(D)^4,
D=3/2, H=1.
```

The constant `C0` is exact, independent of N, and has the minus sign
shown. The explicit pinch correction is added separately in each
channel. Its presence does not remove `m=0` from `S_N`. The amplitude
and constants refer to unit two-point normalization and the specified
zero independent finite scalar quartic. Changing the contact prescription
or retaining an extra factor of G changes the target. The inspected
existing `kernel` and `mellin_limit` use the required reduced truncation.

For fixed supplied logs, let `F1` denote the exact three-channel tree
function, and `F1_(N,h,n)` its exact finite lattice expression, including
the same exact three explicit residues. The reviewed conclusion is

```text
|F1 - F1_(N,h,n)| <= Bpole + Bmesh + Bwindow.
```

Here the three B terms are those in the prospective argument, evaluated
at the same logs and central contour. The measures are `dx dy/(2pi)^2`
and `h^2/(2pi)^2`; the retained square is `|k|,|l|<=n`. Required inputs
are `N>=2` integer, `h>0`, `n>=0` integer, `0<c<1/2`, and
`0<r<min(c,1/2-c)`. The intended positive-cutoff construction gives
`n=ceil(cutoff/h)>=1`. All logs are finite and continued as specified,
and the phase gap is strictly positive.

The phase calculation is correct. With
`p=Im LU`, `q=Im(LU-LV)`, the modulus of the oscillatory factor is
`exp(-p x-q y)`, including the minus signs. The diameter of `{0,p,q}`
is `max(|p|,|q|,|p-q|)`. Its midpoint lambda is the minimax choice for
the three tilts `p-lambda`, `q-lambda`, and `lambda`. They all lie in
`[-pi+eta/2,pi-eta/2]`. Multiplying the three split exponentials
recovers the original phase exactly; no absolute value of a complex
cross-ratio is substituted into the inverse.

The channel transformations give the following independent check of
both the phase domain and the asymmetric real powers. Write
`uR=Re LU`, `vR=Re LV`.

| Channel logs | Transformed (p,q) | Full external magnitude |
| --- | --- | --- |
| `(LU,LV)` | `(p,q)` | `exp[(a+b)uR-b vR]` |
| `(LV,LU)` | `(p-q,-q)` | `exp[(D-b)uR+(a+b-D)vR]` |
| `(-LU,LV-LU)` | `(-p,q-p)` | `exp[(D-a)uR-b vR]` |

Thus eta is invariant, including at asymmetric shifted contours. The
second channel has `D-b`, whereas the third has `D-a`. One must
rechoose lambda for each transformed pair before using the split;
sharing eta does not mean sharing lambda. For example `p=q=3pi/2`
has `eta=pi/2` and `lambda=3pi/4`. The second channel needs
`lambda=-3pi/4`; reusing the original value would give a tilt
`-9pi/4`, outside the Gamma moment strip. The uniform constants in the
argument avoid this problem because they depend only on eta.

A smaller *proved* positive gap may replace the actual eta everywhere.
It increases the bounds, since the relevant sine factors increase on
`0<eta<=2pi`. Setting eta to zero, resetting a crossed logarithm to a
principal value, or using a gap inferred only from sampled sources is
not covered. The three second logarithms remain within `|Im L|<2pi`,
so the explicit residue has no nonzero pole in this domain; its zero
at `L=0` is removable.

The moment normalization is also correct. Substituting
`t=log(q/(1-q))` in the beta integral gives

```text
Gamma(a+ix)Gamma(a-ix)/Gamma(2a)
  = integral_R exp(ixt) [2cosh(t/2)]^(-2a) dt.
```

Fourier inversion, then analytic continuation within the absolutely
convergent strip, gives exactly

```text
J0(a,k) = integral_R |Gamma(a+ix)|^2 exp(-kx) dx/(2pi)
        = Gamma(2a)/[2cos(k/2)]^(2a),       a>0, |k|<pi.
```

As an external formula cross-check, this is
[DLMF 5.13.2](https://dlmf.nist.gov/5.13.E2) with its parameter
`b=(pi-k)/2`. There is no missing `2pi`, factor of two, or Gamma
normalization. Recurrence gives `J2(a,k)=J0(a+1,k)`, and
Cauchy-Schwarz gives `J1<=sqrt(J0 J2)` with the same tilted positive
measure.

An even-moment numerical check cannot by itself distinguish the two
tilt signs: both J0 and J2 are even functions of k. The signed first
moment supplies an analytic discriminator,

```text
integral_R x |Gamma(a+ix)|^2 exp(-kx) dx/(2pi)
  = -dJ0/dk = -a tan(k/2) J0(a,k).
```

For positive k the distribution is tilted toward negative x. This
agrees with the phase above. The parent's direct even-moment tests
are normalization and accuracy checks, not an independent test of this
sign. No new moment quadrature was run for this review.

The Euler rotation has the required sign. For `v>0` and
`|theta|<pi/2`, rotating the positive Euler ray to argument theta gives

```text
Gamma(v+it)
 = exp[i theta(v+it)] integral_0^infinity
       r^(v+it-1) exp[-exp(i theta)r] dr,

|Gamma(v+it)|^2
 <= Gamma(v)^2 cos(theta)^(-2v) exp(-2theta t).
```

The small arc vanishes because `v>0`; the large arc vanishes inside
the right half-plane. Set `t=-z`, `theta=lambda/2`. The resulting
factor is `exp(+lambda z)`, which cancels the third split tilt
`exp(-lambda z)`. Rotating by the opposite angle would not produce
the claimed cancellation. Since `cos(lambda/2)>=sin(eta/4)`, the
argument's B3 follows. The other two tilts obey the same cosine lower
bound, yielding the displayed J0a, J2a, and K.

The pole distance is
`gap=min(2(a+b),2-2(a+b))>0`. Positivity of the weights and
`sum w_m=W` imply `|S|,|S_N|<=W/gap`; positivity of the *amplitude*
is neither asserted nor needed. Substitution in the reduced amplitude
gives exactly `|mathcal M|<=P|alpha beta|+C0`. At `a=b=1/4`, an
independent simplification gives useful exact checks:

```text
g = sin(eta/4),
K(1/4,1/4,eta) = [24 g^(-5)+36 g^(-3)]/pi,
Bpole/(E1+E2+E3) = 27/[64 (N-1)^4 g^5].
```

In particular the real-log limit is `K=60/pi`, and the pole constant
reduces to the October 1 value. The constants diverge toward the
boundary eta=0; the argument supplies no uniform boundary estimate.

The spectral-tail estimate is valid for the stated truncation. For
`m>=N>=2`, `a+b<1` gives

```text
|2(a+b+i(x+y))-2m| >= 2(m-a-b) > 2(m-1) >= m,
sum_(m=N)^infinity w_m/|t-2m|
 <= (1/4) sum_(m=N)^infinity m^(-5)
 <= 1/[16(N-1)^4].
```

The bound is uniform in both frequencies. Multiplying by
`8D^2|alpha beta|/Gamma(D)^2` and integrating the tilted majorant
gives the proposed Ptail. No C0 contribution belongs in this difference,
and no additional contour gap divides Ptail.

There is an exact counterexample if “retain N poles” instead means
truncate the original residues and keep the original linear regular
term. Put `A_M=2D^2/Gamma(D)^2`, `W_N=sum_(m<N)w_m`, and
`Wtail=W-W_N`. Polynomial division gives

```text
mathcal M_N_raw(s,t)
 = -A_M sum_(m<N) w_m s(s+2m)/(t-2m) + R_1(s)/G
 = mathcal M_N(s,t) - A_M s Wtail.
```

The residual linear term is generically of order `N^(-3)`, since
`w_m ~ 1/(4pi m^4)`. This is not absorbed by the proposed `N^(-4)`
amplitude-tail bound. To see failure without an asymptotic or numerical
integration, take `alpha=beta=1/4`, hence `s=-1/2`, `t=1`, and `N=5`.
Every omitted spectral denominator is negative. Therefore

```text
|mathcal M - mathcal M_5_raw| >= (A_M/2) Wtail
                              >= (A_M/2) w_5,
w_5 = 49/393216.
```

The proposed pointwise tail is `A_M/[64*4^4]`, whereas the last lower
bound is `49/48` times that value. This is a strict counterexample to
the alternative convention, not to the reduced-amplitude theorem.
The necessary explicit definition is: truncate only S after the
infinite-sum cancellation, retaining C0 and the explicit residues
exactly. If a raw-residue implementation is used instead, its extra
linear term needs its own integrated, mesh, and window accounting.

For the mesh audit, let F be the holomorphic frequency kernel including
its external power and define

```text
Fhat(xi,zeta) = integral_R2 F(x,y) exp[-i(xi x+zeta y)] dx dy/(2pi)^2.
h^2/(2pi)^2 sum_(k,l in Z) F(kh,lh)
  = sum_(m,j in Z) Fhat(2pi m/h,2pi j/h).
```

For a nonzero m, shift `x -> x-i r sign(m)`, so
`Re alpha=c+r sign(m)` and the Fourier factor contributes
`exp(-2pi r |m|/h)`. The y shift is independent. The shifted tube
keeps `Re alpha,Re beta>0`, `Re(D-alpha-beta)>0`, and `0<Re t<2`.
The strict phase gap and Gamma decay give a uniform polynomial times
an exponentially decreasing majorant. Analyticity in a slightly larger
admissible tube also supplies the derivative decay needed for Poisson
summation. There is no unaccounted pole crossing.

The four signed axis families sum with
`rho=sum_(m>=1)exp(-2pi r m/h)`, and each of the four open quadrants
with `rho^2`. This proves the exact axis/corner multiplicities and the
`2pi r/h` exponent. The zero Fourier mode is the integral, not another
error term. There is no further factor two, four, or `(2pi)^(-2)` to
insert. Each shifted contour needs its own E1+E2+E3, as in the argument.

For the lattice window, rename the real tilt kappa to distinguish it
from a lattice index. Apply the Euler inequality with
`theta=sign(x)(pi-eta/4)/2`. Since
`|kappa|<=pi-eta/2`,

```text
|Gamma(a+j/2+ix)|^2 exp(-kappa x)
 <= Gamma(a+j/2)^2 sin(eta/8)^(-2a-j) exp[-(eta/4)|x|],
j=0,2.
```

This uses a strict interior rotation for every eta>0 and does not
assume monotonicity of a tilted Gamma density. With `d=eta/4`, the
normalized sums of this envelope are exactly

```text
(h/(2pi)) sum_(l in Z) exp(-dh|l|) = h/(2pi) coth(dh/2),
(h/(2pi)) sum_(|l|>n) exp(-dh|l|)
  = (h/pi) exp[-d(n+1)h]/[1-exp(-dh)].
```

The full sum includes the central point once. The tail includes both
signs and starts at n+1. Discrete Cauchy-Schwarz uses the same normalized
counting measure for j=0 and j=2. Multiplying the one-dimensional
estimates therefore supplies exactly the two-dimensional measure
`h^2/(2pi)^2`. The complement of the retained square is contained in
the union of the two coordinate strips; their intersection is counted
twice, safely. This proves the displayed window expression. It applies
to the reduced truncated amplitude because its weight sum is at most W.

The inspected evaluator matches these formulas. In particular,
`_absolute` returns K and the pole prefactor before division by
`16(N-1)^4`; `spatial` keeps the asymmetric powers; `mesh` enumerates
all eight shifted contours; and `window` correctly simplifies the
symmetric union bound to

```text
2 B3 Dfactor Tfactor [P A0(c)A2(c)+C0 A0(c)^2].
```

The cache includes working precision. The intended prospective string
inputs use Fraction for the exact decimal ceiling; the intended pilot
inputs reproduce the saved binary64 ceiling convention. These are
different input conventions, correctly distinguished in the current
call paths. Frequencies and special functions subsequently evaluated
in floating arithmetic still require separate numerical-error bounds.
This was a narrow formula inspection, not qualification of arbitrary
helper calls or a production inverse.

There is a normalization limitation on the prospective table with
`ur=vr=None`: its mesh term replaces every shifted spatial sum by one.
It is a coefficient before spatial envelopes, not automatically the
pointwise error divided by the central spatial sum. Writing
`Phi(a,b)=E1+E2+E3`, the generally valid coarse replacement is

```text
Phi_* >= max Phi(a,b)
         over the central contour and every axis/corner used,
pointwise total error <= Phi_* * (sum of the three stripped coefficients).
```

Taking `Phi_*=Phi(c,c)` is unjustified. For instance, with real
`LU=R`, `LV=0`, the corner `(c-r,c-r)` has crossed factors
`exp[(D-c+r)R]`, versus `exp[(D-c)R]` centrally. Their ratio grows
without bound as R grows. At `c=.25,r=.1,h=.04,eta=2pi,R=100`, a
small 70-digit formula check gave

```text
weighted displayed mesh majorant /
  (stripped mesh coefficient * Phi(c,c)) = 7192.971990946989... .
```

This is a counterexample to that factorization of the majorant, not
a measured inverse error and not a claim that this R occurs in the
physical source domain. The pointwise code retains every shifted Phi
and has no such defect. A resource target on the stripped table alone
is not an integrated entropy target.

The parent's subsequent all-source substitution supplies a valid,
more precise way to close this normalization issue. Consume Locke's
positive constants dplus, gA, gB and phase gap eta_* as given, uniformly
for `T>=1` and all real modular s. To avoid confusing the source
numerator with the pole count N, call it `Nsrc=d12 d34`. Then

```text
0<Nsrc<=dplus^2,
DA=|d13 d24|>=gA^2,       DB=|d14 d23|>=gB^2,
E1=Nsrc^(a+b) DA^(-a) DB^(-b),
E2=Nsrc^(D-b) DA^(-a) DB^(a+b-D),
E3=Nsrc^(D-a) DA^(a+b-D) DB^(-b).
```

All numerator exponents are positive and all denominator exponents
are negative for `0<a,b<1/2`, `D=3/2`. Consequently, independently
for every central or shifted contour,

```text
Phi(a,b) <= Phi_upper(a,b)
 = spatial(a,b, 2log(dplus/gA), 2log(gB/gA)).
```

This is simultaneous monotonicity in Nsrc, DA, and DB. It does not
require `2log(gB/gA)` to be a lower bound on the actual Re LV;
such an inference from separate lower bounds on DA and DB would be
invalid. Nor must the extremizing pair of logs be physically attained.
The monomial calculation is the reason the proposed substitution works.

Let eps_* be the existing pole+mesh+window formula evaluated with
eta_* and these two real log values, using Phi_upper at each contour.
Every contribution is positive and linear in its respective Phi, so

```text
sup_(sources, real s) |F1-F1_(N,h,n)| <= eps_*.
```

One may minimize over the finite set of admissible mesh shifts using
these upper factors: every candidate remains a proved bound. This
does not extrapolate an observed F1 convergence rate or allocate any
candidate lattice. The argument audits the mathematical substitution;
the parent's separate combined-budget script and its numerical outputs
were not inspected or executed in this review.

The source-normalization consequence has no missing mass or Bose
factor. With the exact fixed-D norm and the positive bilocal measures,

```text
dmu_ij = dnu_i dnu_j d12^(-D)/Zbar_T,       integral dmu_ij=1,
dmu_kl = dnu_k dnu_l d34^(-D)/Zbar_T,       integral dmu_kl=1,
Q1 = (1/2) integral_R ds w(s) integral dmu_ij dmu_kl F1,
w(s)=pi/[2cosh^2(pi s)].
```

If the unsmeared Mellin error is bounded uniformly in the sources by
eps(s), positivity and the triangle inequality give

```text
|delta Q1| <= (1/2) integral_R w(s) eps(s) ds.
```

Both bilocal measures have mass one, so their product also has mass
one. This is not a replacement by four independent normalized one-leg
measures and does not factorize F1. In particular `integral_R w=1`
and `integral_(-L)^L w=tanh(pi L)`. The all-s uniform eps_* yields
`eps_*/2` on the full line and `tanh(pi L) eps_*/2` on the compact
interval. No additional raw source-mass or intrapair supremum multiplies
this estimate. Numerical approximation of Zbar is not covered by using
the exact normalized measure in the proof.

Let `Qideal_(N,h,n;L)` be the exact source integral and exact compact
modular integral of the finite lattice expression, with exact residues
and exact norm. Let `T_Locke(L)` be Locke's bound for the omitted
*complete* normalized tree function, including all three residues.
For an admissible modular cutoff in that result, the combined
consequence is precisely

```text
|Q1_tree - Qideal_(N,h,n;L)|
 <= (tanh(pi L)/2) eps_* + T_Locke(L).
```

In Locke's notation this requires `L>=L0=sigma0/(2pi)`; its rounded
sufficient threshold is `L>=0.420889`. This combination uses the
proved Mellin K in the tail formula. It neither rederives that tail nor
omits the explicit residues on the two exterior half-lines. The
residues cancel only in the compact exact-arithmetic comparison between
the two Mellin representations, not in a truncation of the full modular
integral.

The exclusions are substantive:

- The resulting object is an absolute error bound for an ideal exact
  approximation to the specified perturbative tree coefficient. Source
  quadrature or compression, compact modular quadrature, and numerical
  norm errors remain additional terms. No four-source integration or
  finite-T coefficient was computed here.
- Gamma, logarithm, complex power, spectral summation, explicit-residue,
  and floating summation errors are excluded. In particular, budgets
  at saved binary64 logs bound the ideal expression at those logs;
  they do not bound source-coordinate or branch/input error. Numerical
  reuse of an identical approximate residue can cancel in a difference
  of two approximations without certifying its error against the exact
  tree function.
- High-precision evaluation and precision agreement are not outward
  interval certificates for the final bound. Locke's separately checked
  elementary constants do not turn an ordinary floating evaluation of
  the Mellin constants into an interval enclosure.
- Saved pilot differences below two covered bounds are consistency
  observations. They cannot establish a full numerical error certificate
  with the preceding errors omitted. A small formula-only resource
  bound does not establish computational feasibility or stable phase
  evaluation on a large lattice.
- No finite-G normalized difference-quotient bound, interacting bulk
  regional state, physical area operator, higher-G remainder, or
  term-by-term bulk entropy reconstruction follows. The exact tree
  domination does not close those requirements.

Verification was bounded. I performed exact rational arithmetic for
`w5=49/393216` and the `49/48` counterexample, and a handful of
in-memory 70-digit formula checks: the shifted-spatial ratio above,
the real-limit identity, `ceil(12/.03)=400` with actual cutoff 12,
and an additional finite-weight truncation diagnostic. Python ran
with `-B`; no check artifacts were written. No direct F1 integration,
Gamma-moment quadrature, resource-grid scan, or lattice allocation was
performed. The parent subsequently reported 20 direct moment checks,
maximum relative error `2.85e-61`, and all five gates passing; those
are parent-reported results, not independent executions in this review.

Read-snapshot SHA256 receipts, identifying the versions audited:

```text
docs/holographic_mixed_mellin_budget_argument_20261024.md
  ff25db95c97b5dfb1a81ccad0c1c67a083aeb70763aa934935a9edb127ae7ca1
docs/holographic_mellin_inverse_review_20261001.md
  4ff8d94ff00b6d78edb53b7f4553a420ec041f54a6b16ac800b9c2ed342e1656
docs/holographic_mixed_interacting_contour_review_20261024.md
  69cf4b72c0f1316af76d875a89b53abc427bf147f67c68ecb72f84b82771ee3b
docs/holographic_mixed_domain_budget_review_20261024.md
  fbc30f10019a8a4be15b87455fd1076a4d8ca4501fbbc918bf8c20fd3391253d
scripts/holographic_mixed_mellin_budget.py
  67ec5859856a5e96136bcf001e1e41e567d1445bad991a6a035a727447e133af
```

Only `docs/holographic_mixed_mellin_budget_review_20261024.md` was written.
