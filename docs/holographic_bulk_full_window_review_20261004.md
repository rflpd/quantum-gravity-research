# Initial Normal York Block: Conformal Boundary Challenge

Bounded independent analytic review, 2026-10-04. Only this document was
created. No parent scripts, frozen calculations, or literature search
were run. This is internal AI review, not external peer review.

## Decision

The finite-cutoff conformal-face identity below includes the vector
resolvent and fixes its sign. In the complete causal York tensor the
massless scalar cancels algebraically. Consequently a bound on the
Einstein-scalar face alone is neither necessary nor sufficient for the
initial normal block: the remaining kernels are the full rough-vector
inverse, scalar mass squared 3, and scalar mass squared 4.

The bounded extension below closes the vector normalization and
distribution gate for the normalizable Poincare causal inverse. The
Proca Gram matrix is diagonal only after the radial distributions are
handled correctly; its mixed term cancels exactly. Completeness and
threshold estimates then imply a vanishing vector face of order
epsilon^3. Combined with the scalar and differentiated source estimates,
this establishes the local initial normal block for this cutoff/domain.
It does not identify the published physical graviton kernel, a complete
contour identity, or a prepared-leg pairing. No no-go is proved.

The source-window derivation and differentiated source estimates supplied
by the parent are inputs to this challenge. The completed source derivation
was read and its explicit integral bounds used in the extension; its
numerical tests were not rerun. In particular, identifying the combined source with
J=Theta(T) tau_A in the finite interior does not automatically identify
its boundary extension with that of the published graviton kernel.

## Domain and Primary Sources

Use unit AdS3, Ric=-2g, G_mu^s=(-Box+mu)^(-1)_s, C_mu=G_mu^ret-G_mu^adv,
with a common normalizable reflecting prescription. Let V_C denote the
causal difference of the full covector inverse (-Box+2)^(-1), not its
transverse restriction Q_C. Lowercase mu in G_mu is mass squared.

The archived [D'Hoker text](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt),
equations (5.1)-(5.7), fixes fastest Euclidean falloff and distinguishes
the vector inverse in the York decomposition from the photon inverse.
Those equations do not supply the Lorentzian distributional estimate
required here. Equations (5.8)-(5.13) also retain a separate trace sector.

The archived [selected-diagram paper](../data/derived/holographic-model-audit-v1/2512.11754v2.txt),
equations (4.28)-(4.29), specifies a causal graviton commutator in TT gauge.
Its equation (4.36) has an insertion-dependent upper limit. Neither that
notation nor the Euclidean fastest-falloff condition proves equality to
the boundary extension of the York construction below.

This review uses the [next-batch plan](holographic_bulk_full_window_next_20261004.md),
[prior review](holographic_bulk_causal_projector_review_20261004.md), and
[prior results](holographic_bulk_causal_projector_results_20261004.md).
The source support is recorded in the
[unprojected review](holographic_bulk_unprojected_cut_review_20261004.md).

## Algebra Before Taking a Boundary Limit

For compactly supported tracefree J define v_b=div(J)_b and sigma=div(v).
Write D_ab= nabla_a nabla_b and S_ab=D_ab-g_ab Box/3. The common-domain
York formulas give

```text
P_C J = 2 nabla_(a (Q_C v)_b) - S_ab (C_0-C_3)sigma/2,
Q_C v = V_C v + grad(C_0-C_4)sigma/4.
```

Since Box C_mu=mu C_mu, subtraction gives the exact simpler formula

```text
(P_C J)_ab = 2 nabla_(a W_b)
            + (D_ab-g_ab) Phi_3/2 - D_ab Phi_4/2,       (1)
W=V_C v,                    Phi_mu=C_mu sigma.
```

The Hessians of C_0 cancel before any boundary estimate. This uses causal
differences, for which the inverse delta terms cancel, and a common
operator domain. It must first be applied to finite cutoffs, not assumed
for an unspecified extension of a boundary-driven source. Applying E to
(1) would remove W, but the requested initial normal projection does not.

## Exact Finite-Cutoff Face and Its Signs

Work in Poincare coordinates g=z^-2(-dt^2+dx^2+dz^2), eta=diag(-1,1).
Use a compact spacetime domain D_epsilon with z>=epsilon. Its other faces
are retained unless outside source support. Set J_epsilon=1_D tau, with
tau=alpha H[q_A] smooth, conserved, and tracefree in the finite interior.
Sharp faces mean limits of smooth cutoffs, with their intersections kept.

For any face, using the directed Lorentzian Stokes measure dSigma_a,

```text
W_b|face = - integral_face dSigma_a tau^a_c V_b{}^c(X,Y),
Phi_mu|face = + integral_face dSigma_a tau^ab partial_b C_mu(X,Y).  (2)
```

Derivation: div(1_D tau) paired against a covector test is minus the
outward flux, while a second divergence paired against a scalar test
introduces another minus sign. Conservation removes the interior
divergence. These signs do not depend on a guessed physical vertex sign.
Timelike-normal faces require the directed measure, not an unsigned
outward-normal prescription.

Let V_bc have BOTH kernel indices lowered, with c the Y covector index.
At z=epsilon, dSigma_z=-epsilon^-3 dt dx. Raising Y indices with
g^{ab}=epsilon^2 eta^{ab} gives

```text
W_b^B = +epsilon integral dt dx
          [tau_zz V_bz + tau_zmu eta^{mu nu} V_bnu],

Phi_m^B = -epsilon integral dt dx
          [tau_zz partial_z C_m + tau_zmu partial^mu C_m],

B_ab^epsilon = 2 nabla_(a W_b)^B
               + H_ab Phi_3^B/2 - D_ab Phi_4^B/2.         (3)
```

Here m labels mass squared, and Greek tensor indices are boundary t,x
indices. All kernels in (3) are causal differences. For X earlier than
this face, each causal kernel is minus its advanced kernel. The extra
advanced orientation of a proposed metric is a separate overall sign.

Conservation gives partial^mu tau_muz=tau_zz/z-partial_z tau_zz. When
tangential edges vanish, (3) independently implies

```text
I_m(epsilon)=integral dt dx tau_zz C_m,
Phi_m^B=(1-epsilon partial_epsilon) I_m.                    (4)
```

Equation (4) agrees with the sign of the parent's scalar face identity.
It does not replace the vector line in (3).

The full initial normal answer at an interior point is the known lower
contact, plus n^a B_ab^epsilon and every other face contribution. The
lower contact is (-tau_nn,-tau_ni) for P_C, not for its negative advanced
orientation. This decomposition imposes no off-slice source equality.

## Source Estimates and Compact Versus Sourced Domains

Write q_A=A/z+z B+O(z^3 log z), with B=Box_boundary A/4. Direct differentiation
with the AdS Christoffel symbols gives

```text
H_zz = O(z log z),
H_zmu = 2 partial_mu B + O(z^2 log z),
H_munu = (partial_mu partial_nu A-2 eta_munu B)/z + O(z log z). (5)
```

For using (5) against singular kernels, these must be estimates in every
finite boundary test seminorm needed below, including the corresponding
radial remainder derivatives. The expansion written only pointwise does
not imply that stronger assertion.

The parent supplied the stable representation q_A=-pi z^3 F_uu, u=z^2,
with F=(1/2) integral db j(t+sqrt((x-b)^2+u),b)/sqrt((x-b)^2+u), and
H_zz=-pi z Box_boundary^2 F/4. Moving boundary derivatives to the smooth
compact j is a concrete route to the requisite O(z log(1/z)) seminorm
bounds. I did not run or independently verify that source representation.

For a compact TT source with no window derivatives, v=sigma=0 and P_C J=0.
For the sourced history, v contains the initial step and the radial face
of J_epsilon. Dropping the latter because the interior tau is TT would be
incorrect. Equations (2)-(3) specify precisely the cutoff extension being
tested. Even a proved zero radial-face limit for this extension would not
prove that a different operator prescription adds no boundary functional.

The parent derived support t>=0 => x-t>=.4, x+t<=3.6, z<=1.3 and
T<=atanh(13/17), using the compact advanced boundary probe. Subject to that
derivation, artificial outer spatial and upper time faces can lie strictly
outside support and vanish exactly; an arbitrary finite box cannot be
treated that way. A compact observation set on the initial slice lies a
positive causal travel time from z=epsilon for sufficiently small epsilon.
Thus the radial face's sharp lower step can be replaced by a smooth step
inside a spacelike collar where the causal kernels vanish. This removes
that corner from the boundary test estimates on such observation sets.
It is not uniform as the observation approaches the conformal boundary
or a horizon. No global initial-slice norm or prepared-leg pairing follows.

## Distribution Estimates That Would Close the Normal Block

Fix a compact interior observation set K containing a collar of the
initial slice. Boundary tests have a fixed compact support L after the
causal collar and support reductions just described. For some finite M,
the sufficient vector estimates are

```text
|<partial_X^r V_bmu(X;epsilon,.), f>| <= C_K,L epsilon^2 ||f||_C^M,
|<partial_X^r V_bz (X;epsilon,.), f>| <= C_K,L epsilon^sqrt(5) ||f||_C^M,
                                                       |r|<=1. (6)
```

Covariant X derivatives are equivalent on K. The bounds concern lower Y
indices. They are distributional in boundary t,x; they explicitly permit
null-front delta functions and their derivatives. They must hold uniformly
as epsilon goes to zero, with M independent of epsilon.

Corresponding sufficient scalar estimates, for m=3,4 and |r|<=2, are

```text
<partial_X^r C_m, f> = O(epsilon^Delta_m)||f||_C^M,
<partial_X^r partial_epsilon C_m, f>
                     = O(epsilon^(Delta_m-1))||f||_C^M,
Delta_m=1+sqrt(1+m).                                      (7)
```

For the normalizable Poincare scalar causal kernel these bounds have a
direct spectral derivation, rather than pointwise power counting:

```text
C_m(X,Y) = z_X z_Y integral dk/(2pi) exp(ik(x_X-x_Y))
           * integral_0^infinity d lambda lambda
             J_nu(lambda z_X) J_nu(lambda z_Y)
             sin(omega(t_X-t_Y))/omega,
nu=sqrt(1+m),  omega=sqrt(k^2+lambda^2).                    (8)
```

Radial completeness gives partial_tX C|equal time=z_X delta(z_X-z_Y)
delta(x_X-x_Y), confirming the positive Cauchy sign. Pairing with a smooth
compact boundary test makes its Fourier transform rapidly decreasing at
(+/-omega,k). The bounds |J_nu(r)|<=const r^nu and
|J_nu'(r)|<=const r^(nu-1), valid here for nu=2,sqrt(5), then give (7).
Any of the finitely many observation derivatives costs only extra
polynomial Fourier weights. The lambda,k threshold is integrable for
these positive nu. This argument includes the full scalar kernel, not
only its first timelike branch; a first-branch cosine formula alone is
insufficient for noninteger nu=sqrt(5). Its use assumes the common causal
domain restricts to this normalizable Poincare kernel on the region in
question, not an additional horizon or image prescription.

Combining (3), (5), (6), and (7) would imply

```text
W^B and nabla_X W^B = O(epsilon^3)
                       + O(epsilon^(2+sqrt(5)) |log epsilon|),
Phi_3^B through two X derivatives = O(epsilon^4 |log epsilon|),
Phi_4^B through two X derivatives
                     = O(epsilon^(2+sqrt(5)) |log epsilon|).
```

In particular n^a B_ab^epsilon -> 0 uniformly on K. At this stage of the
derivation this is conditional: (6), and the stated differentiated source
bounds, are required. The bounded extension below supplies (6) for the
stated Poincare domain and uses the parent's completed source bounds.
It is stronger than merely controlling the Einstein-scalar residual and
does not require calculating a massless scalar face after cancellation (1).

### Explicit Mass-4 Front and Reflected Tail Check

The parent's proposed explicit alternative to (8) is also valid on the
specified first direct/reflected Poincare continuation. Fix the earlier-X
orientation. For nu=sqrt(5), the scalar profile is

```text
k_nu(Z)=-cos(nu acos Z)/(2pi sqrt(1-Z^2)),       -1<Z<1,
k_nu(-cosh s)=sin(pi nu) exp(-nu s)/(2pi sinh s), s>0,
k_nu(Z)=0,                                      Z>1.       (8a)
```

The signs follow by continuing exp(-nu d)/(4pi sinh d) through d=+/-i theta
and then d=s+/-i pi, keeping the ordering which gives the negative cosine
on the first branch. The reflected tail is indispensable for noninteger
nu; the compact cosine profile alone gives the wrong moments.

For n=0,1,2, put a_n=int_0^pi cos(theta)^n cos(nu theta) dtheta and
b_n=(-1)^n int_0^infinity cosh(s)^n exp(-nu s) ds. Direct elementary
integration gives, for nu>2,

```text
b_0=1/nu,
b_1=-nu/(nu^2-1),
b_2=(nu^2-2)/(nu(nu^2-4)),
a_n=sin(pi nu) b_n,
integral_R Z^n k_nu(Z) dZ=(-a_n+sin(pi nu)b_n)/(2pi)=0.     (8b)
```

All three cancellations were checked by a standalone symbolic finite-sum
calculation, not by quadrature. The tail is O(|Z|^(-nu-1)). For a smooth
compact test phi(D), subtract its degree-two Taylor polynomial at zero
inside ell int k_nu(Z) phi(ell Z) dZ, using (8b). On |Z|<=1/ell the
remainder is bounded by const ell^3 |Z|^3 ||phi||_C^3; its tail integral
grows only as ell^(-(3-nu)). On |Z|>1/ell, the subtracted polynomial and
bounded test give the same final bound. Thus

```text
|<k_nu(D/ell),phi(D)>| <= const ell^(nu+1) ||phi||_C^3.     (8c)
```

Support-dependent lower seminorms are included in the C^3 norm. Radial
scaling derivatives obey the same rate: integration by parts gives
<ell partial_ell k_nu(D/ell),phi>=<k_nu(D/ell),(1+D partial_D)phi>.
Repeated scaling or D derivatives merely require additional finite test
seminorms. This avoids a pointwise derivative at the singular fronts.

Here ell=2z_X epsilon and D=z_X^2+epsilon^2+(x-x_X)^2-(t-t_X)^2.
Near D=0 the t-to-D Jacobian stays nonzero on the compact interior initial
observation sets considered above. Away from that front the tail can be
bounded directly. The epsilon dependence of D contributes ordinary D
derivatives with bounded coefficients. With the differentiated source
estimates, this proves the scalar mass-4 rate in (7) and the conditional
O(epsilon^(2+sqrt(5)) |log epsilon|) face rate, independently of a numeric
first-branch approximation. It does not bound the vector bitensor.

The parent subsequently reported a failed finite-face spatial-refinement
gate in its new source-window batch (about 9.79%, with source refinement
about 0.52%). That report and its scripts were not independently audited
here. No finite-face numerical value from that batch is used as qualified
evidence in this review, and extra scalar quadrature is not needed for the
vector gate below.

## Initial Vector Calculation and Original Gap

For exp(-i omega t+i k x) b_a(z), let lambda^2=omega^2-k^2. Direct evaluation
of L_v=-Box+2 on a covector gives

```text
(L_v b)_t=-z^2 b_t''-z b_t'+(4-lambda^2 z^2)b_t-2i omega z b_z,
(L_v b)_x=-z^2 b_x''-z b_x'+(4-lambda^2 z^2)b_x+2i k z b_z,
(L_v b)_z=-z^2 b_z''-z b_z'+(5-lambda^2 z^2)b_z
                                          -2i z(omega b_t+k b_x). (9)
```

The indicial roots are +/-2 tangentially and +/-sqrt(5) radially. More
explicitly, the following three regular families solve all components of
(9), with components ordered (t,x,z):

```text
f(z)=J_2(lambda z),              h(z)=z J_sqrt(5)(lambda z),
b^(1)=(k f/lambda, -omega f/lambda, 0),
b^(2)=(z omega f'/lambda, -z k f'/lambda, -i z lambda f),
b^(L)=(-i omega h, i k h, h').                             (10)
```

The first two are transverse. The third is a gradient, consistent with
L_v grad=grad(-Box+4). At fixed nonzero lambda,k, their boundary orders
are (z^2,z^2,0), (z^2,z^2,z^3), and (z^(1+sqrt(5)),z^(1+sqrt(5)),z^sqrt(5)).
This derives, rather than assumes, the exponents proposed in (6).

Two standalone read-only SymPy calculations evaluated the full Christoffel
covector Laplacian and then substituted these families using their Bessel
equations. All nine mode residuals were exactly zero. These were not parent
scripts and do not test completeness, normalization, or a distributional
boundary limit. No files besides this review were generated intentionally.

At the initial closeout the missing gate was specific: construct or bound the canonically
normalized causal spectral sum of (10), with its common reflecting domain,
to prove (6). A valid proof must control the spectral weight and polarization
matrix at lambda=0 and at large omega,k, uniformly after the radial factors
are extracted, and include one X derivative. Verifying each fixed mode's
falloff is not such a proof. In particular the explicit 1/lambda factors
in (10) cannot simply be ignored when inferring a kernel bound; a basis
normalization and threshold cancellation must be checked. Nor should the
full rough-vector inverse be replaced by just its transverse modes.

An equivalent, weaker sufficient gate is to prove directly that both
integrals in the vector line of (3), after one X derivative and contraction
with the actual source, go to zero. There is no requirement to establish
an unrestricted kernel theorem if that fixed-source bound is available.
Either route must retain the null-front distributions and the cutoff
limit; a few separated-point kernel evaluations cannot replace it.

## Bounded Extension: Vector Normalization and Completeness

This section answers the parent's subsequent request to settle the
normalization analytically, without additional grids. All integrations
by parts below are first on smooth radial spectral wavepackets supported
away from lambda=0 and infinity. Their radial endpoint terms vanish;
the generalized-mode formulas are then distributional consequences.
Boundary x plane waves contribute 2pi delta(k-k'), suppressed below.

### Proca Reduction and Signs

Use the codifferential delta=-div. On one-forms in this background,
delta d+d delta=-Box-2. Hence the rough-vector operator is
L_v=delta d+d delta+4. The Proca operator is M=delta d+4. For inverse
operators on the common causal domain, not merely homogeneous modes,

```text
M_s^(-1) = V_s + d G_4^s delta/4,
V_C = M_C^(-1) - d C_4 delta/4.                          (11)
```

Indeed M V=1-d delta V, delta V=G_4 delta, and M d=4d. Multiplication
of the right side by M therefore gives the identity with the same causal
support. After integration by parts against a compact covector source,
the LOWER-index longitudinal kernel in (11) is
-partial_X,b partial_Y,c C_4/4: the sign is negative. A retarded Proca
inverse can have constrained local terms; their retarded-minus-advanced
difference is homogeneous and transverse. They must not be added again
to its causal spectral sum.

The rough-vector conserved product is

```text
(A,B)_v = i integral_Sigma n_a
     [A_b^* nabla^a B^b - (nabla^a A_b)^* B^b] dSigma.     (12)
```

For transverse fields it equals the Proca product with nabla^a B^b
replaced by F_B^{ab}; their difference is the divergence of an
antisymmetric tensor and has zero surface integral on these wavepackets.
The transverse Proca equation is nabla_a F^{ab}=4 B^b.

For two scalar mass-4 solutions phi,psi, the same current identity gives

```text
(d phi,d psi)_v = -4 (phi,psi)_scalar,
(B_transverse,d phi)_v=0.                                (13)
```

For the first identity, both gradient field strengths vanish and
div(d phi)=4phi. For the second, integrate the Proca current term
-F_B^{ab*} partial_b phi on the Cauchy slice, and use
nabla_b F_B^{ab*}=-4B^{a*}. Its bulk term cancels the div(d phi) term
relating the rough and Proca currents. Only the vanished surface current
remains. Thus the negative longitudinal sign is a symplectic consequence,
not a choice of a positive-definite auxiliary vector norm.

### Transverse Gram Matrix Without a Premature Diagonal Limit

Let f_lambda=J_2(lambda z), omega_lambda=sqrt(k^2+lambda^2), and define

```text
N(lambda,lambda')=integral_0^infinity z f_lambda f_lambda' dz
                 =delta(lambda-lambda')/lambda,
I(lambda,lambda')=integral_0^infinity z^2 f_lambda partial_z f_lambda' dz,
A_2=-partial_z^2-z^-1 partial_z+4/z^2,
[A_2,z partial_z]=2 A_2.
```

Self-adjoint radial integration by parts, BEFORE setting lambda=lambda',
therefore gives

```text
(lambda^2-lambda'^2) I = 2 lambda'^2 N.                    (14)
```

This is the distributional derivative contribution that would be lost
by prematurely dropping the factor lambda^2-lambda'^2.

Direct evaluation of the Proca product of the two modes (10) gives

```text
(u_1,u_1') = (omega lambda'/lambda+omega' lambda/lambda') N,
(u_2,u_2') = 4(omega lambda'/lambda+omega' lambda/lambda') N,
(u_1,u_2') = k/(lambda lambda')
              [(lambda^2-lambda'^2)I-2 lambda'^2 N] = 0.   (15)
```

Here u_i=e^(-i omega t+i k x)b^(i). One direct way to check (15) is to
use F_tx^(1)=i lambda f, F_tz^(1)=-k f'/lambda,
F_tx^(2)=0, and F_tz^(2)=-4 omega f/(lambda z) in the slice product
i integral z [A_i^* F_B,ti-F_A,ti^* B_i] dz, i=x,z.
The three integrands and the commutator in (14) were independently
checked with standalone symbolic calculations; they are exact identities,
not evaluations of oscillatory delta-normalized integrals.

Combining (13)-(15) with scalar Bessel orthogonality gives

```text
(u_i,u_j')_v = (2 omega/lambda) delta(lambda-lambda')
                  diag(1,4,-4)_ij,       i,j=1,2,L.       (16)
```

Positive- and negative-frequency generalized modes are orthogonal under
this conserved product: their products have time factor
exp(i(omega+omega')t) with omega,omega'>0, so conservation precludes a
nonzero cross term. The zero-frequency threshold is treated by the
continuous spectral extension below, not by adding a separate mode.

### Completeness in the Declared Domain

Any homogeneous rough-vector solution splits uniquely as

```text
phi=div B/4,       (-Box+4)phi=0,
B=B_T+d phi,       div B_T=0.                              (17)
```

Thus the longitudinal sector is exactly the normalizable scalar mass-4
sector, not a missing fourth polarization. For a transverse Fourier
mode, conservation and the z equation in (9) imply

```text
-z^2 b_z''+z b_z'+(3-lambda^2 z^2)b_z=0.
```

Consequently b_z=z J_2(lambda z) times a coefficient. Subtracting the
second mode of (10) removes it. The remaining transverse solution has
b_z=0, omega b_t+k b_x=0, and the regular J_2 radial equation, hence is
the first mode. The longitudinal radial equation is h=z J_sqrt(5).
This proves the two transverse and one longitudinal branches exhaust
the regular modes for lambda>0.

For both Bessel orders, the radial operator in L^2(z dz) is the positive
Friedrichs operator A_nu=-partial_z^2-z^-1 partial_z+nu^2/z^2.
The regular solution at zero is J_nu; infinity is limit point. At
lambda^2<0 the regular I_nu branch grows at infinity, whereas the decaying
K_nu branch is nonnormalizable at zero. At lambda=0, z^nu and z^-nu each
fail at one endpoint. Thus there is no bound state or finite-norm zero
mode to add. Bessel-transform completeness supplies the continuous
lambda>=0 spectrum. The weighted sector decomposition (17), rather
than positivity of the indefinite product (12), is what is used here.

This is a completeness argument for the Poincare normalizable causal
domain with no extra horizon data. It does not prove that a differently
continued graviton commutator, or an operator with extra boundary
functionals, uses that same domain.

### Causal Sum and Uniform Distribution Bound

Equations (16)-(17) fix the causal lower-index kernel as

```text
V_bc(X,Y) = i integral dk/(2pi) integral_0^infinity d lambda
             lambda/(2 omega) sum_i c_i
              [u_i,b(X) u_i,c(Y)^* - u_i,b(X)^* u_i,c(Y)],
(c_1,c_2,c_L)=(1,1/4,-1/4).                               (18)
```

This is the full antisymmetrized mode expression. In particular b^(2)
and b^(L) have complex components, so replacing each term indiscriminately
by a real polarization product times sin(omega(t_X-t_Y)) would be wrong.
The scalar convention i[u(X)u(Y)^*-conjugate] has positive initial normal
derivative; (12), (16), and completeness give that same inverse Cauchy
normalization in (18). Equation (11) independently checks its longitudinal
sign and factor. It is not a positive physical-graviton mode sum.

There is an additional contact safeguard. With BOTH indices lowered,
the full rough-vector kernel has Cauchy data

```text
V_ab|t_X=t_Y=0,
partial_tX V_ab|t_X=t_Y
  = eta_ab/z_X delta(z_X-z_Y) delta(x_X-x_Y).              (18a)
```

These follow from the inverse identity (11), not from separated radial
falloffs: L_v has principal time coefficient z_X^2, and its lower-index
delta source is g_ab delta_g=eta_ab z_X delta(t_X-t_Y)
delta(z_X-z_Y)delta(x_X-x_Y). A retarded kernel with no delta-prime source
therefore has zero initial value and the derivative in (18a). Subtracting
the advanced inverse gives the same normalized Cauchy data. They differ
from the scalar derivative z_X delta(z_X-z_Y)delta(x_X-x_Y).

The t-z entry can also be checked explicitly in (18). At equal times the
Proca mode-2 contribution is
-z_X z_Y partial_zX[delta(z_X-z_Y)/z_Y]/4 times delta(x_X-x_Y),
or -z_X partial_zX delta(z_X-z_Y)/4 times that spatial delta. The
longitudinal term -partial_tX partial_zY C_4/4 is its opposite, since
partial_tX C_4|equal time=z_X delta(z_X-z_Y)delta(x_X-x_Y).
They cancel exactly. Dropping the imaginary radial mode component or
retaining only a sine times a real dyad would miss this contact.

The required estimates now follow without an unproved pointwise-to-front
limit. For 0<epsilon<=1, global Bessel bounds give, with p=|omega|+|k|,

```text
|b^(1)_mu(epsilon)|+|b^(2)_mu(epsilon)| <= C p lambda epsilon^2,
|b^(2)_z(epsilon)| <= C lambda^3 epsilon^3,
|b^(L)_mu(epsilon)| <= C p lambda^nu epsilon^(nu+1),
|b^(L)_z(epsilon)| <= C lambda^nu epsilon^nu,  nu=sqrt(5). (19)
```

These use |J_2(r)|<=C r^2, |J_2'(r)|<=C r and the analogous bounds for
J_nu and its derivatives. They hold for all r, not only at fixed lambda.
On an interior compact X set, each mode and one X derivative has at most
polynomial growth in omega,k,lambda. At lambda=0 their bounds contain
nonnegative powers of lambda; the explicit 1/lambda in (10) has canceled.
Also lambda/omega<=1, so the spectral measure introduces no infrared pole.

Smearing the Y boundary coordinates with a test f in C_c^infinity(L)
evaluates its Fourier transform at (+/-omega,+/-k). Repeated integration
by parts bounds this by C_L(1+omega+|k|)^(-M)||f||_C^M. For example M=16
dominates the polynomial bounds from (19), an arbitrary component at X,
one X derivative, and both spectral integrations. The threshold is
integrable by the just noted nonnegative lambda powers. This proves (6)
uniformly on K, including the null-front distributions. No interchange
with a pointwise singular kernel or first-branch-only approximation was
used. Smooth spectral packets extend to this bound by the convergent
smeared integral.

### Consequence for the Actual Source, and Remaining Limits

The completed parent
[source derivation](holographic_bulk_full_window_source_derivation_20261004.md)
was read in this extension. Its exact integral formulas establish
tau_zz and epsilon partial_epsilon tau_zz as O(epsilon(1+|log epsilon|))
and tau_zmu as O(1) in every finite tangential test seminorm. Its causal
support permits the compact boundary tests and vanishing outer faces used
here. These are analytic estimates; no failed finite-face quadrature
value is being promoted to evidence of convergence.

Therefore the vector and scalar bounds following (7) now hold for the
specified source and Poincare causal domain. In particular the conformal
face in (3), including its vector part, vanishes locally uniformly on
compact interior initial collars. With the other faces outside support,

```text
lim_epsilon->0 (P_C J_epsilon)_nn|Sigma_0 = -tau_A,nn,
lim_epsilon->0 (P_C J_epsilon)_ni|Sigma_0 = -tau_A,ni.       (20)
```

The opposite advanced orientation reverses these signs. This closes the
previous vector spectral gate and supplies the local initial normal Ward
block under the declared cutoff/domain. It does not require, and does not
prove, P_C J=+/-tau_A as a full spacetime tensor equation. No uniform
estimate at the boundary or horizon of the observation slice was proved,
so exchanging this limit with the noncompact prepared-leg pairing remains
an additional problem. Matching the action, gauge, physical kernel and
symplectic cut of the selected published diagram is still required.

## Closeout

Established here, including the bounded extension: complete-projector
cancellation of C_0, finite-cutoff flux signs, the mass-4 scalar distribution
estimate, the normalized and complete vector mode construction, its
uniform boundary distribution bound, and the local initial normal block
(20) using the parent's source estimates. Earlier text records why the
fixed-mode exponents alone were insufficient; (11)-(19) close that gap.
No frozen numerical report or test was changed. Full physical-kernel
identification, prepared-leg boundary pairing, entropy reconstruction,
and any new-physics claim remain open.

## Read-Only Provenance

Inspected inputs, SHA-256:

```text
docs/holographic_bulk_full_window_next_20261004.md
c476624dfe0f9e8e6adafaadc76479e3897f7cbe822aa091e23497bafed114e0
docs/holographic_bulk_causal_projector_review_20261004.md
cac79d8abbdce175511091c4f4819a316d3e5219553252d9abfcdaef952afc46
docs/holographic_bulk_causal_projector_results_20261004.md
f5e3a23ba017e2876525f48a116ccdf11e4fb9ea77c343bba918cccbe68d26c9
data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt
4692cfce252e0cfe204851f2d507a6cc38ac22c1280d1fcc3ae43420412d65de
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
docs/holographic_bulk_unprojected_cut_review_20261004.md
cfefeda2739fde5b0df482befadfa96f2c807c3f291155a9974e053294bd5fe0
docs/holographic_bulk_full_window_source_derivation_20261004.md
d8879c3e4ecf3e9ab3af2753748fa4c7067751ff84f1214657c3c4ff81e7dabf
```
