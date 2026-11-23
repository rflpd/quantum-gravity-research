# Actual conditional source and its sewing variation

2026-10-25. Interval9 bounded independent review. **Completed scalar
conditional/sewing derivation and independent fixed-background domain audit.**
Only this new file is owned. No numerical campaign, agent, old-check replay,
change of source, or physical-right-algebra construction.

The finite conditional response is computable. It consists of a varied
conditional polynomial and the precision/measure score of the retained
Gaussian. Their sum, not either separately, reconstructs the complete
covariance derivative. The Schur contribution is an allocation of the
original vertex, not an additional preparation stress.

The all-center Woodbury family and its source curvature are S9a–e. The
interface generator polynomial is S22–S25 and the ordered response is
S26–S30. Section 10 accepts the parent's continuum source-space determinant
and free scalar state family, with an explicit bound on its second normal
state derivative. None of these identifies a physical gravitational cut.

## 1. Fixed source and common contour coordinates

Use the original scalar mass -3/4, normalizable scalar realization,
`a=tan(pi/8)`, heat length `.16`, radial epsilon `.04`, and radial upper
support `.4`. For each original source center c,

```text
O_c = integral dmu_c(p) phi(p),
dmu_c(p)=sqrt(2pi)[-w'(r)] f_c(X) dr d2X/sqrt(r),
Q_c=(O_c^2-C0_cc)/sqrt(2).                                  (S1)
```

The explicit w, capped Gaussian f, ket measure dJ and reflected bra are
fixed by [ordered-row G4, lines 96–136](holographic_bulk_ordered_geodesic_row_review_20261025.md).
There is one c for both factors and one original dJ(c). No independent
bilocal source or crossed source topology is introduced. C0 is fixed,
including its original smeared normal contact; its metric derivative is
zero. The two actual angular positions and geodesic metric paths are those
of [G5–G9, lines 138–260](holographic_bulk_ordered_geodesic_row_review_20261025.md#L138).

First work on ONE supplied finite contour realization, with all banks,
orientation weights, cut matching, and regulator included in its scalar
precision K. The formulas extend analytically from a convergent Gaussian;
for a complex contour they are bilinear transpose identities on the
declared integration cycle, with a consistent determinant branch. They do
not assert positivity of a Lorentzian or metric Gaussian. If a regulator
filters the covariance, K means its ACTUAL effective inverse, with that
regulator's variation. See [Ward W7, lines 142–159](holographic_bulk_ordered_source_ward_review_20261025.md#L142).

Write scalar coordinates as (x,y), with interior x and retained cut y:

```text
K = [ A  B ; B^T  C ],       D=A^-1,
P=-D B,                     H=[P;1],
S=C-B^T D B,                V=S^-1,
ell_c=(a_c,b_c),            r_c=b_c+a_c P,
d_c=a_c D a_c^T,
G=K^-1=diag(D,0)+H V H^T.                                 (S2)
```

The font/plain letter P here is the conditional extension matrix, NOT the
geodesic preparation tensor P_cc. The polynomial below is called q_c to
avoid also overloading W22's P_c. A is K_II, B is K_IGamma, and C is the
full K_GammaGamma. All retained endpoints of an open density kernel may
be included in y; any still-unintegrated matching delta is retained before
solving for independent y. Matrix invertibility is an explicit assumption
of this finite scalar reduction, not a removal of gravitational gauge or
edge constraints.

At fixed y, x=P y+eta and <eta eta^T>_D=D. Thus

```text
q_c(y)=E[Q_c|y]=[(r_c y)^2+d_c-C0_cc]/sqrt(2),
W(y)=mu (2pi)^(n_I/2) det(A)^(-1/2) exp[-y^T S y/2].       (S3)
```

Here mu contains the remaining coordinate measure factor; an independent
quadratic scalar interface action is included in C. If mu is scalar-field
independent it factors as displayed. A field-dependent gluing measure
must instead be retained as an insertion or absorbed into its actual
effective action; it is not a constant determinant.

This is the actual W22 conditional source, including the squared
conditional mean even when b_c=0. See [Ward lines 473–524](holographic_bulk_ordered_source_ward_review_20261025.md#L473).

## 2. Complete metric variation at fixed retained coordinates

Let delta denote one arbitrary admissible metric direction, including
variation of the precision, row, contour basis and measure if prescribed.
First fix the coordinates y. Direct differentiation gives

```text
delta D=-D delta A D,
delta P=-D(delta B+delta A P),
delta S=delta C+delta B^T P+P^T delta B+P^T delta A P
       =H^T delta K H,
delta V=-V delta S V,
delta r_c=delta b_c+delta a_c P+a_c delta P,
delta d_c=delta a_c D a_c^T+a_c D delta a_c^T
                                      -a_c D delta A D a_c^T,
delta q_c(y)=[2(r_c y)(delta r_c y)+delta d_c]/sqrt(2).     (S4)
```

In particular no delta P appears explicitly in delta S: those terms
cancel because the interior mean is stationary. This is not permission
to omit delta P in delta r_c. Both original metric-dependent rows occur
in delta d_c and delta q_c.

The unnormalized retained measure has score

```text
j[h;y]=delta log W
      =delta log mu-(1/2)tr(D delta A)-(1/2)y^T delta S y,
delta(W q_c)=W[delta q_c+q_c j].                           (S5)
```

After sewing all y with a field-independent mu,

```text
delta log Z=delta log mu-(1/2)tr(D delta A)
                                    -(1/2)tr(V delta S),
j_0[h;y]=delta log(W/Z)
       =-(1/2)[y^T delta S y-tr(V delta S)].                (S6)
```

Equivalently `delta log det K=tr(D delta A)+tr(V delta S)`.
This fixes both determinant factors and the score sign. A scalar-only,
field-independent Jacobian cancels in the normalized scalar mean. It
does NOT license discarding the unnormalized W or its h dependence before
the metric integral, nor a joint/ghost or field-dependent state insertion.

Put barq_c=<q_c>_V=(d_c+r_c V r_c^T-C0_cc)/sqrt(2). Wick contraction of
the fourth-degree score term gives the explicit completed vertex

```text
Gamma_c[h]=delta barq_c
 =<delta q_c>_V+<(q_c-barq_c)j>_V
 =[delta d_c+delta r_c V r_c^T+r_c V delta r_c^T
                         -r_c V delta S V r_c^T]/sqrt(2). (S7)
```

The last coefficient is -1/sqrt(2), not -1/(2sqrt(2)): the two Wick
cross-contractions cancel the 1/2 in the Gaussian score. The constant
`d_c-C0_cc` does not contribute to that covariance, but its derivative
delta d_c still contributes through the first term. It is incorrect to
subtract d_c(g) as a metric-dependent replacement for fixed C0.

For clarity the fully centered source tangent density and its derivative
are also explicit:

```text
nu=W/Z,             X_c=nu(q_c-barq_c),
delta X_c=nu[delta q_c-Gamma_c+(q_c-barq_c)j_0],
partial_lambda nu_lambda|0=-X_J,
X_J=integral dJ(c) X_c.                                   (S8)
```

The action convention is `I+lambda integral J Q`; the last sign is minus.
S8 is a configuration-density formula after the stated complete scalar
sewing. For an open operator kernel use W, the uncontracted cut labels,
and its actual trace; do not equate a diagonal configuration density with
the physical reduced gravitational state.

## 3. Explicit source-conditioned precision, not an unknown interface

For a single original c, the source changes the full finite precision to
`K_lambda=K+sqrt(2)lambda ell_c^T ell_c`, with the separate constant factor
`exp(lambda C0_cc/sqrt(2))`. Integrating x exactly yields

```text
t_c=1+sqrt(2)lambda d_c,
S_lambda=S+sqrt(2)lambda r_c^T r_c/t_c,
W_lambda(y)/W(y)
 =exp(lambda C0_cc/sqrt(2)) t_c^(-1/2)
                       exp[-lambda(r_c y)^2/(sqrt(2)t_c)]. (S9)
```

This identity is used only near lambda=0 with an invertible precision and
the same determinant branch. In particular

```text
partial_lambda log W_lambda|0=-q_c,
partial_lambda delta log W_lambda|0=-delta q_c,
partial_lambda delta W_lambda|0=-W(delta q_c+q_c j).        (S10)
```

It exhibits the scalar-independent conditional source vertex
`delta d_c/sqrt(2)` and the quadratic retained vertex
`[delta r_c^T r_c+r_c^T delta r_c]/sqrt(2)`. The retained precision response
in S7 supplies the remaining contraction. For the actual J sum use the
linear coefficient integrated in c; S9 is not permission to turn that sum
into one new rank-one source or introduce cross-center terms.

### 3.1 The complete original bank and its second source derivative

For the ACTUAL bank, retain its rank matrix. In a finite source quadrature
let `w_c` denote the original positive dJ weights, including each reflected
bra once, and stack rows `L_c=sqrt(w_c) ell_c`. This L is a matrix of
source rows, not the spacetime scalar leg L_c elsewhere in the project.
For a finite scalar coordinate space one can alternatively form
`L^T L=integral dJ(c) ell_c^T ell_c` exactly before factoring it; a source
quadrature is not required by the algebra. Set

```text
Q_J=(phi^T L^T L phi-c0)/sqrt(2),    c0=integral dJ(c) C0_cc,
L=(L_I,L_Gamma),
C_D=L_I D L_I^T,                   R=L_Gamma+L_I P,
t=sqrt(2)lambda,                   M_lambda=(1+t C_D)^-1.

S_lambda=S+t R^T M_lambda R,
D_lambda=D-t D L_I^T M_lambda L_I D,
P_lambda=P-t D L_I^T M_lambda R,
W_lambda(y)/W(y)
 =exp(lambda c0/sqrt(2)) det(1+t C_D)^(-1/2)
                        exp[-t y^T R^T M_lambda R y/2].     (S9a)
```

This is Woodbury applied to `K_lambda=K+t L^T L`, retaining the original
bank instead of falsely replacing it by one summed row. The first two
derivatives of its conditional parameters are

```text
S'_0=sqrt(2)R^T R,               S''_0=-4 R^T C_D R,
D'_0=-sqrt(2)D L_I^T L_I D,      D''_0=4D L_I^T C_D L_I D,
P'_0=-sqrt(2)D L_I^T R,          P''_0=4D L_I^T C_D R.
V'_0=-sqrt(2)V R^T R V,
V''_0=4V R^T R V R^T R V+4V R^T C_D R V.                  (S9b)
```

V_lambda in S9b is the sewn retained covariance S_lambda^-1, using the
actual matching. Define the two explicit conditional source polynomials

```text
q_J(y)=[y^T R^T R y+tr C_D-c0]/sqrt(2),
v_D(y)=tr(C_D^2)+2 y^T R^T C_D R y.

partial_lambda log W_lambda|0=-q_J,
partial_lambda^2 log W_lambda|0=v_D,
W'_0=-W q_J,                  W''_0=W(q_J^2+v_D).          (S9c)
```

Indeed `v_D=Var(Q_J|y)` in the convergent real Euclidean Gaussian; the
same formula is its analytic bilinear continuation on the supplied
contour. Therefore the second line is also the exact conditional
two-insertion identity `E[Q_J^2|y]=q_J^2+v_D`. In components,

```text
tr C_D^2=sum_(b,c) w_b w_c (ell_I,b D ell_I,c^T)^2,
2 y^T R^T C_D R y
 =2 sum_(b,c) w_b w_c (r_b y)(ell_I,b D ell_I,c^T)(r_c y).
```

These cross-center contractions are forced by the expansion of TWO
insertions of the existing `integral J Q`; they are not a new crossed
vertex in a single Q_c or an independent bilocal deformation.

After complete sewing, put

```text
C=L G L^T=C_D+R V R^T,
barq_J=(tr C-c0)/sqrt(2),
Z_lambda/Z_0=exp(lambda c0/sqrt(2)) det(1+t C)^(-1/2),
partial_lambda log Z_lambda|0=-barq_J,
partial_lambda^2 log Z_lambda|0=tr C^2.

nu'_0=-nu(q_J-barq_J),
Y_J:=nu''_0=nu[(q_J-barq_J)^2+v_D-tr C^2].                 (S9d)
```

Y_J is the SECOND DERIVATIVE, not its Taylor coefficient Y_J/2. Its
sewn integral is zero: `Var(q_J)+<v_D>=tr(C_D+RVR^T)^2`.
For an open density kernel the same normalized-kernel expression uses
its open q_J and v_D, with barq_J and tr C^2 computed by the declared
trace matching; it is not the diagonal configuration probability in
place of that operator kernel. In particular fixed c0 remains in q_J
and in the reference transfer until normalization is performed.

Metric differentiation of the new conditional terms is also explicit:

```text
delta C_D=delta L_I D L_I^T+L_I D delta L_I^T
                                      -L_I D delta A D L_I^T,
delta R=delta L_Gamma+delta L_I P+L_I delta P,
delta q_J=[y^T(delta R^T R+R^T delta R)y+tr delta C_D]/sqrt(2),
delta v_D=2tr(C_D delta C_D)
 +2y^T(delta R^T C_D R+R^T delta C_D R+R^T C_D delta R)y.
delta tr C^2=2tr(C delta C),
delta C=delta L G L^T+L G delta L^T-L G delta K G L^T.       (S9e)
```

For example, with `F_Y=(q_J-barq_J)^2+v_D-tr C^2`, the full metric
derivative of S9d is
`delta Y_J=nu[j_0 F_Y+2(q_J-barq_J)(delta q_J-delta barq_J)
                      +delta v_D-2tr(C delta C)]`.
This specifies the scalar Gaussian curvature input without starting a
metric-cumulant or loop calculation.

For a positive finite Euclidean precision and the original positive
weights, S9a defines a genuine Gaussian family whenever
`1+sqrt(2)lambda C` is positive; this includes a neighborhood of zero
and every nonnegative lambda. On a complex contour it is instead the
local analytic identity with its chosen cycle. The formulas alone do
not establish a continuum trace-class C_D or C, a Fredholm determinant,
or interchange of source, angular, spectral and metric limits. Those
operator-ideal and contour estimates require the actual source. Section 10
now supplies the source-space/Fredholm and free-state part by auditing the
new parent argument; it does not supply the separate contour/metric limits.

## 4. Exact reconstruction of the full original derivative

Define `u_c=D a_c^T`, `t=V r_c^T` (t here is only a vector), and
`L=G ell_c^T=(u_c+P t,t)`. Substituting S4 into S7 gives

```text
sqrt(2) Gamma_c
 =2 delta ell_c L-L^T delta K L
 =delta ell_c G ell_c^T+ell_c G delta ell_c^T
                                      -ell_c G delta K G ell_c^T. (S11)
```

The verification is a direct block expansion: delta d_c contributes
`-u_c^T delta A u_c`; extension variation contributes
`-2u_c^T(delta B+delta A P)t`; and the score contributes
`-t^T H^T delta K H t`. Their sum is exactly `-L^T delta K L`.
Explicit row variations give `2 delta a_c(u_c+P t)+2 delta b_c t`.
No inverse-contact identity or old numerical check was replayed.

Thus the conditional covariance, conditional mean, and retained-score
terms are all necessary. The source-dependent determinant in S9 and the
Schur response in S7 cannot be erased by normalizing each half-cap
independently. This extends the restricted older fixed-join calculation
in [conditional sewing argument, lines 3–35](holographic_bulk_cap_continuum_sewing_argument_20261014.md#L3)
without assuming reflection-even variations or zero join fields.

The complete Euclidean derivative is already

```text
Gamma_c[h]=(1/2)<K_E,c,h>,
K_E,c=sqrt(2) S_m(L_c,L_c)-P_cc=-T_cc.                     (S12)
```

Here S_m is the scalar stress bilinear, not the Schur matrix. The row-only
part of S11 is `-<P_cc,h>/2`; the action-only part is
`+<sqrt(2)S_m(L_c,L_c),h>/2`, in the conventions of
[source-vertex equations 5–10, lines 125–216](holographic_bulk_source_vertex_review_20261024.md#L125).
The Schur terms in S7 distribute those existing contributions across a
cut. Adding them to an already complete K_E response double counts them.

Further ordered-contour and independent cut-state terms are specified
below before making any physical interpretation of S12.

## 5. The actual rows and the two-angle version of the identity

The entries of ell are not freely fitted boundary coefficients. If E_A(p)
is the interpolation row for the actual contour scalar coordinate A,
then `ell_c,A=integral dmu_c(p) E_A(p)`. In a fixed auxiliary coordinate
space its derivative is explicitly

```text
delta ell_c,A[h]
 =-integral dmu_c(p) integral_0^r ds {
       r s/2 h_zz(s,X) partial_r E_A(r,X)
      +s^2 h_zi(s,X) partial_i E_A(r,X)
      -s(r^2-s^2)/4 partial_i h_zz(s,X) partial_i E_A(r,X)}
   +integral dmu_c(p) delta_basis E_A(p).                  (S13)
```

Sum i=x,y. The last term is the specified variation of the finite field
basis/domain, if present, at fixed background point; it does not repeat
the inverse-embedding variation in the first three terms. Each row slot
must use this same convention. The action part of the precision variation
in a Euclidean bulk segment is

```text
delta K_AB[h]|bulk=-integral sqrt(g) h^ab S_m,ab(E_A,E_B),
delta I_m=(1/2)phi^T delta K phi=-<h,T_m>/2.                (S14)
```

Retain the actual boundary action, basis and regulator derivatives in
addition to S14. A forward real segment has `delta I_C=-i<h,T>/2` and a
backward segment `+i<h,T>/2`. These factors belong inside delta K. They
are not another i to append after computing the ordered discontinuity.

For the original modular two-angle insertion, do the Schur calculation
at each ordered endpoint pair BEFORE integrating the midpoint window.
Let its two actual contour rows be `ell_1=(a_1,b_1)` and `ell_2=(a_2,b_2)`.
Use the same D,P,S and define

```text
r_j=b_j+a_j P,             d_12=a_1 D a_2^T,
q_12(y)=[(r_1 y)(r_2 y)+d_12]/sqrt(2),
delta d_12=delta a_1 D a_2^T+a_1 D delta a_2^T
                                      -a_1 D delta A D a_2^T,
delta q_12=[(delta r_1 y)(r_2 y)+(r_1 y)(delta r_2 y)
                                             +delta d_12]/sqrt(2),
Gamma_12[h]=[delta d_12+delta r_1 V r_2^T+r_1 V delta r_2^T
                                  -r_1 V delta S V r_2^T]/sqrt(2).
                                                               (S15)
```

The reference is subtracted once as `-C0_cc` times the source-free
transfer, after the original same-c endpoint integration. No arbitrary
point-pair density for C0 is invented. S15 is a bilinear ordered identity;
no Hermitian conjugate or termwise real projection is inserted.

In S13 the metric point is (s,X_j), with its own angle theta_0(s). The
two original scalar angles remain distinct. Splitting ell or its
derivative into interior/retained blocks does not move that point to
the scalar endpoint or to the initial slice. The three ordering domains
per cap, tensor Jacobians, and independent slot derivatives are exactly
[ordered-row G3 and G5–G9, lines 68–79 and 138–260](holographic_bulk_ordered_geodesic_row_review_20261025.md#L68).
At a crossing use

```text
partial_mu T(...B_j...)
 =T(...D_mu B_j...)
  +(partial_mu theta_j) sum_(k!=j) delta(theta_j-theta_k)
                                      T(...[B_j,B_k]...),
```

with the derivative-delta terms when two independent slot derivatives
occur. These are [G11–G12, lines 300–355](holographic_bulk_ordered_geodesic_row_review_20261025.md#L300).
They survive as entries of delta ell or delta K when the actual regulated
algebra makes them nonzero. The normal covariance contact already in D
and V is a different contact and is retained in S11. No precision block
is windowed AFTER solving for P or V: choose the actual bank and contour
action first, then eliminate its interior. This matters for nonconserved
windows and for paths which cross an angular ordering boundary.

## 6. A changed interface: explicit coefficients and matching derivative

There are two distinct uses of S4–S7.

* If the input K is already the fully sewn original precision, these
  equations merely allocate its existing derivative. No extra interface
  vertex is added.
* If a particular cut state, quadratic interface action, or matching
  map is separately varied, put that variation into its actual blocks
  and rows. The resulting interface contribution is the same explicit
  linear functional S7 with ONLY those directional variations.

For example, keep A,B and ell fixed and vary an independent quadratic
scalar cut action `y^T C_Gamma y/2`. With `t_c=V r_c^T`,

```text
Gamma_Gamma,c[h]=-(1/sqrt(2)) t_c^T delta C_Gamma[h] t_c,
K_Gamma,c[h]:=2 Gamma_Gamma,c[h]
            =-sqrt(2) t_c^T delta C_Gamma[h] t_c.            (S16)
```

This is the retained scalar contribution to the graviton insertion
vertex in the convention `Gamma=<K,h>/2`. Its sign is fixed by the
negative Gaussian precision score. For a general assigned interface
variation the explicit replacement is

```text
Gamma_Gamma,c=(1/sqrt(2))[
 delta_Gamma d_c+delta_Gamma r_c V r_c^T
 +r_c V delta_Gamma r_c^T-r_c V delta_Gamma S V r_c^T].       (S17)
```

Thus the coefficient is a function of the given blocks, their assigned
variations and the actual source rows. It is not an unknown symbol
delta I_Gamma. A quadratic part of delta log mu can be included by its
negative in delta C_Gamma; a general nonquadratic part contributes the
explicit covariance `<(q_c-barq_c)delta log mu>`. A linear part has zero
covariance with this even q_c in the centered Gaussian. A scalar constant
has zero covariance, although its unnormalized variation is still S5.

Matching deltas can be differentiated without leaving an unknown term.
For example, for independent left/right configuration coordinates, use

```text
I_match=mu_Gamma delta(y_+-T_Gamma y_-),
delta I_match=(delta log mu_Gamma)I_match
 -mu_Gamma (delta T_Gamma y_-)^a partial_(y_+^a)
                                        delta(y_+-T_Gamma y_-). (S18)
```

Integrating the second term by parts acts with the POSITIVE
`(delta T_Gamma y_-) . partial_y+` on all adjacent kernels, INCLUDING
their conditional q_c. If the constraint is instead
`A_Gamma y_+-B_Gamma y_-=0`, then
`T_Gamma=A_Gamma^-1 B_Gamma` and the delta contributes the Jacobian
`det(A_Gamma)^-1`; differentiate that determinant too. These formulas
assume constant rank and a fixed integration orientation/cycle.

Equivalently solve the independent-coordinate matching before applying
S7. If Y=T y embeds the independent retained coordinates into the open
cut coordinates, the pullback is

```text
S=T^T S_open T,       r_j=r_j,open T,
delta S=delta T^T S_open T+T^T delta S_open T+T^T S_open delta T,
delta r_j=delta r_j,open T+r_j,open delta T.                (S19)
```

Its measure is the one induced by the SAME matching delta. Trace closure
of an operator kernel is the example `Y=(y,y)`, not an integral over
independent y_+ and y_-. Consequently S6–S8 use the sewn S and V in these
independent coordinates. Their application to an open density kernel
without its trace matching would be wrong. The unnormalized formulas
S3–S5 also apply before closure, with S_open and the open rows.

## 7. Explicit generator mismatch, including scalar normal momentum

An interface Ward test uses the actual generator difference of W21:
`delta W+G_+ W-W G_-`. It is not just a variation of S. Here is its full
finite Gaussian polynomial, including derivatives of the conditional
source. This also shows what an initial-state basis variation contributes.

Use an open Gaussian kernel `W(Y)=a exp[-Y^T S_open Y/2]`,
`Y=(y_+,y_-)`, and set `k_+=(S_open Y)_+`, `k_-=(S_open Y)_-`.
Let the supplied scalar canonical generator on each side be Weyl ordered,

```text
G_+=i Q_+,   G_-=i Q_-,
G_s=(B_s y_s).partial_s+(1/2)tr B_s
       +(i/2)y_s^T U_s y_s-(i/2)partial_s^T N_s partial_s+i c_s,
U_s=U_s^T, N_s=N_s^T,                    s=+,-.             (S20)
```

The letter N_s is a kinetic matrix, not a lapse or V=S^-1. Its presence
is essential for a normal deformation: such a generator is not merely a
change of scalar configuration coordinates. On a fixed finite canonical
scalar discretization the matter generator is obtained from

```text
Q_v^m=integral_Sigma {v_perp/2 [pi^2/sqrt(gamma)
           +sqrt(gamma)((D phi)^2+m^2 phi^2)]
                         +v^i (pi partial_i phi)_Weyl},
v_perp=-n.v,                 v=v_perp n+v_parallel.        (S21)
```

Thus U_s is its gradient/mass quadratic form, N_s its `v_perp/sqrt(gamma)`
momentum form, and B_s its `v^i partial_i` form on the dual field/momentum
bases. This is the matter part of [Ward W8, lines 196–219](holographic_bulk_ordered_source_ward_review_20261025.md#L196).
Lateral faces, constraints and a gravity/edge completion are not thereby
constructed. Arbitrary finite projections must keep their actual
canonical and ordering defects rather than assume S21 implements them.

Right multiplication by G_- is a formal transpose under the configuration
integral, NOT Hermitian conjugation of contour coefficients. With
`j=delta log W` from S5 on the open kernel, direct differentiation gives

```text
b_0(Y):=(delta W+G_+W-WG_-)/W
 =j+(1/2)tr(B_++B_-)
    -(B_+ y_+).k_+-(B_- y_-).k_-
    +(i/2)[y_+^T U_+ y_+-y_-^T U_- y_-
            -k_+^T N_+ k_++k_-^T N_- k_-
            +tr(N_+ S_open,++)-tr(N_- S_open,--)]
    +i(c_+-c_-).                                         (S22)
```

For the original conditional source polynomial q_c on this open kernel,
the complete source-conditioned interface variation is

```text
B_c:=delta(W q_c)+G_+(W q_c)-(W q_c)G_-
    =W[q_c b_0+d_Gamma q_c],
d_Gamma q_c=delta q_c
 +(B_+y_++i N_+ k_+).partial_+ q_c
 +(B_-y_--i N_- k_-).partial_- q_c
 -(i/2)tr(N_+ partial_+partial_+ q_c)
 +(i/2)tr(N_- partial_-partial_- q_c).                    (S23)
```

Every derivative in S23 is explicit. Writing r_c=(r_+,r_-),

```text
partial_s q_c=sqrt(2)(r_c Y) r_s^T,
partial_s partial_s q_c=sqrt(2) r_s^T r_s.                 (S24)
```

For the two-angle version use S15; its Hessian is
`(r_1,s^T r_2,s+r_2,s^T r_1,s)/sqrt(2)`. In particular the kinetic
generator contributes the nonzero conditional constants
`-i r_+ N_+ r_+^T/sqrt(2)+i r_- N_- r_-^T/sqrt(2)` on the diagonal.
They would be missed by treating the generator as a scalar multiplication
of W22. They are finite canonical derivative contacts, not new C0 terms.

After the actual other cuts and trace are sewn, the normalized interface
Ward contribution is precisely

```text
Gamma_Gamma,c[v]
 =Z^-1 Sew[W{(q_c-barq_c)b_0+d_Gamma q_c}].                 (S25)
```

The sewing includes all shared variables and matching; it is not an
arbitrary thermal trace. S22–S25 replace the symbolic W23 source factor
by a polynomial of the supplied S_open, its derivative, source rows and
canonical generator matrices. Set G_+=G_-=0 for an ordinary fixed-basis
metric variation and they reduce to S5–S7 after closing the cut. For a
pure-gauge direction use the actually matched G_v=i Q_v. A general metric
direction does not determine a cut-state connection G_s[h] by itself.

A consistent passive retained-coordinate change provides a useful exact
orientation check. If `delta y=B y`, its compensated data obey

```text
delta r=-r B,   delta S=-B^T S-S B,
delta V=B V+V B^T,   delta log mu=-tr B.
```

Then Gamma_c=0 in S7 and `delta(nu q_c)=-div_y(B y nu q_c)` before
integration. For a genuine matched change of operator basis the kernel
law is instead `delta W=-G_+W+WG_-`, and the source kernel obeys the same
law only if its rows, domains and contacts are transported too. Thus
S25 vanishes for a true change of representation. Holding the initial
state fixed while transforming its insertion does not satisfy that law.

The latter is the precise distinction behind
`delta rho0=-[G_v,rho0]`: its trace with Q cancels the open insertion
`delta Q=-[G_v,Q]` with the opposite sign, as in
[Ward W20–W21, lines 441–471](holographic_bulk_ordered_source_ward_review_20261025.md#L441).
It is a separate state/trace variation unless it is ALREADY included in
the common K, matching and basis. Neither scalar Gaussian elimination
nor a proper-boundary gauge label assigns it to a physical right algebra.

## 8. Ordered mixed response and its coefficient

The finite response must be computed on the two actual contour orderings,
not turned into a Euclidean expectation after the cut. Label them o=>,<
according to the external observable words `h_sigma Q` and `Q h_sigma`.
Keep their original internal endpoint order, ket/bra bank, metric-slot
position and matching. At a given assigned interface metric coordinate
alpha, the explicit scalar coefficient on each ordering is

```text
v_Gamma,12,o,alpha=(1/sqrt(2))[
 (delta_alpha d_12)_o+(delta_alpha r_1)_o V_o r_2,o^T
 +r_1,o V_o (delta_alpha r_2)_o^T
 -r_1,o V_o (delta_alpha S)_o V_o r_2,o^T].                 (S26)
```

Only the assigned interface variation is used here; all other metric
directions are held fixed for this decomposition. If the physical
interface also specifies a cut-basis connection, its contribution is the
coefficient of h_alpha in S22–S25, including S24's momentum derivatives.
These are additional explicit polynomial contractions with the SAME
Gaussian. For an unclosed cut use S23 and then the actual sewing, not an
invented V_o inverse of the unclosed density kernel.

In a supplied leading Gaussian metric/scalar realization write
`D_g,o(sigma,alpha)` for the metric contraction with alpha at its actual
position in contour o. The one-metric-contraction amplitudes and their
commutator difference are

```text
M_Gamma,12,o(sigma)=sum_alpha D_g,o(sigma,alpha) v_Gamma,12,o,alpha,
delta R_Gamma,12(sigma)
 :=i(M_Gamma,12,>(sigma)-M_Gamma,12,<(sigma))
 =i sum_alpha [D_g,> v_Gamma,12,>,alpha
                              -D_g,< v_Gamma,12,<,alpha]. (S27)
```

For a diagonal original c replace S26 by S17. A metric coordinate alpha
can denote a path point, an interface variable or a smeared continuum
test on a prescribed bank; the sum includes its declared measure.
The metric Wick kernel, its physical cut and its state have to be
supplied. S27 computes the scalar source-conditioned coefficient that
was missing in the symbolic interface formula; it does not supply that
metric kernel.

There is no further 1/2 in S27: S26 is the derivative Gamma itself,
and the graviton insertion tensor would be `K_Gamma=2 Gamma_Gamma`.
There is one external i, from the definition of the commutator. The
oriented action factors inside delta K were already specified in S14.
Only if the two scalar coefficients are actually equal and the metric
slot orders differ correspondingly may S27 be written as C_h times one
coefficient. In general its difference must remain as displayed. It is
not a product of a scalar commutator and a scalar covariance, nor a
product of two scalar commutators. This is the same order issue as
[original assignment A12–A14, lines 310–375](holographic_bulk_original_modular_assignment_review_20261025.md#L310)
and [internal preparation equations 3–4, lines 73–106](holographic_bulk_internal_preparation_derivative_20261025.md#L73).

For the FIXED-reference, original modular insertion part, the remaining
source assembly is fixed as well:

```text
delta R_Gamma,J,mod(sigma)
 =-integral dJ(c) integral dmu_c(1)dmu_c(2)
        integral ds W_m(s) delta R_Gamma,12(sigma;s),
m=(theta_>+theta_<)/2,
W_m(s)=1/[4 sinh^2((s+i m)/2)].                            (S28)
```

The two endpoints inside each S26 have Euclidean offsets
`+(theta_>-theta_<)/2` and its negative, with their inherited order and
the common real modular shift. Both offsets and each metric path angle
remain in K_o and ell_j,o. The outer minus is the accepted action-source
midpoint-window convention, not a change to the plus insertion vertex
S12. Equivalently use the original ordered transfer and its cosh/resolvent
before this factorization. No source weight or angular midpoint is
replaced by a center value. Fixed C0 has no commutator, but its
reference-transfer and normalization derivatives remain in the full
state derivative.

Keep a common regulator through both endpoint integrals and the modular
integral in S28. An individual imaginarily shifted contraction need not
exist as a continuum distribution; neither this block identity nor an i0
defines it outside its KMS domain. The separate real-fold divided
difference retains its 1/omega tail. No exponential bound for a complete
modular logarithm is assigned to that bare diagram. These are the
accepted qualifications in [assignment sections 9–10, lines 547–774](holographic_bulk_original_modular_assignment_review_20261025.md#L547).

There is an important distinction between a vertex in a mixed covariance
and a nonzero initial commutator. If the only change is an initial joint
state with the operator algebra held fixed and `[h,Q_0]=0` identically,
then `i Tr(delta rho [h,Q_0])=0`. Its two ordered contributions to S27
must cancel. A nonzero derivative of <Q> or a nonzero conditioned
precision score alone is NOT evidence of a nonzero delta R_Gamma.
Metric-dependent source rows, interaction transport, or a changed
constrained initial algebra are different contributions and must be
assigned before taking the two orders. Even a coordinate metric row at
an equal-time cut can have zero metric commutator there but a nonzero
normal derivative. This review does not infer their physical values from
S16 or erase that initial jet.

## 9. Full reference-state derivative, and what remains separate

The open Gaussian kernel also specifies the reference derivative when
that kernel, its trace and the scalar initial state are actually the
chosen ones. Use `W_0(Y)` for its source-free open kernel, with trace Z,
`rho=W_0/Z`, and `A_c(Y)=rho(Y) q_c(Y)` (pointwise kernel multiplication).
Then at fixed trace coordinates

```text
delta rho(Y)=rho(Y)[j_open(Y)-delta log Z],
delta A_c(Y)=rho(Y)[delta q_c(Y)
                             +q_c(Y)(j_open(Y)-delta log Z)],
X_c=A_c-rho Tr A_c,
delta X_c=delta A_c-delta rho Tr A_c-rho Tr(delta A_c).     (S29)
```

Trace and kernel matching derivatives are supplied by S18–S19, not lost
from delta log Z. In particular A_c contains `-C0_cc rho/sqrt(2)`, whose
derivative is `-C0_cc delta rho/sqrt(2)` even though delta C0=0. This is
already in S29. It is not another row or a re-normal-ordering prescription.

Whenever a faithful operator reference and its resolvent derivative are
defined on the supplied regulator/domain, the full source-induced modular
log variation is also explicit. With `R_u=(rho+u)^-1`,

```text
delta K_J=L_rho[X_J],          L_rho[X]=integral_0^infinity du R_u X R_u,
delta_g(delta K_J)
 =L_rho[delta_g X_J]
 -integral_0^infinity du [R_u delta_g rho R_u X_J R_u
                              +R_u X_J R_u delta_g rho R_u]. (S30)
```

The minus sign in each extra term follows from differentiating a
resolvent. The first line uses `partial_lambda rho=-X_J`, so its source
sign is plus. S29 and S5 supply the Gaussian kernel coefficient of every
delta rho in S30; no unspecified delta I_Gamma is needed for that GIVEN
scalar sewing. A finite-dimensional Gaussian coordinate integral is not
by itself a finite-dimensional faithful operator state. S30 is conditional
on its actual operator realization and justified resolvent integrals;
it is not an automatic continuum trace-class assertion for a wedge.

For a source parameter rather than a metric direction, S9d similarly
provides `rho'_0=-X_J` and `rho''_0=Y_J`. Thus the corresponding second
derivative of the modular logarithm, if defined on this same reference,
is `-L_rho[Y_J]+2 integral du R_u X_J R_u X_J R_u`.
This is a scalar state-curvature input, not an O(kappa lambda^2)
gravitational calculation.

The separation needed for the original selected placement is now exact:

| Variation | What the conditional formula does with it |
|---|---|
| Original scalar action on every assigned cap/fold segment | delta A, delta B, delta C, delta P and delta S reconstruct its bulk stress vertex by S11. |
| Both original geodesic rows with their path order and contacts | delta ell reconstructs the already included -P_cc/2 on a complete Euclidean cap. |
| Interior determinant, Schur precision and normalization | S5–S10 and S9a–e retain the conditional mean and its source-dependent determinant; no half-cap normalization is discarded. |
| The same scalar gluing merely expressed in independent coordinates | S18–S25 reorganize existing terms; adding them to a fully sewn derivative again would double count. |
| An independently specified initial kernel, basis transport or matching variation | Its coefficients enter S17–S25 and S29. They affect the ordered response only according to S27, including any cancellation for a pure state change. |
| A physical gravitational right trace, joint/edge state, ghosts or a constrained initial algebra | Their additional data are not determined by scalar K, S and ell. This review neither sets them to zero nor replaces them by a scalar trace. |

The explicit scalar response is therefore an advance in the initial
interface calculation: given the actual block variations and cut
generator matrices, no source-conditioned Gaussian variation remains
symbolic. The remaining obstruction to calling it a physical completed
delta R_Gamma is the separate metric/right-algebra and joint/state
assignment, not a missing Schur differentiation. The original complete
Euclidean K_E pairing alone does not select that assignment.

## 10. Challenge of the actual continuum Gaussian-family candidate

Read the complete parent
[actual Gaussian sewing family, lines 10–177](holographic_bulk_actual_gaussian_sewing_family_20261025.md).
**Accept G1–G5, the stated conservative lambda neighborhood, and
`0<=C_D<=C` for conditioning on linear data of the same Euclidean Gaussian.**
There is no coefficient correction. This closes the fixed-background
source-space qualification left open after S9e. The detailed qualifications
below prevent that completion from being used as a claim about an
arbitrary right density matrix, a gravitational metric derivative, or a
separately continued contour term.

### 10.1 Form gap, source norm and the Fredholm determinant

For compact phi=z u, expanding the radial derivative gives

```text
int_H3 (|grad phi|^2-|phi|^2)
 =int dz d2X [z|partial u|^2+partial_z |u|^2]
 =int dz d2X z|partial u|^2.
```

Closure on the ORIGINAL normalizable Friedrichs domain therefore gives
`K_0=-Box-3/4>=1/4`. This is the scalar operator. It says nothing about
positivity of the gravitational conformal Gaussian or an alternate
scalar boundary domain.

The fixed source row S1 is exactly its invariant-volume density
`s_c=N z^(5/2)tau f_c`. Since `|chi_bank|<=1` and
`int_R2 H_ell^2=1/(4pi ell^2)`,

```text
||s_c||_L2(H3)^2
 <=(1/(2ell^2)) integral_0^R dz z^2 tau(z)^2,
||L||_HS^2<=M_J/(2ell^2) integral_0^R dz z^2 tau(z)^2,
C=L K_0^-1 L^*>=0,
Tr C<=4||L||_HS^2<=B_J
     :=2M_J/ell^2 integral_0^R dz z^2 tau(z)^2.             (S31)
```

The full positive measure dJ is already part of the source Hilbert space
`H_J=L2(dJ)`; do not multiply its covariance kernel by J a second time.
The finite radial integral is valid for the actual tau=-w', including its
lower endpoint. The known normal covariance contact is retained in the
equivalence to S1, not subtracted to obtain this bound.

The bulk field need not be an L2(H3)-valued random variable. Construct
`O=L G^(1/2) W_iso` from the scalar isonormal Gaussian instead. The map
`L G^(1/2)` is Hilbert-Schmidt by S31, so O IS an H_J-valued Gaussian
with covariance C and `E||O||^2=Tr C`. Its centered squared norm is the
original Q_J. Diagonalizing the positive trace-class C and taking the
monotone Gaussian product proves

```text
E exp(-lambda Q_J)
 =exp(lambda Cref/sqrt(2)) det_F(1+sqrt(2)lambda C)^(-1/2),
Cref=integral dJ C0_cc=Tr C at the reference background.   (S32)
```

For real lambda the domain is precisely positivity with a strictly
positive lower bound for `1+sqrt(2)lambda C`; the declared
`|lambda|<1/(4sqrt(2)B_J)` lies strictly inside it. For complex lambda
near zero use the determinant branch continuous from one. The bounded
operator covariance Woodbury formula and its first two derivatives in
parent G3 then follow from the resolvent identity. No wedge thermal
partition function appears in S32.

One wording qualification to parent lines 91–92: the prepared correction
`G_lambda-G` and its lambda derivatives have smooth kernels on compact
initial observation patches because both source slots have the original
Euclidean time gap. The complete G_lambda retains the vacuum coincidence
singularity of G. Indeed the correction is the source-space pairing of
the two gapped prepared legs with the bounded operator
`(1+sqrt(2)lambda C)^-1`. This gives the claimed prepared-kernel smoothness
without claiming that the vacuum field itself became smooth.

### 10.2 Conditional Fredholm formula without point boundary fields

Let F_Gamma be the sigma algebra generated by the specified linear
retained Gaussian data, possibly defined first by genuine trace smears.
Gaussian Hilbert-space projection gives

```text
m_Gamma=E[O|F_Gamma],       O=m_Gamma+eta,
eta independent of F_Gamma,
Cov(eta)=C_D,              Cov(m_Gamma)=C-C_D,
0<=C_D<=C,                Tr C_D<=B_J.                    (S33)
```

Both m_Gamma and eta are H_J-valued. The positive covariance subtraction
is the precise reason C_D is trace class; it does not rely on a
pointwise scalar field existing on a cut. Conditioning on nonlinear or
additional constrained gravitational variables is not covered by this
Gaussian projection statement.

The continuum source-conditioned identity is consequently

```text
E[exp(-lambda Q_J)|F_Gamma]
 =exp(lambda Cref/sqrt(2)) det_F(1+t C_D)^(-1/2)
       exp[-t <m_Gamma,(1+t C_D)^-1 m_Gamma>_HJ/2],
t=sqrt(2)lambda.                                        (S34)
```

For the finite retained coordinates of S9a, `m_Gamma=R y`; S34 is exactly
that formula. Its first two derivatives are the q_J and v_D of S9c, now
as well-defined Gaussian random variables. This proves the conditional
normalization and its source curvature for the SAME Euclidean source.
It does not identify an unregularized inverse S on arbitrary pointwise
retained coordinates. Such an inverse requires the declared cut space
and its Cameron–Martin form; S34 itself does not require those point
coordinates. Nor does positivity of S33 continue to arbitrary complex
angular orderings by assertion.

### 10.3 A global scalar vector and an explicit bound on Y

The original covariance is
`G_phi(p,p')=sqrt(z z') G_flat,Dirichlet(p,p')`. Reflection in y fixes
both prefactors. Fourier resolution in x and the Dirichlet z sine modes
expresses its cross-reflected form as an integral of positive squares
with factor `exp[-E(|y|+|y'|)]/(2E)`. Thus it is reflection positive on
the original negative-time scalar test algebra. This is the same free
vacuum representation, not a newly chosen thermal state.

The ket source is measurable in that negative-time Gaussian algebra;
its original cap support is `y<=-d`, `d=tanh(.25)/2`. Put
`F_lambda=exp(-lambda Q_ket)`, using the original ket Cref. On every
closed smaller disk `|lambda|<=r<1/(4sqrt(2)B_J)`,

```text
|F_lambda|^2 <= exp[sqrt(2)r(||O_ket||^2+Cref,ket)].
```

The expectation on the right is finite because
`2sqrt(2)r ||C_ket|| < 1/2`. A slightly larger r still inside the
Gaussian moment domain controls every polynomial Q_ket factor from
differentiation. Hence lambda -> F_lambda is a holomorphic Euclidean
L2 vector on that disk. Finite source-space projections and compact
negative-time field smears converge in this L2 norm by the same
exponential domination; they are proof approximants to the unchanged
source, not a different preparation or a new regulator campaign.

The Osterwalder–Schrader quotient map on this negative-time completion
is contractive: its squared norm `E[(Theta F)F]` is nonnegative and at
most `||F||_L2^2` by Cauchy–Schwarz and reflection invariance. It therefore
maps this analytic F_lambda to an analytic free scalar vector Psi_lambda.
For REAL lambda its norm squared is precisely S32 with the full matched
ket-plus-bra source. For complex lambda the bra uses conjugate lambda;
one must not read parent G5 as a holomorphic squared norm equal to
Z_full(lambda) away from the real axis.

There is a concrete normal-functional curvature bound in addition to
existence. Write

```text
Psi_0=Omega,    Psi_1=-[Q_ket]_OS,    Psi_2=[Q_ket^2]_OS,
Y(A)=<Psi_2,A Omega>+<Omega,A Psi_2>
                   +2<Psi_1,A Psi_1>-Tr(C^2)<Omega,A Omega>. (S35)
```

Here Psi_1 and Psi_2 are the first and second UNNORMALIZED vector
derivatives. Original fixed centering gives `Z'_0=0`, and
`Z''_0=Tr(C^2)`, which accounts for the last term. Thus S35 is the
second derivative of the normalized vector state for bounded A. For the
centered real Gaussian squared norm,

```text
E Q_ket^2=Tr(C_ket^2),
E Q_ket^4=12Tr(C_ket^4)+3[Tr(C_ket^2)]^2.
```

Using S31 and the contractive quotient gives

```text
||Psi_1||<=B_J,
||Psi_2||<=sqrt(15) B_J^2,
||Y||_(normal functional) <= (2sqrt(15)+3) B_J^2.          (S36)
```

Restriction to the existing free scalar right von Neumann algebra cannot
increase this functional norm. This is an explicit continuum Y with
the original source, without a right-algebra density matrix or typeI
factor. The finite matched kernel S9d represents the same second source
derivative when its realization converges to this preparation; an
arbitrary old angular/spectral truncation is not thereby certified.

The older [October14 sewing tangent bound, lines 110–129](holographic_bulk_cap_sewing_results_20261014.md)
is reused as established context, not rerun or counted as new evidence.
The present argument concerns the complete fixed-source Gaussian family
and its conditional normalization/second derivative. It does not prove
BKM finiteness away from zero, identify the Euclidean variance Tr(C^2)
with reduced relative entropy, or identify this Gaussian family with the
different primary-excitation/affine state family.

### 10.4 Exact scope of the continuum completion

The parent argument successfully earns the real Euclidean source-space
determinants, the original all-center Woodbury family, and the normal
scalar Y. It does NOT, by itself, earn a metric Hessian in arbitrary
rough directions, metric-loop renormalization, an infinite-wedge trace,
a limit of separately imaginarily shifted kernels, or gravitational
state/edge sewing. S4–S30 retain their stated finite/common-domain metric
and ordered-placement qualifications. No source cutoff is sent to zero;
B_J need not stay bounded in that different limit.

## 11. Verification and input receipt

The derivation is analytic. Five NEW bounded in-memory SymPy identities
passed: S22's open Gaussian generator score, the polarized S23 including
both kinetic transpose signs, S9b's all-center Schur second derivative,
and S9c's first and second logarithmic source derivatives. The generator
check used arbitrary scalar coefficients on both cut faces and a general
two-coordinate symmetric Gaussian; the bank check used a symbolic
two-by-two source covariance with an off-diagonal entry. They test the
new coefficients, not a physical Gaussian/gravity completion. No old
checks, bank data, production integrations or numerical campaigns ran.

Reviewed input SHA256 values:

| Input | SHA256 |
|---|---|
| actual_gaussian_sewing_family_20261025 | `a8b4bc80b4919e93590787b797440ea23636b155b27bd71edc4f052332901114` |
| ordered_source_ward_review_20261025 | `dac583b02184f941f7e977779a77274abe2020d50f44a56551aef22893cbd55f` |
| ordered_geodesic_row_review_20261025 | `1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a` |
| source_vertex_review_20261024 | `dfebd02b870ecf93adecaa7bbadae43897b89cc97b1013c47f1d91cde6c13691` |
| internal_preparation_derivative_20261025 | `320c3c035848cb7257c3b135d68aec73225413c3f6b50a8065bbe424a87687a6` |
| original_modular_assignment_review_20261025 | `0df3a2bea9c40c6c9068642424ff51eb4d13704e11b2978559fa9a44a594de3e` |

Only this review file was written. The parent candidate and all earlier
reviews remain unchanged by this sidecar.
