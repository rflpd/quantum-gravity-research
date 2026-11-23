# Original mean cap/fold: explicit current and joint assignment

2026-10-25, interval6. Parent integration of the completed harmonic
resolvent and action/join reviews with the original two-angle source.
This is an exact assignment of newly explicit terms, not a computed
value of the full selected residual or an assumption that it vanishes.
All formulas first use common smooth regulated legs and finite outer
faces. The original source, fixed reference and action stay fixed.

## 1. Keep the whole-slice identification defect visible

Write D_W for the proposed continued full harmonic kernel and C_H for
its causal difference. Keep the original definitions, endpoint labels
and integration measures of the
[modular source construction](holographic_bulk_modular_source_kernel_20261025.md):

```text
M0_ab(sigma)=+(1/2) integral_E dX K_E,b^mn(X) D_W,mn,ab(X,sigma),
R0_cd(sigma;s)=-(1/2) integral_0^s dY C_H,cd,pq(sigma,Y) K_C,12^pq(Y;s),
D0=-(1/4) integral_E dX integral_0^s dY
                       K_E,b^mn(X) D_W,mn,pq(X,Y) K_C,12^pq(Y;s).
```

The time integral includes the right-wedge spatial volume. The
original same-c endpoint measures, same-b center weights and the
actual midpoint modular weight are applied outside these expressions.
No angular point source, independent bilocal state or new source pair
is substituted. K_E,b is the complete prepared cap tensor: its
geodesic-preparation P contribution is already included once.

The [join review](holographic_bulk_harmonic_join_review_20261025.md),
J6--J12, distinguishes three potentials. Use their minimal wave
current to define an honest whole-slice defect,

```text
Xi_Sigma := D0-Omega_min,Sigma(M0,R0),
U_r(M,R) := integral_boundary_r Upsilon(M,R),
Omega_H,cov,r=Omega_min,r+U_r,
Omega_EH,cov,r=Omega_min,r+U_r-Omega_gf,r.                 (C1)
```

Then simple subtraction gives, WITHOUT a whole-slice sewing assumption,

```text
Delta_bare,cov := D0-Omega_EH,cov,r(M0,R0)
 =Xi_Sigma+Omega_min,complement(M0,R0)
           +Omega_gf,r(M0,R0)-U_r(M0,R0).                (C2)
```

Equivalently, since the artificial interface cancels between the two
regions with matched traces,

```text
Delta_bare,cov
 =Xi_Sigma-U_Sigma+Omega_H,cov,complement+Omega_gf,r,
U_Sigma=integral_boundary_Sigma Upsilon.                 (C3)
```

The interval5 conditional formula is recovered only when its WHOLE
covariant cut is justified, namely Xi_Sigma-U_Sigma=0. A local six-
component jump normalizes the minimal current. It neither proves
that global equality nor sets its RT improvement to zero. At a finite
spectral cutoff retain any Ward and sewing defects of that cutoff.

## 2. The RT term is an actual bilinear in the original legs

Use the original geodesic a=tan(pi/8), future normal n and outward
disk normal m of J1. Its outward-Stokes tangent e is the NEGATIVE
of the project's separately positive X orientation. On this curve,

```text
Upsilon(e;M,R)=(1/(2kappa)) {
 M_nm(R_nn+R_mm)-R_nm(M_nn+M_mm)
 +M_ne R_me-R_ne M_me }.                                (C4)
```

Thus the artificial-boundary contribution in (C2) is minus the
integral of (C4) in the e orientation, plus the separately retained
outer-face term. This fixes its coefficient and its component slots;
it is not an unspecified edge constant. In particular temporal and
mixed normal components cannot be discarded by replacing a leg with
its TT part.

For an explicit source contraction, at each sigma on RT define

```text
A_ab(X,sigma):=D_W,mn,ab(X,sigma),
B_cd(sigma,Y):=C_H,cd,pq(sigma,Y),
u(A,B):=A_nm(B_nn+B_mm)-B_nm(A_nn+A_mm)
                         +A_ne B_me-B_ne A_me.
```

The free indices mn,pq contract with the cap and two-angle tensors.
The RT component of U_r is exactly

```text
U_RT(M0,R0)
 =-(1/(8kappa)) integral_E dX integral_0^s dY integral_RT du
                    K_E,b^mn(X) u(A,B) K_C,12^pq(Y;s).   (C5)
```

The minus and 1/4 come from the original M0,R0 half-vertices, not
from a choice of RT orientation. Equation(C5) is a definition by the
SAME smooth regulated kernels, not a product of unsupported sharp
distributional traces. Original endpoint/center/modular integrals
act on the whole expression before any common limit is proposed.

## 3. Gauge flux retains its window source

For any two smooth legs the slice pullback epsilon_a=-n_a dSigma gives

```text
Omega_gf,r(M,R)=(1/(2kappa)) integral_r dSigma n_a
            [F_b(R) bar M^ab-F_b(M) bar R^ab].           (C6)
```

The complete conserved Euclidean cap has F(M0)=0 on its established
domain. This can be used on its continued leg only after the matched
continuation/face identity; keep the second term otherwise. For the
fold the Ward identity instead gives

```text
A=Box_vector-2,
C_A=A_R^-1-A_A^-1,
F R0=2kappa C_A div(J_s),
J_s=w_s K_C,12,
w_s(lambda)=integral_0^s dt delta(lambda-t).              (C7)
```

The spatial right-region restriction and any outer/tube windows are
also included in J_s. The identity uses the causal DIFFERENCE of
the vector inverse; it is not the globally sourced equation for a
retarded response alone. This sign agrees with F D_H=2kappa A^-1 R^dagger,
R^dagger=-2div and R0=-C_H J_s/2. Using the positive operator -A
requires changing the sign of its Green difference too.

If the continued complete-cap Ward identity holds, (C6) becomes the
explicit original-source functional

```text
Omega_gf,r(M0,R0)
 =integral_r dSigma n_a bar M0^ab [C_A div(J_s)]_b.       (C8)
```

There is no adjustable kappa left in front; the factor2kappa in
(C7) cancels it. Endpoint, lateral, ordered and regulator contacts
remain inside div(J_s). Their decomposition is supplied by the
[ordered source Ward review](holographic_bulk_ordered_source_ward_review_20261025.md),
not by asserting conservation of each restriction. Its root functional
is the actual two-angle matter charge

```text
Gamma_0,12,s[v]=-integral_r dSigma n_a v_b K_C,12^ab,
K_C,12,ab=i sqrt(2)[S_ab(W_>,+,W_<,+)-S_ab(W_>,-,W_<,-)]. (C9)
```

This is a difference of ordered Wick products. Both imaginary
preparation segments and both ordered geodesic rows are required
to obtain it from the original insertion. The lateral flux and
initial constraint/edge completion have their own terms. The real
Euclidean source gap from RT does not eliminate (C9).

## 4. If actual spacetime segments are introduced

Partitioning a covariant slice integral does NOT add a spacetime wall
or its joint. If the construction instead uses regulated spacetime
segments with the EH/GHY Dirichlet face polarization, J10--J12 give

```text
B_r=integral_boundary_r B_Sigma,
Omega_action,H,r=Omega_min,r+U_r-B_r+Omega_J,
Omega_action,phys,r=Omega_ADM,r+Omega_J
                   =Omega_min,r+U_r-B_r+Omega_J-Omega_gf,r.
```

Consequently the SAME bare leg pair in that polarization has

```text
Delta_bare,action
 =Xi_Sigma+Omega_min,complement+Omega_gf,r-U_r+B_r-Omega_J
 =Delta_bare,cov+B_r-Omega_J.                            (C10)
```

This is a conversion formula, not a choice to add both versions to
the selected graph. In the fixed orthogonal coordinate-face chart
the RT density of U_r-B_r+Omega_J is J13,

```text
(1/(4kappa)) {
 M_nm(R_ee+R_nn+R_mm)-R_nm(M_ee+M_nn+M_mm)
 +2(M_ne R_me-R_ne M_me)}.                              (C11)
```

For moving embeddings the metric pullback, normal frame and corner
coordinates must be varied together; J9--J12 define that prescription.
For an independently varying frame, its boost is not fixed to -h_nm.
The coefficient of the area/boost pair is 1/kappa. Its charge is
already the normal-boost charge, not another term to append.

The segment contour action is I_E-iS_++iS_- and includes J21's
angles, orientations and sewing references. For example, a smooth
Euclidean half-cap artificially split into two quadrants requires
+pi A/kappa to cancel the extra corner reference of the two sectors.
This is fixed by reproducing the unsplit action. Retaining the raw
extra area weight would change the prescription. It is not a physical
RT tension, a new entropy correction, or proof of a quantum edge
measure. The full scalar and ghost conormal data also transmit.

The review's decaying principal-symbol mode rejects induced-metric
Dirichlet plus F=0 as an ordinary strongly elliptic finite-face
inverse. Complete-H3 coercivity cannot repair that local failure.
Use transmission of the declared global domain, or explicitly prove
a different admissible segment realization. Full-component auxiliary
Dirichlet factorization alone is not the BRST physical cut.

## 5. Exact remaining equality

Choose ONE declared cut polarization consistently, including its
outer-face and counterterm data. With its Omega fixed, the allocation's
required original selected residual is still

```text
M_phys=M0+deltaM, R_phys=R0+deltaR, D_EL=D0+d_add,
Res_EL=Delta_bare+d_add-Omega(deltaM,R0)-Omega(M0,deltaR)
                                      -Omega(deltaM,deltaR). (C12)
```

Equations(C2),(C5),(C8) assign previously implicit current and RT
terms in Delta_bare with their actual source slots and fixed action
coefficients. Equation(C10) prevents their double counting if segment
factorization is used. They do not evaluate the remaining terms in
(C12), prove their cancellation, or reject the whole harmonic candidate.

Next carry the completed ordered source's root/lateral/regulator
functional through the constraint and transmission maps on the SAME
global domain. Identify which resulting leg/contact terms occupy E/L;
the imaginary preparation contributions keep their own placements.
Then control the common source/contour and RT traces, and evaluate or
prove the residual. The paper's sourced stress-volume term stays in
the ledger. No missing matter term is inferred from a boundary target.

This note assigns coefficients and placements; it reports no new
numerical test, numerical value, entropy coefficient, empirical
evidence, or novel theory of quantum gravity.

## Completed bounded review disposition

The author of the [join review](holographic_bulk_harmonic_join_review_20261025.md)
read C1--C12 and accepted their signs and original source factors in
the stated smooth regulated, fixed-face domain. C10 explicitly means
D0-Omega_action,phys,r. If subtracting Omega_action,H,r instead,
subtract Omega_gf,r from its displayed right side as well.
J9--J12 specify the fixed-face conversion and geometric data to be
varied; they do not by themselves complete the moving-embedding phase
space. The present note makes no such completion claim. Xi_Sigma is
retained. The separate initial-source finite-jump challenge is recorded
in the source Ward review and was not duplicated by this reviewer.
