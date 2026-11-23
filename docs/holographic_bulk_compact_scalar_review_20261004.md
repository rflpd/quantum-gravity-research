# Compact Scalar Endpoint: Independent Review

October 4, 2026. **Finalized after parent audit.** Bounded independent
audit of the [scalar proposal](holographic_bulk_compact_scalar_next_20261004.md),
under the finalized
[compact-pair review](holographic_bulk_compact_pair_review_20261004.md).
Only this new document is written. No frozen argument, parent numerical
module, report, or test is changed or executed. This is a local analytic
derivation, not an external expert review or a novelty claim.

The parent read the complete review, including the cancellation section,
and found the Cauchy error and jet bounds, five-derivative source control,
compactified cap estimates, derivative neighborhood, Wick flux and
cancellation consistent under the stated inputs. This records the
project audit. Finalization preserves the conditional bulk-only inverse
scheme: D_0^LF=0 is not a conclusion about the full physical diagram.

## Result and Boundary of the Result

The proposed scalar uniform-jet lemma holds for BOTH banks, including
the regulator-dependent amplitude and mixed derivatives in z^2, e and
x. The proof below gives a quantitative bound in finitely many source
seminorms, by an explicit Cauchy subtraction and integration by parts.
For the second jets needed by H, five source derivatives suffice.

In the ORIGINAL Rindler cap this closes the cap-bilinear endpoint gap
left in the finalized compact-pair review. In particular its ordered
Lorentz-first compact functional has the eta-removed limit (24) below.
The further cap Ward calculation (25)-(32) shows that this ordered
limit is identically ZERO: its cap bilinear cancels its initial-slice
term. This is a consequence for the specified compact test functional,
not a vanishing theorem for the full physical diagram.
The conclusion uses the actual smooth continuum preparation and its
strict gap from the preparation cut, and a fixed compact smooth external
source with a strictly positive time gap. The exact advanced scalar and
the full Wightman TT kernel are unchanged.

**Not proved:** equality with an arbitrary common-cutoff limit of the
original six-dimensional mixed-signature volume. That still needs a
uniform integrated Lorentzian outer-face remainder, or a physical
prescription demonstrably selecting the proved order. Infinite modular
weighting, physical adaptation, omitted vertices and the full original
fold remain outside this result. No radial numerical trend is used as
an analytic premise or certified here.

## Fixed Source and Bounded Charts

Use the plane normalization of the proposal, with no additional scalar
prefactor. Write q=z^2, and let j=j_P be smooth with zero extension in
C_c^infinity(R^2), supported in

```text
s_0<=s<=S, |b|<=B,  s_0>0,  B>0.
0<=q<=Q, |x|<=X,  0<=epsilon<=epsilon_0<=s_0/4.
R=sqrt(q+(x-b)^2),  R_max=sqrt(Q+(X+B)^2),
sigma=+1 or -1,
p_sigma(q,epsilon,x)=P_sigma/z^3
 = integral ds db j(s,b)/[q+(x-b)^2-(s+i sigma epsilon)^2]^3.
                                                               (1)
```

Here sigma=+1 means the lower bank of the scalar DENOMINATOR: its
imaginary part is negative at positive s. The external source in the
application is also compact inside the right boundary wedge b>s>0.
The local lemma itself needs only the positive s gap, not b>s.

For an integer m>=0, define

```text
J_N=max_(0<=k<=N) sup_(s,b) |partial_s^k j(s,b)|,
N=m+3.                                                       (2)
```

The lemma proves uniform bounds for all partial_q^a partial_epsilon^c
partial_x^d with a+c+d<=m in terms of J_(m+3). The full C^(m+3) norm is
also sufficient, and is convenient after changing boundary charts.
All constants depend on the declared compact chart and support bounds.
They are not uniform as s_0->0, supports expand, or sources approach
delta functions. Complex sources are allowed; conjugation statements
below require real sources.

## Uniform Cauchy Estimate

Let f_epsilon be C_c^1 in s, supported in [s_0,S], and let R range over
a bounded interval of nonnegative values. Choose once and for all
A>S+R_max+1. Define

```text
C_sigma,epsilon[f](R)
 = integral_(-infinity)^infinity ds f(s)/(s-R+i sigma epsilon).
                                                               (3)
```

After u=s-R, its exact expression is

```text
integral_(-A)^A [f(R+u)-f(R)]/(u+i sigma epsilon) du
       -2i sigma arctan(A/epsilon) f(R).
                                                               (4)
```

Zero extension makes this identity valid even when R is outside the
source support. Since |f(R+u)-f(R)|<=|u| ||f'||_infinity, (4) gives

```text
|C_sigma,epsilon[f](R)|
 <= 2A ||f'||_infinity + pi ||f||_infinity.                    (5)
```

No absolute bound on the un-subtracted Cauchy kernel is being asserted.
In particular no log(1/epsilon) is lost in (5). Both banks obey the same
estimate. The limiting functional is

```text
C_sigma,0[f](R)=PV integral f(s)/(s-R) ds-i sigma pi f(R).
                                                               (6)
```

Subtracting (6) from (4) supplies the uniform quantitative error

```text
|C_sigma,epsilon[f]-C_sigma,0[f]|
 <= 2 epsilon asinh(A/epsilon) ||f'||_infinity
       +(2 epsilon/A)||f||_infinity.                          (7)
```

For an epsilon-dependent amplitude, apply (7) to f_0 and (5) to
f_epsilon-f_0. If its C^1 difference is at most L epsilon, the added
error is at most (2A+pi)L epsilon. This explicitly treats the moving
amplitude, uniformly in any other parameters for which these norms are
uniform. Merely knowing a fixed-amplitude distributional limit would
not have supplied this assertion.

For every n>=1, ordinary integration by parts at epsilon>0 gives

```text
integral f(s)/(s-R+i sigma epsilon)^n ds
 = 1/(n-1)! C_sigma,epsilon[partial_s^(n-1) f](R).             (8)
```

All endpoint terms vanish because f has a smooth compact zero extension.
The two factors (-1)^(n-1), from differentiating the simple pole and
from integration by parts, cancel. Equations (5)-(8), not absolute
integration of a higher pole, are the required uniform estimate.

## Derivatives and Quantitative Source Norm

Choose a smooth partition chi(R^2), equal to one for R<=s_0/3 and zero
for R>=s_0/2. Put chi_far=1-chi. On the near piece,

```text
|R^2-(s+i sigma epsilon)^2|>=s_0^2/2.                        (9)
```

Indeed its real part is at most s_0^2/4-s_0^2+epsilon_0^2.
Direct differentiation in q,epsilon,x is uniformly bounded there;
no derivative of sqrt(R^2) at zero is taken.

On the far piece R>=s_0/3. The exact factorization is

```text
[R^2-(s+i sigma epsilon)^2]^-3
 = -(R+s+i sigma epsilon)^-3 (s-R+i sigma epsilon)^-3.
                                                               (10)
```

The first factor and every finite derivative are uniformly bounded on
the source interval. R and its q,x derivatives are smooth here. To make
the constant in the jet estimate explicit, put h=s-R+i sigma epsilon
and define coefficients for a chosen sequence of parameter derivatives:

```text
a_0,3=-chi_far/(R+s+i sigma epsilon)^3,
a_0,n=0 for n!=3,
a_(beta+theta),n=partial_theta a_beta,n
                   -(n-1)(partial_theta h) a_beta,n-1,
theta in {q,epsilon,x}.                                     (11)
```

Then the beta derivative of the far integrand is exactly
j sum_(n=3)^(3+|beta|) a_beta,n h^-n. Coefficients with zero support in
R<s_0/3 are defined as zero there, so their apparent square-root
singularity is absent. Different derivative orders yield the same full
integrand; choose one order for each beta to define the finite constants.

Let M_beta,n be the supremum of |partial_s^k a_beta,n| for 0<=k<=n,
over the declared q,x,b,epsilon ranges and s in [s_0,S], and both signs.
Let N_beta be the corresponding supremum of

```text
|partial^beta [chi/(R^2-(s+i sigma epsilon)^2)^3]|.
```

These are finite, explicitly specified norms of elementary coefficient
functions, independent of j. Applying (8), Leibniz's rule and (5) gives
the quantitative bound

```text
sup |partial^beta p_sigma|
 <= 2B [(S-s_0)N_beta
       +(pi+2A) sum_(n=3)^(3+|beta|) 2^n M_beta,n/(n-1)!]
       J_(m+3),  |beta|<=m.                                 (12)
```

This is a finite computable chart constant, not an unspecified
distributional boundedness assumption. The n source derivatives in the
Cauchy C^1 norm account for the m+3 in (2). Derivatives of chi and the
smooth nonresonant factor are all included in (11)-(12).

The same coefficient functions have bounded epsilon derivatives. For
each differentiated amplitude partial_s^(n-1)(j a_beta,n), its C^1
difference from epsilon=0 is O(epsilon J_(m+3)). Equations (7)-(8)
therefore prove uniform convergence of every jet in (12), with error

```text
O_chart,m(epsilon [1+log(1+A/epsilon)] J_(m+3)).               (13)
```

The near piece has the stronger O(epsilon) error by (9). The uniform
limits of the derivatives are the one-sided derivatives of the limiting
functions, by the fundamental theorem of calculus in the parameter
variables. At q=0, derivatives are understood one-sided. Thus each bank
has a C^m extension jointly in q,epsilon,x to its closed bounded chart.
For physical signed e, use e=sigma epsilon; the appropriate derivative
factors sigma^c do not affect the bounds. The two extensions need not
agree with each other. This completes the candidate lemma, including
the e-dependent amplitude, rather than just its fixed-z specialization.

## Bank Sign and the Exact Advanced Scalar

For real j, p_- is the complex conjugate of p_+. The imaginary part of
(10) at epsilon=0 follows from (6) and (8):

```text
Im P_lower(z,0,x)
 = (pi z^3/2) integral db [partial_s^2 (j(s,b)/(R+s)^3)]_(s=R)
 = (pi z^3/16) integral db
       [j_ss(R,b)/R^3-3j_s(R,b)/R^4+3j(R,b)/R^5].            (14)
```

The integrand is zero near R=0 because the source is supported at
s>=s_0; (14) is defined by that smooth zero extension there. Hence

```text
q_A(0,z,x)=-2 Im P_lower
 = -(pi z^3/8) integral db
       [j_ss(R,b)/R^3-3j_s(R,b)/R^4+3j(R,b)/R^5].            (15)
```

For complex j the linear form is q_A=i(P_lower-P_upper), not an
antilinear imaginary-part operation. These are initial-time identities
in the declared normalization, consistent with the exact future-root
advanced scalar. Real-time derivatives still require the Wick factors;
an e derivative is not itself a Lorentzian time derivative. No Wightman
factor in the cap integral is replaced by q_A using (15).

## Exact Original-Rindler Map

The plane coordinates on the Euclidean cap of the original wedge are

```text
rho=1/r,  z=exp(Y)rho,
e=exp(Y)sqrt(1-rho^2) sin tau,
x=exp(Y)sqrt(1-rho^2) cos tau.                               (16)
```

Thus tau near zero has e>0, the lower bank in (14); tau near 2pi has
e<0, the upper bank. The plane conformal-boundary coordinates are
(e_b,x_b)=exp(Y)(sin tau,cos tau), and on bounded Y

```text
(e,x)-(e_b,x_b)
 = -rho^2 exp(Y)(sin tau,cos tau)/2 + O(rho^4).               (17)
```

This displacement is retained, not discarded before differentiating.
The variables (q,e,x) in (16) are smooth in rho^2,tau,Y for rho near
zero, with bounded derivatives on bounded Y intervals. Equation (12)
with m=2 controls their complete chain rule. Since P=z^3 p, the scalar,
its covariant first derivative and its covariant Hessian in Euclidean
orthonormal frames are O(rho^3). The subtraction -g_E P in H[P] has
the same size. This is a pulled-back bound, not an identification of a
fixed-z partial derivative with a cap tangential derivative.

More explicitly, in the plane orthonormal frame the derivatives are
generated by z partial_z, z partial_e, z partial_x and bounded connection
coefficients. The relation partial_z p=2z partial_q p and its derivative
show directly that all terms through second order are O(z^3). Euclidean
orthonormal frame changes preserve this tensor norm. On bounded Y,
z and rho are comparable, proving the asserted cap-frame bound.

The application retains the exact source weight as well. For the
external boundary map s=exp(Y_b)sinh T_b, b=exp(Y_b)cosh T_b,

```text
ds db=exp(2Y_b) dT_b dY_b,
K_P(x;s,b)=exp(-3Y_b) K_R(x;T_b,Y_b),
j_R(T_b,Y_b)=exp(-Y_b)j_P(s,b),
K_R=1/(8 L^3),
L=r cosh(Y-Y_b)-sqrt(r^2-1) cosh(T_b+i tau).                 (18)
```

These equalities follow by substituting (16) into the denominator in
(1): it becomes 2 exp(Y+Y_b)L/r. No numerical coefficient is fitted.
The actual preparation uses its separate ball-chart weight
J_R=(Omega_cyl/Omega_R)J_cyl from the frozen cap review; it is not
replaced by the external test source or by a plane preparation.

## Entire Cap and Spatial Tails

Fix a large bounded Y interval first. In small angular collars of
tau=0,2pi, (16) lies in bounded plane charts with |e|<=epsilon_0, so
(12) and the pullback give |H_E[P_j]|<=C_j r^-3, uniformly down to the
banks. For finite r this argument also gives bounded interior jets.
Near the polar axis r=1 use regular variables
sqrt(r^2-1)(cos tau,sin tau),Y: the map (16) is smooth in those variables.
There is no tensor singularity from polar coordinate components.

Outside those collars the boundary denominator L/r is uniformly
nonzero on the compactified bounded-Y domain. For 0<tau<2pi other than
pi its imaginary part has a fixed nonzero sign when r>1 and T_b>0;
at tau=pi its real terms have the same sign. At r=1 the first term is
strictly positive. Compactness, the positive external time gap and
direct differentiation then give the same normalizable bound there.

Transverse infinity requires a separate estimate: bounded plane charts
are not asserted to cover it uniformly. Write |Y_b|<=M and 0<T_b<=S_R
on the compact external support. For sufficiently large |Y|,

```text
|L|>=r[cosh(Y-Y_b)-cosh S_R]>=c r cosh Y,
|H_E[P_j]|<=C_j (r cosh Y)^-3,                              (19)
```

uniformly in ALL tau, including both banks. Finite orthonormal
derivatives of L are O(r cosh Y): L is a linear embedding coordinate
with bounded external coefficients, and its Euclidean Hessian is
L g_E. This controls differentiated kernels too, including r near 1.
The source integral in (19) is over a fixed compact set. Combining the
three regions proves (19) globally after enlarging C_j; one may bound
C_j by a chart-dependent multiple of the external C^5 norm.

The actual continuum preparation, not a fixed-node approximation, has
the independently established estimates

```text
|H_E[F]|<=C_F r^-1                       on bounded Y,
|H_E[F]|<=C_F r^-3                       in a source-free cut collar,
|H_E[F]|<=C_F (r cosh Y)^-3              at transverse infinity.
                                                               (20)
```

Its bra/ket support has a strictly positive angular gap eta_* from
tau=0 modulo 2pi; choose the collars strictly inside that gap. The
smooth flat continuum profile exp(-s-1/s-1/(2-s)), 0<s<2, and the exact
preparation conformal weight are essential inputs from the
[cap-exhaustion review](holographic_bulk_cap_exhaustion_review_20261004.md).
In particular (20) is not a bound uniform in source quadrature order.

Multiplying (19)-(20) by dV_E=r dr dY d tau gives absolute majorants:

```text
C_F C_j r^-3 dr dY d tau          on bounded Y in the whole cap,
C_F C_j r^-5 dr dY d tau          on bounded Y in the cut collars,
C_F C_j r^-5 cosh(Y)^-6 dr dY d tau   at transverse infinity.
                                                               (21)
```

These include the simultaneous radial/transverse/endpoint corners.
Regular polar frames give bounded density as r decreases to 1. Thus
the cap bilinear is absolutely integrable uniformly as eta decreases
to zero. Its omitted radial tail is O(R^-2), improved to O(R^-4) in
the collars; its transverse tail is O(exp(-6L_Y)); its polar strip
1<r<1+delta contributes O(delta).

Let E_0 denote the full Euclidean cap cut at the initial slice, with
the two bank limits fixed as above, and set

```text
I_0=integral_E0 H_E[F]:H_E[P_j] dV_E,
I_eta=integral_Eeta H_E[F]:H_E[P_j] dV_E.
|I_eta-I_0|<=C_F,j eta.                                     (22)
```

The last inequality is the integral of (21) over the two missing
angular strips of total width 2eta. For this already reduced bilinear,
spatial exhaustion and eta removal commute by absolute domination.
No cap time face has been set to zero or replaced by a radial face.

## Ordered Functional Now Identified

Retain the assumptions, Wick conventions and inverse/contact scheme
of the finalized compact-pair review. It proved at fixed eta

```text
D_eta^LF=-I_eta
 -integral_Sigma0 r dr dY (H_L[F]+J_eta)^{tb} partial_b q_A,
lim_(eta->0) integral_Sigma0 r dr dY J_eta^{tb} partial_b q_A=0.
                                                               (23)
```

The second statement uses the complete TT kernel's O(1/d) coincidence
bound and the joint two-depth estimate in that review. It is not
replaced here by a scalar or pointwise fixed-observation assertion.
Together (22)-(23) identify exactly

```text
D_0^LF := lim_(eta down to 0) D_eta^LF
 = -integral_E0 H_E[F]:H_E[P_j] dV_E
   -integral_Sigma0 r dr dY H_L[F]^{tb} partial_b q_A(0,r,Y).
                                                               (24)
```

Both terms are finite under the stated assumptions. The admissible
original order defining the left side is:

1. Construct the exact advanced q_A for the fixed compact external j.
2. Fix eta>0 and finite cap spatial cutoffs. Exhaust the Lorentzian
   vertex region with all its directed faces; take its outer radial
   limit using the locally uniform fixed-cap asymptotic.
3. Exhaust cap and initial-slice spatial cutoffs in the reduced expression.
4. Remove eta. Steps 3 and 4 may now be interchanged for the reduced
   cap bilinear and initial pairing, by their respective joint majorants.

The radial minus sign in (23)-(24) comes from the advanced boundary
normalization on the upper radial face; the initial minus sign is the
lower time-face orientation. Formula (14) checks the compatible bank
normalization but alone does not establish a cancellation of the two
terms in (24). The additional calculation below retains the cap's
time faces and its full Lorentzian derivative jump.

## Further Consequence: Exact Ordered Cancellation

This section independently audits the parent's proposed consequence;
it is not inferred from a numerical cancellation. In the open Euclidean
bulk the actual preparation solves (Box_E-3)F=0. With Ric_E=-2g_E,

```text
T_ab:=H_E[F]_ab,
T^a_a=(Box_E-3)F=0,
nabla_a T^ab=nabla^b(Box_E F-3F)=0,
T:H_E[P_j]=nabla_a(T^ab partial_b P_j).                      (25)
```

Only F's trace and divergence equations are needed for this integration
by parts; P_j need only have the established bulk smoothness. The
preparation has no interior scalar source. Its nonnormalizable boundary
data do not themselves add a bulk delta term to (25).

At a finite cut cap, use the directed coordinate faces of the earlier
review, with V^a=T^ab partial_b P_j. Stokes is an ordinary smooth
identity. The spatial fluxes vanish uniformly as eta decreases to zero:

* At r=R the induced measure is R sqrt(R^2-1) d tau dY. On bounded
  Y, |T|=O(R^-1) and |nabla P_j|=O(R^-3), so the absolute integrated
  flux is O(R^-2). At large |Y| both norms improve to
  O((R cosh Y)^-3), giving the integrable bound
  O(R^-4 cosh(Y)^-6). Thus no observation or source corner is omitted.
* At r=1+delta the induced measure is O(sqrt(delta)) d tau dY.
  Both tensors are bounded in regular polar frames, with integrable
  transverse tails, so this flux is O(sqrt(delta)).
* On Y=+/-L_Y the induced measure is d tau dr. The product norm is
  O(r^-6 cosh(L_Y)^-6), integrable in r>=1. Both fluxes vanish.

These norm bounds suffice. The sharper radial claim in the question
also follows from the smooth-source expansion on bounded Y charts:

```text
F=A/rho+B rho+rho^3(C log rho+D)+higher terms,
T_rho rho=rho[-2B+8C log rho+6C+8D]+higher terms,
T_rho i=O(1),
P_j=O(rho^3),  partial_rho P_j=O(rho^2),
partial_i P_j=O(rho^3),  i=tau,Y.                           (26)
```

The differentiated remainders come from the smooth continuum source
expansion in the cap review and the uniform scalar jets above. The
outward lower-rho flux density is exactly

```text
-rho [(1-rho^2)^2 T_rho rho partial_rho P_j
      +T_rho tau partial_tau P_j
      +(1-rho^2)T_rho Y partial_Y P_j]
 = O(rho^4(1+|log rho|)).                                   (27)
```

In particular there is no finite radial source pairing concealed by
F's leading A/rho: its apparently dangerous normal Hessian terms
cancel in H[F]. P_j is normalizable on the ENTIRE Euclidean cap, even
where F has its boundary source. Its Lorentzian external source is not
additional nonnormalizable data on that Euclidean boundary. The uniform
jet proof, not a fixed-depth limit, is what licenses that distinction
at the endpoint/radial corner.

It remains to establish the full derivative jump. Introduce a real
plane observation time t_p in |t_p|<s_0/2 and replace s in the
denominator of (1) by s-t_p. Changing variables v=s-t_p gives the same
Cauchy problem with amplitude j(v+t_p,b), uniformly supported at
v>=s_0/2. Its time derivatives are controlled by the same finite source
jets at the orders used here. The past root never meets the source;
the future-root discontinuity is the exact advanced response. Thus
the identities hold on this real-time neighborhood, not just at one
time value:

```text
P_upper(t_p)-P_lower(t_p)=i q_A(t_p),
partial_a P_upper-partial_a P_lower=i partial_a q_A,
a=t_p,z,x.                                                 (28)
```

The first-jet statement can equivalently be checked by differentiating
the future-root expression (15), with j(R,b) replaced by j(t_p+R,b).
It follows for complex sources by linearity, not conjugation. The exact
Lorentzian coordinate change carries (28) to derivatives with respect
to t,r,Y on the initial Rindler slice. Its time component is essential:
the identity of values at t=0 alone would not determine this component.
Only pointwise real-time neighborhoods are needed after the coordinate
change; domination of the slice integration is supplied separately below.

The actual F is smooth across the preparation cut, with the same
Lorentzian tensor T_L=H_L[F] on both banks. For t=-i tau the flux
conversion is

```text
T_E^{tau tau}=-T_L^{tt},  T_E^{tau i}=i T_L^{ti},
partial_tau P_E=-i partial_t P_L,
V_E^tau=i T_L^{tb} partial_b P_L.                           (29)
```

There is no extra raising-time minus sign to insert after this formula.
The upper cap face tau=2pi-eta approaches t=+i0 (upper bank); the lower
face tau=eta approaches t=-i0 (lower bank). Accordingly their directed
difference, after spatial exhaustion, tends to

```text
i integral_Sigma0 r dr dY T_L^{tb}
       (partial_b P_upper-partial_b P_lower)
 = -integral_Sigma0 r dr dY H_L[F]^{tb} partial_b q_A
 =: -B_HF.                                                 (30)
```

Passing the limit under these flux integrals is justified, including
the polar/radial/transverse corners. The time-face induced measure is
r/sqrt(r^2-1) dr dY. In the preparation's source-free collar both
|T| and |nabla P_j| are bounded by C(r cosh Y)^-3. The absolute flux
therefore has the eta-independent integrable majorant

```text
C [r/sqrt(r^2-1)] r^-6 cosh(Y)^-6 dr dY.                    (31)
```

Its apparent polar factor is integrable, and the frame norms stay
bounded by regularity. Hence there is no contribution at the intersection
of the two time faces with the shrinking polar face. The exact advanced
initial data additionally vanish near that horizon by causal support.

Equations (25)-(31) prove the proposed cancellation, with the stated
bulk-only scheme and the same physical banks:

```text
I_0=-B_HF,
D_0^LF=-I_0-B_HF=0.                                        (32)
```

No term in this argument was inferred by deleting a join or replacing
a Wightman field by an advanced field in the cap interior. The advanced
field enters only as the justified boundary jump in (28). On the open
cut cap both fields in (25) are smooth; there is no unresolved local
coincidence distribution in this scalar Ward step. If one instead
glues the two banks of P_j into a discontinuous scalar, its derivatives
acquire slit-supported distributions. Those are the boundary-jump
bookkeeping in (30), not permission to omit it or to count it twice.
An added finite boundary/contact vertex would define a different
functional and is not ruled out by this calculation.

The zero in (32) is therefore a decisive consequence for THIS ordered,
compact, bulk-only test, under the frozen inverse inputs. It is not a
conclusion that the complete physical two-vertex diagram, an original
six-dimensional common limit, or the modular/entropy observable vanishes.

## Remaining Obstructions and Checks

The new scalar estimate closes precisely the cap-bilinear uniform-jet
gap recorded in the frozen pair review. It does not bound the error of
the Lorentzian outer-radial asymptotic after an already exhausted cap
contraction, uniformly as eta->0. That integrated remainder is still
the missing estimate for an original six-dimensional COMMON-limit
claim. An ordered identity is not evidence for an undeclared exchange
of those operations.

The finite-width one-sided replacement for q_A still has the diagonal
eta=kappa z coefficient error
rho(kappa)=1-3 beta/2+beta^3/2, beta=kappa/sqrt(1+kappa^2), as recorded
in the frozen [challenge](holographic_bulk_boundary_challenge_20261004.md).
Our lemma concerns the separately smeared Wightman banks and does not
remove that counterexample or permit the replacement. Exact q_A was
constructed before the cutoff operations in (24).

Expanding/infinite external support, loss of its positive time gap,
loss of the actual preparation gap, nonsmooth or point sources,
additional contact/source vertices, modular endpoint terms and physical
state adaptation require separate arguments. No complete entropy or
full modular reconstruction claim is made.

Standalone exact symbolic checks, without parent imports, verified
the factorization (10), the derivative residue and normalization in
(14)-(15), and the exact coordinate denominator in (18). The subsequent
cancellation audit also checked the normal Hessian expansion (26) and
the complete raised-index Wick flux (29). The Cauchy
estimate and its regulator error are proved directly in (4)-(7), not
inferred from numerical bank samples. Local document links and code
fences passed their checks. The compact-pair, cap-exhaustion,
Rindler-boundary and boundary-challenge reviews, the scalar proposal and
the read-only inverse coefficient source retain their pre-audit hashes.

At finalization the parent reports scalar numerical v1 retained as FAIL
at the off-center point x=1.2 because of external-grid aliasing; a tiny
Klein-Gordon residual did not certify that quadrature. Event-aligned
b-panel v2 is in progress. The parent also added independent symbolic
normal-Hessian and nonzero actual-HF/full-bank-gradient-jump tests, with
the test run ongoing. None of these pending or failed numerical checks
is a premise of this proof, and no completed numerical validation is
inferred. This bounded analytic task ends here, without extending to
the original model map.
