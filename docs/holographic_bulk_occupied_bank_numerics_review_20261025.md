# Independent occupied-bank symbol and numerical review

2026-10-25. Bounded sidecar; this is the only file owned by this review.
No agents, source integrations, numerical campaign, or campaign rerun were
started. The work below consists of analytic derivation, static inspection,
and read-only checks of the parent's saved records and hashes.

**Verdict:** accept the triangle kernels, original-source Fourier products,
normalization, reflection convention, and three boundary coefficients in
the frozen implementation. Accept its completed output as a sampled,
finite-resolution calculation of the occupied Poincare-bank boundary B and
V=J+B at the four declared source/energy cases. The ten passing gates are
not a global error certificate. The full selected modular E/L residual
remains open. Two implementation/provenance limitations are recorded in
section 6; neither changed the analytic coefficient calculation.

A further exact analytic control is derived in section 8: the full-plane
boundary functional vanishes for an unmasked isotropic Gaussian, with the
original radial symbols retained. This is not a statement that each
half-bank vanishes, or permission to remove the original cap.

## 1. Primary local definitions and fixed domain

The primary inputs are the accepted
[occupied-bank reduction](holographic_bulk_occupied_bank_reduction_20261025.md),
[half-cap source argument](holographic_bulk_halfcap_source_argument_20261025.md),
and the preceding
[independent source review](holographic_bulk_halfcap_source_review_20261024.md),
especially its sections 8--10. The prospective computation is specified in
the [occupied-bank protocol](holographic_bulk_occupied_bank_protocol_20261025.md)
and implemented in
[holographic_bulk_occupied_bank.py](../scripts/holographic_bulk_occupied_bank.py).

Keep the actual minimally coupled scalar, m^2=-3/4, kappa>0, and original
normal preparation. N=sqrt(2pi), ell=.16, epsilon=.04, R=.4, and
tau(r)=-w'(r)>=0 on [0,R]. The normalized piecewise collar profile is
defined in [CollarWeight](../scripts/holographic_bulk_collar_smear_transport.py):

```
w(r)= exp(-r/epsilon) c(r)/(epsilon Z_w),
c=1                                      for 0<=r<=R/2,
c=1-10t^3+15t^4-6t^5, t=2r/R-1           for R/2<=r<=R,
c=0                                      for r>=R,
integral w(r)dr=integral r tau(r)dr=1.
```

The scalar source is f_b=chi_- H_ell, with the same fixed smooth cap as
[cap_filter](../scripts/holographic_bulk_heat_preparation.py). Its ket
support lies in y<=-GAP/2, GAP=tanh(.25). Reflection produces the bra.
The two sampled labels 47 and 83 are different original centers; they
are not a ket/bra reflection pair of the same insertion. No center
quadrature weight is included in an individual b,b attachment.

All statements concern fixed positive regulators and fixed E>0. The
campaign sets kappa=1 and E=1,3, eta=+1, q=E; coefficients scale as
sqrt(kappa). No regulator removal, mode integral, or physical modular
contour assignment is established here.

## 2. Triangle derivation and a cancellation-safe expression

At real P>=0, let

```
g_P(r,s)=[exp(-P|r-s|)-exp(-P(r+s))]/(2P),
g_0(r,s)=min(r,s).
```

The diagonal r=s has zero two-dimensional integration measure but is a
derivative seam. Splitting before quadrature avoids fitting a smooth
quadrature rule across |r-s|. On 0<s<r<R write a=r-s, d=2s. Symmetry of
tau(r)tau(s)g gives exactly

```
C(P)   =N^2 integral_triangle tau(r)tau(s) [2g_P(r,s)] drds,
D(P)   =N^2 integral_triangle tau(r)tau(s) [(r^2+s^2)g_P(r,s)] drds,
C_U(P) =N^2 integral_triangle tau(r)tau(s) [2g_P+P partial_P g_P] drds.
                                                               (R1)
```

The D weight is r^2+s^2, not 2r^2. C_U differentiates the Green kernel
at fixed w, not the interpolation table or the collar normalization.
There is no additional diagonal delta from this P derivative.

For a stable evaluation, define

```
e=exp(-Pa), h=-expm1(-Pd), j=h/P for P>0; j=d for P=0.
g=e j/2,
2g+P g'=e [j-a h+d exp(-Pd)]/2
        =(1-Pa)g+s exp[-P(r+s)].                         (R2)
```

This verifies the implementation's `cu` expression (lines 56--70),
including the factor 1/2. At P=0 its value is 2s, equal to 2g_0, and
C_U(0)=C(0). Replacing this `cu` by g+Pg'/2 without restoring its
triangle factor two would halve C_U incorrectly.

For large P a, the C_U triangle integrand can be negative. The exact
integrated symbol is nonnegative, but pointwise clipping the triangle
integrand would change it. The frozen code does not clip.

The outer r rule splits at R/2. For each r, the s rule splits at
min(r,R/2), with upper endpoint r. Thus both the Green seam and the
piecewise collar joins are treated correctly. No rule is applied across
an unsplit |r-s| seam. The product of the two negative `base(...)[1]`
values is the positive tau(r)tau(s); its overall 2pi=N^2 is correct.

## 3. Independent symbol identities and the actual reference route

An independent route uses a one-dimensional boundary problem, rather
than a P derivative or a triangle-weight rearrangement. Define

```
u_P(r)=integral_0^R g_P(r,s) tau(s)ds,
-u_P''+P^2 u_P=tau, u_P(0)=0,
u_P(r)=u_P(R) exp[-P(r-R)] for r>=R,       P>0.
```

Then

```
C=N^2 integral_0^R tau u_P,
D=N^2 integral_0^R r^2 tau u_P,
C'= -2P N^2 integral_0^infinity u_P^2,
C_U=N^2 integral_0^infinity (u_P')^2
   =N^2 [integral_0^R (u_P')^2 + P u_P(R)^2/2].           (R3)
```

The last two identities follow respectively from differentiating the
Dirichlet resolvent and integrating its quadratic form by parts. They
hold for P>0; take their continuous P->0 limit afterward. At P=0,
u_0 becomes constant beyond R and is not in L2 of the half-line, so
one must not substitute P=0 into the resolvent-derivative integral
before taking its limit. The derivative-energy expression remains
finite. This is a positive independent check on C_U and explains why
a signed triangle integrand is permissible.

With F(r)=integral_0^r w(s)ds, the exact endpoint controls are

```
u_0(r)=F(r),
C(0)=C_U(0)=N^2 integral_0^R w(r)^2 dr,
D(0)=N^2 integral_0^R [r^2 w(r)^2+2r w(r)F(r)]dr.          (R4)
```

Small-P controls follow by expanding g_P=min(r,s)-P r s+O(P^2).
Writing mu_j=integral r^j tau(r)dr, with mu_1=1,

```
C'(0+)=-N^2 mu_1^2=-2pi,
C_U'(0+)=-3N^2 mu_1^2/2=-3pi,
D'(0+)=-N^2 mu_3 mu_1,
mu_3=3 integral r^2 w(r)dr.                               (R5)
```

These are right derivatives in P=|p|. The symbols are not analytic
functions of P^2 at the origin. A spline in P, with an explicit P=0
node, does not impose the false zero derivative of an even P extension.

The frozen parent's actual independent check is
[tail_moments](../scripts/holographic_bulk_preparation_tail.py), with
96 outer radial nodes per panel and a `CollarWeight(...,96)` inner rule.
Its [cross_kernel](../scripts/holographic_bulk_regulated_quantum_ward.py)
integrates the full square by successive radial integrals, splitting
the inner s interval at the observation r and at R/2. It supplies both
N u_P and N u_P' from their analytic kernels. In particular

```
U= integral w'(r) [r N u_P'(r)+N u_P(r)/2]dr,
V= integral w'(r) N u_P(r)dr,
W= integral w'(r) r^2 N u_P(r)dr,
(C,D,C_U)=-N (V,W,U).                                    (R6)
```

The code stacks [v,w,u] in precisely that order. The cross-kernel
derivative is (-sign(r-s) exp(-P|r-s|)+exp(-P(r+s)))/2;
its P=0 limit is 1 for s>r and 0 for s<r. Consequently (R6) also
reproduces (R4) without a singular derivative evaluation.

This is a useful structurally different derivative/moment check of
the new triangle code. It shares w, normalization and the mathematical
Dirichlet kernel, so it is not an independent validation of the physical
source prescription. Importing its module does not execute the unrelated
FFT source construction also defined there. Identities (R3)--(R5) are
derived here, not newly numerically evaluated.

The exact additional inequalities are
0<=C_U<=C<=C(0) and 0<=D<=R^2 C. They concern the integrated symbols.
They do not imply that every cubic-spline interval preserves these
inequalities merely because its endpoint nodes do.

## 4. Real-y weighted cap transform and reflection

Define the negative-cap transform on a real frequency line by

```
A(omega,b)=integral_R dy chi_-(y) H_ell(y-b) exp(-i omega y).
```

Let r=+1 denote the ket and r=-1 the reflected bra. Its occupied bank
has beta=-r. The time profile is chi_-(r y)H_ell(r y-by), and its
unweighted transform is A(r omega,by). In the shifted left source,
the reflected negative-cap variable t=r y gives

```
exp(+i omega y-beta E y)=exp(+i r omega t+E t),
exp(E t)H_ell(t-by)
 =exp(E by+E^2 ell^2/2) H_ell(t-by-E ell^2).
```

Thus the exact temporal product is

```
T_r(omega)=A(r omega,by)
          exp(E by+E^2 ell^2/2) A(-r omega,by+E ell^2).    (F1)
```

Both banks use the same decaying negative-cap weight exp(E t). Only
the real frequency arguments reverse on reflection. The shifted mean
is by+E ell^2, not by-E ell^2. No cap mask is shifted, reflected again,
or evaluated at a complex coordinate. The shifted means in all four
declared cases remain below -GAP, within the inherited transform's
explicit domain check. Since the two means differ, (F1) is not an
absolute square even though it can be written using a conjugate of
the shifted-mean transform for real omega.

The inherited
[cap_transform](../scripts/holographic_bulk_continuum_collar.py) computes
an analytic y<=-GAP Gaussian piece plus a real transition integral.
Putting a=(-GAP-b)/ell>=0, its analytic piece is

```
exp(-i omega b-ell^2 omega^2/2)
 - 1/2 exp(-a^2/2+i omega GAP)
       erfcx((a+i ell omega)/sqrt(2)).                     (F2)
```

This subtracts the y>-GAP Gaussian tail from the full transform; the
transition restores its original chi_- weighting on [-GAP,-GAP/2].
The `erfcx` form avoids forming an exponentially growing Gaussian
completion factor times a vanishing complementary error function.
For (F1), exp(E by+E^2 ell^2/2) is also benign for these fixed cases.

There can still be relative cancellation at high |omega|: the analytic
half-line endpoint tail cancels the transition endpoint tail in the
transform of the complete smooth cap. Consequently (F2) is not a
relative-error certificate for arbitrarily tiny A. The protocol varies
transition order and omega cutoff together; it does not isolate these
two errors. No new cap-transform integration was run in this review.

For real cap profiles, A(-omega,b)=conj A(omega,b), so
T_r(-omega)=conj T_r(omega) and T_-r(omega)=conj T_r(omega).
These identities are appropriate exact controls before Fourier summation.

## 5. Fourier pairing, coefficients and retrieval of J

The original full-plane expression is a bilinear f,f contraction:

```
B=sqrt(2) A_E integral dk domega/(2pi)^2
 fhat(-k-q,-omega-i beta E) fhat(k,omega) H,
A_E=sqrt(kappa)/(E sqrt(2E)),
H=-E C_U(P) +(E/2)(-q k-i beta E omega)D(P)
                  +(-eta k+i beta omega)C(P),
P=hypot(k,omega).                                        (F3)
```

It uses the real unshifted P in every radial symbol. Substituting
k=l-E/2 for eta=+1 gives the exact spatial product

```
exp(i E bx) exp[-ell^2(l^2+E^2/4)].                        (F4)
```

No extra source normalization, factor 2, conjugation, or radial
momentum measure is introduced. There are two Fourier factors 1/(2pi),
one each in `measure_l` and `measure_w`. The prefactor
sqrt(2)/(E sqrt(2E)) is sqrt(2)A_E at kappa=1.

The three implementation terms (lines 137--139) agree individually:

```
rho C_U:                 -E C_U,
-grad(rho).grad(D)/2:     (E/2)(-E k-i beta E omega)D,
epsilon.grad(C):          (-k+i beta omega)C.
```

In particular their imaginary beta signs are opposite in the D and
C terms. No additional beta belongs in the spatial epsilon factor.
All three contributions and their complex sum are saved separately.

For these real profiles, H(-omega)=conj H(omega), making the omega
integral real after removal of exp(i E bx). Reflection changes beta
and conjugates T simultaneously, leaving that real coefficient
unchanged for the *same original center*. Opposite eta yields the
complex conjugate full coefficient by spatial reflection about bx.
Labels 47 and 83 have no equality constraint with one another.
The phase-reality gate is necessary but not a sign proof: several
incorrect coefficient signs would preserve the same symmetry.

The code correctly reads the saved initial-face result without
re-evaluation. Its old beta order is [+1,-1]. For the occupied ket
beta=-1 it selects index 1; for reflected bra beta=+1 it selects index
0. The source index, energy and rule uniquely identify the old rows
in this batch. It forms V=J+B, not J-B, and retains the center measure
as metadata. This is the oriented half-space Ward identity already
accepted for Kfull=-Tbb; no additional half vertex is required.

## 6. Frozen implementation challenge and limited defects

The reviewed code and protocol hashes are recorded in section 9.
No scientific sign or normalization defect was found in this version.

The symbol table uses expm1(linspace(0,log(601),n)), with n=257/513,
and a cubic spline in P with extrapolation disabled. For the maximal
E=3, |l|<=48 and |omega|<=512 give
P<=sqrt(49.5^2+512^2)<515<600. Thus all actual interpolation requests
are inside the tabulated interval. Nonfinite interpolation propagates
to a failed task rather than being silently replaced. C_U is tabulated
directly from (R2), not obtained by differentiating a spline.

The 13 frozen reference momenta, direct fine triangle comparison,
node inequalities and separate C(0) check implement the advertised
sampled symbol tests. Their thresholds were not relaxed. A failed
symbol precheck raises before source workers are created. However,
these samples do not supply an all-P interpolation error bound or a
certified enclosure of the 96/96 reference itself. Positivity between
table nodes is not explicitly tested.

Two limitations were notified before this report was finalized:

1. `prepare_symbols()` is synchronous and has no interruptible deadline
   guard. The final 600-second gate detects an overrun but cannot stop
   that stage at the deadline. Worker `job.get()` calls use the elapsed
   time including symbol work and can terminate the worker pool; this
   does not bound a stalled symbol stage. The completed batch's reported
   2.955 seconds is within budget, so the defect did not invalidate its
   reported time gate. It remains a limitation of prospective enforcement.
2. The frozen input list omits
   [holographic_bulk_radial_source_contraction.py](../scripts/holographic_bulk_radial_source_contraction.py),
   whose `grid` function is actually called by `cap_transform` for the
   transition quadrature. The listed hashes and saved snapshots all
   match, but that manifest is not a complete dependency freeze.
   Its current inspected hash is recorded below; a post-run hash cannot
   retroactively prove the helper's bytes were unchanged during execution.

No frozen script or protocol was modified by this sidecar. No retry,
extra case, or follow-on campaign was launched.

## 7. Saved results and numerical eligibility

Read-only inspection of the
[terminal report](../data/derived/holographic-bulk-occupied-bank-v1/report.json)
confirms eight tasks, ten passing gates, no errors, 2.9552635630825534
reported seconds, and 1,169,518 artifact bytes before the report.
All listed input hashes and artifact hashes were independently checked
against the present files and agree. The script and protocol snapshots
match. These are provenance checks, not numerical re-execution.

The maximal interpolation/reference allowance ratios are .286036 for
the coarse table and .0168833 for the fine table. The direct fine
triangle/reference ratio is 7.06833e-6. The two relative C(0) differences
are 1.23235e-14 and 1.76526e-14. A ratio here is error divided by the
declared allowance 1e-10+1e-6|reference|; it is not the raw relative error.

Across the four cases, maximal reported coarse/fine differences are
2.17380e-9 for B and 2.35351e-9 for V. The worst B refinement allowance
ratio is .107734; the worst V ratio is .0242500. The largest individual
component difference is 4.44970e-8. Totals can agree more closely than
their constituent terms through cancellation.

The following are selected saved fine-rule values at kappa=1. Re/Im
refer to the full coefficient including exp(i E bx); these displayed
digits identify the records and are not certified accuracy claims.

| Source / E | Re B | Im B | Re V | Im V |
| --- | ---: | ---: | ---: | ---: |
| ket47 / 1 | .01016881272 | .000134721474 | .01459975491 | .000193424794 |
| ket47 / 3 | .02708969021 | .001077197176 | .04715667417 | .001875142752 |
| reflected bra83 / 1 | .000008770011 | -.000001342605 | .003808229045 | -.000583003688 |
| reflected bra83 / 3 | .000016232488 | -.000007956285 | .003907652000 | -.001915319069 |

The saved B equals the sum of its three saved components, and V equals
the saved J plus B, in the read-back arithmetic. The cancellation
ratios sum_j |B_j|/|B| are approximately 1.70e4, 1.46e3, 1.41e7 and
7.84e5 in the table order. For bra83/E1, the leading real components
are about -61.8185673 and +61.8185749. The small B is a cancellation
residual, not an individually small stress/preparation term.

Consequently ordinary double-precision storage and coarse/fine agreement
do not warrant assigning the residual all the digits printed by JSON.
The sampled values resolve B relative to the protocol's fixed allowances;
they do not bound all correlated errors in those large components. The
smallest omitted-B control ratio is 8.92525, above its frozen threshold
1, but this is a deterministic resolution control, not statistical
evidence for a physical anomaly. A failure of such a control would not
by itself refute the analytic Ward identity.

The exact scope of the numerical result is therefore four occupied-bank
coefficients at fixed regulators, with saved original J reused. The
report correctly leaves `global_numerical_error_certified`,
`selected_modular_residual_computed`,
`physical_interacting_inverse_identified`, and `full_entropy_computed`
false. The earlier exact z-tail bound applies to J alone; it is not a
bound on the new B momentum tail, interpolation, or quadrature.

### Analytic route to omitted-domain bounds, not evaluated here

The accepted absolute-convergence argument can be made quantitative
without assuming the original cap is absent. Put
h(y)=chi_-(y)H_ell(y-by), h_E(y)=exp(Ey)h(y). Let

```
T_j(W)=integral_|omega|>W |omega|^j |hat h(omega) hat h_E(omega)| domega.
```

Reflection does not change these absolute products. For nonnegative
integers m,n with m+n>=j and W>0, Plancherel and Cauchy--Schwarz give

```
T_j(W)<=2pi W^(j-m-n) ||h^(m)||_2 ||h_E^(n)||_2.           (Q1)
```

For the full line, T_0(0)<=2pi||h||_2||h_E||_2 and
T_1(0)<=2pi min(||h'||_2||h_E||_2,||h||_2||h_E'||_2).
All these norms are finite for the actual fixed smooth cap. Quantifying
them would be additional error work; no numerical norms are claimed here.

Write C0=C(0), gamma=1+E^2 R^2/2, and
K=sqrt(2) A_E exp(-ell^2 E^2/4) C0/(2pi)^2. The accepted multiplier
bound |H|<=C0[E+gamma(|k|+|omega|)] and |k|<=|l|+E/2 give

```
I0(L)=sqrt(pi)/ell erfc(ell L),
I1(L)=exp(-ell^2 L^2)/ell^2,
|B_(|l|>L)| <=K {[(E+gamma E/2)T0(0)+gamma T1(0)]I0(L)
                                               +gamma T0(0) I1(L)}.
                                                               (Q2)
```

Replacing T_j(0) by T_j(W), I0(L) by sqrt(pi)/ell, and I1(L) by
1/ell^2 bounds the full-l contribution from |omega|>W. Adding the two
bounds conservatively covers the omitted rectangle, with harmless
double counting of the corner. This displays the missing quantitative
data; saying only that the transforms are Schwartz does not supply them.

Similarly, if all-P absolute interpolation enclosures eps_C, eps_D,
eps_U were available on the integration domain, their induced multiplier
error would obey

```
|delta H|<=E eps_U+(|k|+|omega|)(eps_C+E^2 eps_D/2).        (Q3)
```

The same integrable source envelopes could then propagate it. Thirteen
sampled comparisons do not provide these enclosures. Neither (Q1)--(Q3)
nor the report supplies quadrature or roundoff certification. This
section derives qualification formulas only; it requests no new campaign.

## 8. Exact unmasked isotropic-Gaussian cancellation

This answers the parent's additional analytic question without
substituting a different source in the reported calculation. Define
the *full-plane* quadratic boundary functional by (F3), now using only
as a mathematical control

```
g_b(X)=(2pi ell^2)^-1 exp[-|X-b|^2/(2ell^2)],
hat g_b(p)=exp(-i p.b) exp(-ell^2 p^2/2).
```

Keep the original finite-collar C,D,C_U, with C_U=C+P C'/2. Allow
either beta and eta, put t=ell^2, and define two complex vectors with
the bilinear Euclidean dot product, without conjugation:

```
a=(eta E,i beta E), d=(-eta,i beta),
a.a=0, a.d=-2E,
H=-E C_U -(E/2)(a.p)D +(d.p)C.
```

The entire Gaussian transform is legitimately evaluated at its complex
argument. Its source product is exactly

```
hat g_b(-p-a) hat g_b(p)
 =exp(i a.b) exp[-t P^2-t a.p].                           (G1)
```

No complex momentum-contour deformation is used. The integral remains
on real p. The radial Gaussian controls its absolute integrability,
including the factor exp(-t a.p), at fixed E. With
p=P(cos(theta),sin(theta)), the null vector a makes a.p a single
angular harmonic. Expanding its exponential gives

```
integral_0^2pi exp(-t a.p)dtheta=2pi,
integral_0^2pi (a.p)exp(-t a.p)dtheta=0,
integral_0^2pi (d.p)exp(-t a.p)dtheta=2pi t E P^2.          (G2)
```

For example, a.p=eta E P exp(i beta eta theta) and
d.p=-eta P exp(-i beta eta theta). Only the constant term contributes
to the first integral, no term contributes to the second, and only
the first-order exponential term contributes to the third. This fixes
the sign of the last expression independently of the code.

The D contribution therefore vanishes by angular integration, while
the other two give

```
B_plane[g_b]=sqrt(2) A_E E exp(i a.b)/(2pi)
 integral_0^infinity P dP exp(-tP^2) [-C_U(P)+tP^2 C(P)]

 =-sqrt(2) A_E E exp(i a.b)/(4pi)
                    [P^2 exp(-tP^2) C(P)]_0^infinity
 =0.                                                     (G3)
```

The endpoint term vanishes because C(0) is finite and C(P)<=C(0).
Thus this is exact for the full original collar symbols, not an uncut
radial approximation or a fitted Gaussian cancellation. The C_U
scaling identity is essential: angular projection alone does not
cancel the two surviving pieces.

**Limits of this statement:** an unmasked Gaussian has support in both
Poincare banks. Its full-plane B cannot be assigned to either half-bank
by the support argument used for the actual gapped source. Equation
(G3) says nothing about separate half-bank values or about the volume
vertex with a mode extended into its exponentially growing bank.
Nor does it classify these exponential PBH modes as global SL(2)
generators or prove a pure-gauge physical excitation. It is a null-vector
angular identity for this full-plane boundary functional. It depends
on the isotropic Gaussian and does not hold by this proof for an
arbitrary anisotropic or capped source.

There is nevertheless a precise connection to the observed smallness.
Let delta_b=(chi_--1)g_b, so the actual ket f_b=g_b+delta_b. If
Q(f,h) denotes the bilinear full-plane functional whose diagonal is
B_plane[f], then the exact identity (G3) implies

```
B_plane[f_b]=Q(delta_b,g_b)+Q(g_b,delta_b)+Q(delta_b,delta_b). (G4)
```

It is not legitimate to replace the two mixed terms by twice either
one without first proving the required symmetry. For the actual
single-bank f_b, B_plane[f_b] is its occupied-bank B by source support.
Thus its boundary contribution is exactly a cap-deformation remainder
relative to this analytic Gaussian control. The cap deformation is
supported at y>-GAP, in the Gaussian tail for a sufficiently negative
center. Bra83's underlying center is farther from that transition
than ket47's. This is consistent with, and structurally explains a
mechanism for, its smaller B; (G4) by itself gives no numerical bound
on the ratio or the residual digits. The original cap, its weights,
and the actual-source calculation remain unchanged.

## 9. Provenance and exact remaining limits

Reviewed current SHA256 values:

```
a98c57b9afda5a80d07cf1a69722ce91cfe2b09294d8b206302e17baf70f978f
docs/holographic_bulk_occupied_bank_reduction_20261025.md

6adcbef5d1773e1efe555306847d3e83e7328689e61786d1e4b06a13eb2f35fa
docs/holographic_bulk_occupied_bank_protocol_20261025.md

67ef6f855e6503aca40d480e358b61793a17eac508401d4fec96947ae5ec3d02
scripts/holographic_bulk_occupied_bank.py

242a1b4eef68fc46251ab66220b7446e83788066225b2e132f8b9bfb65abf136
data/derived/holographic-bulk-occupied-bank-v1/report.json

8f3223c2c5351c676a5206dd070b552ce8e22bf769a356ad3396c65f7743bc15
scripts/holographic_bulk_radial_source_contraction.py
```

The last hash is a review-time observation of the omitted transitive
helper, not a campaign-time freeze. The other implementation/reference
inputs inspected are linked above, and their recorded campaign hashes
were checked against the current bytes. All reported artifacts matched
their recorded hashes. No numerical field, symbol, or source integration
was executed by this reviewer; the read-back arithmetic only checked
saved component sums, phases, cancellation ratios and provenance.

The outstanding limits are:

1. The finite-resolution B and V values have no global error certificate,
   uniform interpolation enclosure, separate omega-tail/transition
   estimate, or roundoff bound for their cancellation residuals.
2. The exact Gaussian zero is a full-plane analytic control. It neither
   removes the original cap nor makes a statement about separately
   restricted half-banks, arbitrary source shapes, or physical gauge
   equivalence. The relation (G4) is exact; numerical smallness beyond
   the saved resolution remains unbounded here.
3. All coefficients retain finite source regulators and fixed E>0.
   No uniform E limit, regulator removal, or modular-generator domain
   follows from these four source/energy cases.
4. Poincare banks remain distinct from the selected original modular
   regular/excess regions. Transport of the finite source, physical
   constrained inverse and continuation, gauge/window and ordering
   contacts, RT charge, and sourced stress-volume current must still
   enter the selected mean mixed E/L construction. Neither the successful
   bank diagnostic nor (G3) completes that residual or the entropy.

This completes the assigned analytic, static-code and saved-report
challenge. Only this new review file was written.
