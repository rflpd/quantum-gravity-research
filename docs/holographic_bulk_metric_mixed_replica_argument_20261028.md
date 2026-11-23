# Replica derivative of the direct geodesic metric row

2026-10-28. Working parent argument. Original scalar, geodesic completion,
radial/heat/cap source, unwrapped banks and fixed C0. The prior actual
finite scalar family is used, not a different preparation. Internal
geometry/domain challenges are in progress. This is NOT the full mixed
state/action response, physical cut, selected E/L value or entropy.

## MM1. First metric row on the actual finite FG background

Write the actual replica metric in the original geodesic labels as
g_n=z^-2 dz^2+gamma_n,ij dx^i dx^j, and let h_n be a prescribed covariant
metric direction in those same labels. It need not be FG restricted.
For r=z+epsilon xi_n^z and X^i=x^i+epsilon xi_n^i, linearize
|dr|^2=r^2 and grad(r).grad(X^i)=0 at fixed leading boundary data:

```text
partial_z(xi_n^z/z)=z(h_n)_zz/2,
partial_z xi_n^i=gamma_n^{ij}[(h_n)_zj-z^-2 partial_j xi_n^z],
xi_n^z=z/2 int_0^z s(h_n)_zz(s)ds,
xi_n^i=int_0^z gamma_n^{ij}(s)
                   [(h_n)_zj(s)-s^-2 partial_j xi_n^z(s)]ds. (MM1)
```

The lower constants vanish for the declared fixed boundary representative
and labels. These integrals require their stated convergence; arbitrary
rough metric fields are not thereby admitted. At n=1 they recover the
original G1 geodesic row after the nested radial integrals are exchanged.
The inverse embedding moves by MINUS xi, so

```text
delta_h O_c,n=-C int dz d2X F_c(z,X)z^-1/2
                         xi_n^a partial_a[phi(Psi_n(z,X))],
C=sqrt(2pi), F_c=tau(z)f_c(X).                           (MM2)
```

There is no additional measure variation at fixed original labels.
This is the direct metric dependence of the operator; minimal-action
Duhamel vertices are separate terms of the full covariance variation.

The frozen FG geometry gives dot gamma_ij=-partial_i partial_j sigma,
where sigma is the original boundary Weyl factor. The normalized chart
changes sigma by an affine function and leaves its Hessian unchanged.
Thus dot gamma^{ij}=z^4 partial_i partial_j sigma. For a fixed coordinate
h, dot xi^z=0 and

```text
dot xi^i=int_0^z s^4 partial_i partial_j sigma
               [h_zj(s)-(1/(2s))int_0^s u partial_j h_zz(u)du]ds. (MM3)
```

For a moving h_n add the original xi_1[dot h] to both components. A tensor
held fixed in target coordinates has dot h=Lie_W h after pullback; this
includes component Jacobians, not just differentiation of its scalar
coefficient. One must declare which direction is fixed before using MM3.

## MM2. Exact scalar source coefficient of that row

Let T_nG=[G sqrt(U/z)/J_n] composed with Psi_n^-1 be the previous scalar
source transport. Put V_n=Psi_n,* xi_n. Integration by parts in target
coordinates gives the direct metric-row source

```text
R_c,n=div_Y(F_c,n V_n)-F_c,n V_n^U/(2U)
     =T_n S_c,n,
S_c,n=div_X(F_c xi_n)-F_c xi_n^z/(2z).                 (MM4)
```

The second equality is the Piola change of variables: differentiation
of sqrt(U/z) cancels its U term, leaving the ORIGINAL radial half term.
The row is delta_h O_c,n=C int R_c,n psi d3Y. Signs differ from the
background-family generator because the inverse geodesic displacement
is -xi. Boundary terms vanish for the declared source and admissible h;
the z=0 condition uses xi^z=O(z) and the Dirichlet scalar, not tau(0)=0.

At n=1, with W=dot Psi_1,

```text
A_W G=-div(G W)+W^z G/(2z),
dot R_c=A_W S_c,1+div(F_c dot xi)-F_c dot xi^z/(2z).    (MM5)
```

The domain obligation is stronger than for T_nF alone: S contains a
first derivative of F, and A_W S requires another weak derivative.
The ORIGINAL quintic cutoff makes tau globally C1 and piecewise analytic
with bounded second derivatives, so it is a candidate H2 source without
replacing the radial profile. The separate source-domain review must
establish the precise weighted norm, admissible h and strong derivative.
Generic C2 regularity of w alone would not prove this extra fact.

For the scalar-closed direct row at a smooth admissible h, the resulting
finite-family formula, whenever that strong derivative is established, is

```text
A_c(n;h_n)=<delta_h Q_c>_n=sqrt(2) C^2 B_D(R_c,n,F_c,n),
dot A_c=sqrt(2) C^2 [B_D(dot R_c,F_c)+B_D(S_c,1,dot F_c)]. (MM6)
```

This differentiates the direct row, including both scalar endpoints of
Q. It is not the full metric derivative of <Q>, which also varies the
scalar action/kernel, and not the full second metric jet Q_AB. C0 is fixed.

## MM3. Exact scalar-closed coefficient before admitting rough fields

Write q_c,n=L_c,n/sqrt(z), with L_c,n=<phi(Psi_n)O_c,n> and

```text
q_c,n=C sqrt(U/z) [G_D F_c,n](Psi_n).
Ar_c,n=-sqrt(2) C tau f_c (partial_z q_c,n+q_c,n/(2z)),
Ai_c,n=-sqrt(2) C tau f_c partial_i q_c,n,
Ti_c,n(s,X)=int_s^R Ai_c,n(r,X)dr.                     (MM7)
```

Then A_c(n;h)=int(Ar xi^z+Ai xi^i). Swapping the MM1 integrals and
integrating the ORIGINAL horizontal metric derivative by parts yields
coordinate-density coefficients (sum i,j):

```text
A_c(n;h)=int ds d2X [Czz_c,n h_zz+Czj_c,n h_zj],
Czj_c,n=gamma_n^{ij}(s) Ti_c,n(s),
Czz_c,n=(s/2)int_s^R r Ar_c,n(r)dr
 +(s/2)partial_j int_s^R [gamma_n^{ij}(u)/u] Ti_c,n(u)du. (MM8)
```

The h_zj term occurs once; its coefficient is divided equally between
the two symmetric tensor slots in invariant notation. At n=1,
Czz=-s P_zz/2 and Czi=-s P_zi, which recovers the earlier row -<P,h>/2.
No inverse is applied separately to this nonconserved preparation tensor.

Differentiate MM8 by the product rule: one term differentiates the scalar
leg in Ar,Ai,Ti, and one differentiates gamma^{ij}. The latter is the
explicit geodesic-background contribution in MM3. Do not replace this
combined geometry/source family derivative by the earlier fixed-background
thermal derivative; adding that thermal derivative again would double count.

## MM4. Candidate actual-cap extension: exact missing analytic condition

The following sufficient norm makes the outstanding limit explicit:

```text
L(q)=sup_(0<z<=R,X in source banks)
       [sum_(|alpha|<=2) |partial_X^alpha q|/z+|partial_z q|]. (MM9)
```

Polynomial X weights can be allowed because f_c supplies a Gaussian.
IF q_c,n is differentiable at1 in MM9, uniformly in original centers,
then MM8 and its secants give

```text
|dot Czz|/s+|dot Czi|/s^2<=C E(X),
|[(Czz_n-Czz_1)/(n-1)-dot Czz]|/s
 +sum_i |[(Czi_n-Czi_1)/(n-1)-dot Czi]|/s^2
 <=epsilon_n E(X), epsilon_n ->0.                     (MM10)
```

Gamma^{-1}=O(s^2), dot gamma^{-1}=O(s^4), with bounded horizontal
derivatives on the banks. Upper tail integrals vanish at R and lower
moments are retained. Mapping this coordinate functional to the FIXED
n=1 tensor/frame/optical pairing gives P_frame=O(s^2 E), hence the same
v^-1 integrated bound and continuous pairing with N_EP(H) as the frozen
endpoint-mean theorem. The actual cap belongs to that domain.

This conditional conclusion fixes the reference metric field, angular
word and modular window. The moving metric/window/cut/state derivatives
remain distinct terms. For the original leading free-product selected
mean close only the scalar pair inside each unchanged word W; keep D_W
and its metric position. General constrained-cut brackets and G11--G12
ordering contacts are not erased by the scalar coefficient calculation.

Proposed route to MM9, not yet a completed theorem in this file: the
target-source secant may converge in Gaussian-weighted horizontal W2,infty
at n=1. Although tau'' jumps, its horizontal-chain contribution carries
(partial_X z_inverse)^2=O((n-1)^2 z^2), so after division by n-1 it tends
to zero. The remaining terms use continuous tau and tau'. For a source H,
horizontal derivatives of G_D H can be moved to H, and the first normal
kernel derivative has an integrable 3D |Y-Y'|^-2 singularity. This controls
partial_U partial_X^alpha G_D H for |alpha|<=2, and the zero Dirichlet
trace gives a factor U. Pullback to Psi_n must STILL be controlled in
the quotient norm MM9, with all mixed derivatives and boundary traces.
Do not claim MM10 for the actual cap before this last step is proved
and independently challenged.

The next exact tests should cover the defining-coordinate equations,
gamma-inverse derivative, Piola half-factor, original G1 recovery,
radial tail exchange and the necessity of the geometry term. Algebra
tests alone cannot prove MM9 or the full gravity/entropy result.
