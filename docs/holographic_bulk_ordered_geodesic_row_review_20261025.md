# Ordered geodesic rows for the original finite angular source

2026-10-25. Interval 6 bounded sidecar. Only this file is owned. No numerical
campaign, agents, change of source, or physical-cut claim. The exact core
(G1)–(G3) was saved provisionally before completing the checks below.

**Result.** The missing direct row has a finite three-insertion transfer
representation with one metric insertion on the original radial path and
two scalar endpoints. There are three allowed strict angular orders for
each row on each cap. Equations (G1)–(G9)
give the actual kernels and slot derivatives; (G10)–(G13) retain coordinate
transport, ordering contacts, centering and the action-source sign. This
constructs the direct geodesic row, not the interaction derivative of the
propagator or a physical gravitational cut.

## 1. Fixed labels and the explicit row

Keep the declared boundary-anchored geodesic operator, fixed leading metric,
original radial weight, capped heat functions and fixed reference. With
`N=sqrt(2pi)`, `tau_w=-w'`, and original Poincare labels `p=(r,X)` define

```text
dmu_c(p)=N tau_w(r) f_c(X) dr d2X/sqrt(r),
O_c=integral dmu_c(p) phi(p),
Q_c=(O_c^2-C0_cc)/sqrt(2).
```

These are exactly the [interior-normal definition and variation, lines 5–35](holographic_bulk_interior_normal_results_20261015.md)
and [original angular density, lines 30–51](holographic_bulk_modular_source_kernel_20261025.md).
For the local metric derivative, `dmu_c` is fixed in its declared labels;
its inverse-embedding transport is already the following row. Put
`p_0=(s,X)`, `0<s<r`. Substituting `H_ab=s^2 h_ab` in the declared xi gives

```text
delta O_c[h]=-integral dmu_c(p) integral_0^r ds {
  (r s/2) h_zz(p0) partial_r phi(p)
 +s^2 h_zi(p0) partial_i phi(p)
 -s(r^2-s^2)/4 [partial_i h_zz](p0) partial_i phi(p) } .       (G1)
```

Sum `i=x,y`. This is a coordinate-density formula: `h_zi` occurs once,
not twice. In an invariant symmetric tensor contraction its coefficient
must be split equally between `zi` and `iz`. Fixed `C0_cc` has zero row
derivative. The original lower endpoint is Dirichlet and `w(R)=0`; it is
not legitimate to justify (G1) by setting `w(0)=0`. No radial support is
replaced by a boundary endpoint or a constant-angle path.

## 2. Ordered three-slot realization

Let `beta=2pi`, `H0` be the common finite regulated free angular generator,
and `rho0=exp(-beta H0)/Z`. Its metric realization remains the parent's
separate cut/state construction; the identities here are finite ordered
algebra whenever that common realization is supplied. For three insertions
`B0,B1,B2` at their actual angles, in a domain
`theta_pi1>theta_pi2>theta_pi3`, define

```text
T3[pi]=Z^-1 exp[-(beta-theta_pi1)H0] B_pi1
 exp[-(theta_pi1-theta_pi2)H0] B_pi2
 exp[-(theta_pi2-theta_pi3)H0] B_pi3 exp[-theta_pi3 H0].       (G2)
```

Here slot 0 is the metric at `p0=(s,X_j)`, slot j is the varied scalar at
`p_j=(r_j,X_j)`, and the other slot is its original second scalar endpoint.
Every propagation length in this expression is nonnegative. Sum the six
permutation domains with the inherited equal-angle prescription.

Write `T3_ab(p0;p1,p2)` for this ordered transfer with a Poincare covariant
metric component in slot 0 and scalar fields in slots 1 and 2. Crucially,
all three points are independent when a slot derivative is taken. Only
afterwards impose `p0=(s,X_j)`. The complete direct row insertion is

```text
A_c,row=-1/sqrt(2) integral dmu_c(p1)dmu_c(p2) sum_(j=1,2)
 integral_0^r_j ds {
  r_j s/2  partial_z_j T3_zz
 +s^2 sum_i partial_i_j T3_zi
 -s(r_j^2-s^2)/4 sum_i partial_i_0 partial_i_j T3_zz
 }|_(p0=(s,X_j)) .                                        (G3)
```

In (G3), derivatives of the ordered transfer mean the inherited functional
(`T*`) derivative, including any equal-angle commutators. Below we distinguish
this from replacing a differentiated slot by its ordinary operator derivative.
The formula includes BOTH rows of the SAME Q_c. Integrate only afterwards
against the original `dc J(c)` and its original reflected cap. It introduces
neither independent endpoint source labels nor a new bilocal deformation.

For a prescribed classical metric direction, replace slot 0 by its c-number
value in the two-scalar transfer. The operator-valued three-slot expression
is its ordered promotion before contracting a dynamical metric, not a new
variation of the scalar action. The bulk Duhamel vertices in the
[internal preparation note, lines 16–53 and 109–153](holographic_bulk_internal_preparation_derivative_20261025.md)
are separate and must not be added a second time to a completed derivative.

## 3. The unchanged finite source, including its actual gap

For clarity this is the original occupied-bank source, not a new profile.
Use `a=tan(pi/8)`, `ell=.16`, `epsilon=.04`, `R=.4`, and

```text
w(r)=exp(-r/epsilon) c_R(r)/(epsilon Z_w),  integral_0^R w dr=1,
c_R=1                               (0<=r<=R/2),
c_R=1-10t^3+15t^4-6t^5, t=2r/R-1    (R/2<r<R),
c_R=0                               (r>=R),
f_c^-(x,y)=chi_-(y) exp[-((x-c_x)^2+(y-c_y)^2)/(2ell^2)]/(2pi ell^2),
chi_-(y)=0                          (y>=-g0/2),
chi_-(y)=1                          (y<=-g0),
chi_-(y)=logistic(1/(1-t)-1/t),
          t=(-y-g0/2)/(g0/2)         (-g0<y<-g0/2),
g0=tanh(.25),
f_c^+(x,y)=f_(reflected c)^-(x,-y).                         (G4)
```

The exact profile is recorded in the [occupied-bank review, lines 34–52](holographic_bulk_occupied_bank_numerics_review_20261025.md),
[CollarWeight, lines 14–39](../scripts/holographic_bulk_collar_smear_transport.py),
and [cap_filter, lines 27–33](../scripts/holographic_bulk_heat_preparation.py).
The finite endpoint gap is **g0/2**, whereas the original source-center
gap is g0. In a bound using an endpoint gap d, set `d=g0/2` here.

The center measure is also fixed. To make `dc J(c)` unambiguous, its ket
version can be left in the original compact cylinder parameters:

```text
0<v<2, 0<varphi<2pi,
zeta=exp(-v-.5+i varphi),
c_x+i c_y=i(zeta-1)/(zeta+1), Omega=2|zeta|/|1+zeta|^2,
dJ_-(c)=Omega^3 exp[-v-1/v-1/(2-v)] dv dvarphi/(2pi).
```

Add its reflected bra once. This is the [actual measure, lines 27–46](holographic_bulk_mean_quadrature_review_20261024.md).
There is no independent center for the two factors in (G3), and no
extra reflected-cap, primary-weight or center-Jacobian factor in `dmu_c`.
The original scalar mass remains `m^2=-3/4`, with the selected normalizable
Dirichlet endpoint. The source's finite R is not a reflecting bulk wall;
see the [scalar domain, lines 14–30](holographic_bulk_scalar_spectral_review_20261024.md).

## 4. Actual angular path and the three allowed orderings

Use rho for the Rindler radial coordinate to distinguish it from the
original geodesic label r. At any Poincare point p=(z,x,y), set

```text
C=a^2+x^2+y^2+z^2, L=sqrt(C^2-4a^2 x^2),
A=a^2-x^2-y^2-z^2, B=2ay, D_theta=A^2+B^2,
rho=L/(2az),
u=(1/2)log[(C+2ax)/(C-2ax)],
theta=arg(A+iB) mod 2pi.                                   (G5)
```

These invert the [saved chart, lines 10–28](holographic_bulk_modular_source_kernel_20261025.md).
For row j the metric point is **q0(s)=q(s,x_j,y_j)**, not a Rindler radial
line at fixed theta or u. Its angle obeys

```text
d theta0(s)/ds=4a y_j s/[(a^2-x_j^2-y_j^2-s^2)^2+4a^2 y_j^2].
```

Consequently, for `0<s<r_j` it has the following strict orders. In the
table k denotes the other scalar endpoint; each word lists the insertions
from latest angle to earliest angle, exactly as in (G2).

| Cap of c | Fixed relation | Allowed words and their domains |
|---|---|---|
| Ket, y_j<0 | theta0>theta_j | `0 j k` if theta0>theta_j>theta_k; `0 k j` if theta0>theta_k>theta_j; `k 0 j` if theta_k>theta0>theta_j |
| Bra, y_j>0 | theta_j>theta0 | `j 0 k` if theta_j>theta0>theta_k; `j k 0` if theta_j>theta_k>theta0; `k j 0` if theta_k>theta_j>theta0 |

Thus an implementation may use `sum_pi 1_(D_pi) T3[pi]` in (G3) with
exactly these domains for each row. Equal-angle boundaries keep the
prescription of section 6, rather than being assigned an arbitrary half.
At most one interior radial crossing with the other endpoint exists. If
it exists it is at

```text
s_*^2=a^2-x_j^2-y_j^2-2a y_j cot(theta_k),
0<s_*^2<r_j^2,
theta_k lies between theta0(0) and theta_j.                 (G6)
```

The last condition uses the same cap branch of the angle. It prevents a
false root from cot's pi periodicity. There is no interior crossing with
the varied endpoint itself; that coincidence is the integration endpoint
s=r_j. Both scalar endpoints and the whole metric path stay on the same
Poincare cap y-sign, although their angular order can interlace.

All three angles are separated from the zero/2pi cut by at least
`theta_gap=2 atan[(g0/2)/a]`. The three insertions do **not** have a uniform
mutual angular separation: s can approach r_j and theta_k can equal either
angle. The source does not remove these contact domains. The path reaches
towards z=0 even if a scalar endpoint is away from it; the geodesic integral
has its original boundary condition, not a new cutoff anchor.

## 5. Explicit slot derivatives and finite matrix elements

Let `E_mu^A=partial q^A/partial p^mu`, with `A=(rho,u,theta)`. The necessary
coefficients, evaluated at the point of the slot being differentiated, are

```text
E_z^rho=C/(aL)-rho/z,      E_x^rho=x(C-2a^2)/(azL),
E_y^rho=y C/(azL),
E_z^u=-4axz/L^2,          E_x^u=2a(C-2x^2)/L^2,
E_y^u=-4axy/L^2,
E_z^theta=4ayz/D_theta,   E_x^theta=4axy/D_theta,
E_y^theta=2a(a^2-x^2+y^2-z^2)/D_theta.                      (G7)
```

For an open ordering domain, the scalar derivative in (G3) is the slot
replacement

```text
Phi(Y_j) -> D_mu Phi(Y_j)
 :=E_mu^rho partial_rho Phi+E_mu^u partial_u Phi
                                +E_mu^theta [H0,Phi],
Y_j=(rho_j,u_j).
```

The plus commutator sign follows from `Phi_E(theta)=exp(theta H0)Phi
exp(-theta H0)`. It can also be read directly by differentiating the two
adjacent transfer factors: `H0 Phi-Phi H0`, not its negative.

The metric slot must include the tensor Jacobian. If `mathfrak h_AB(Y)`
are angular-coordinate covariant components on the reference angular
slice, the insertion to use at p0 is

```text
B0_ab(p0)=E_a^A(p0) E_b^B(p0) mathfrak h_AB(Y0).
```

Its Euclidean evolution is supplied by (G2). In particular the metric
gradient in (G3) means

```text
D_i B0_zz = partial_i(E_z^A E_z^B) mathfrak h_AB
 +E_z^A E_z^B {E_i^rho partial_rho mathfrak h_AB
              +E_i^u partial_u mathfrak h_AB
              +E_i^theta [H0,mathfrak h_AB]}.              (G8)
```

Treating h_zz as an angular scalar drops the first term. No spacetime
connection is added to (G8): the original xi formula uses the Poincare
coordinate derivative of the Poincare component. Equation (G8) is exactly
its coordinate transformation. Likewise `partial_i_j` never differentiates
the metric slot, the common f_c, or the coefficients `r_j s/2` and
`s(r_j^2-s^2)/4`. Taking a derivative after setting X0=X_j would incorrectly
do so. On each strict domain the double derivative in (G3) is the two
independent replacements `(B0_zz,Phi_j)->(D_i B0_zz,D_i Phi_j)`.

For completeness the three-slot matrix element itself is

```text
(T3[pi])_IJ=Z^-1 sum_(K,L) (B_pi1)_IK (B_pi2)_KL (B_pi3)_LJ
 exp[-(beta-theta_pi1)h_I-(theta_pi1-theta_pi2)h_K
     -(theta_pi2-theta_pi3)h_L-theta_pi3 h_J],               (G9)
```

where `H0|I>=h_I|I>`. Replacing a differentiated scalar or metric slot by
its commutator multiplies that slot's matrix element by the corresponding
energy difference; its spatial and tensor-coefficient derivatives are
those of (G7)–(G8). Equations (G3), (G6), (G8), (G9), together with the
fixed source (G4), are a finite contour expression with the actual kernels.
They do not leave an unspecified endpoint matrix called A1 or ell'.

## 6. Transport and equal-angle terms, before taking any limit

### 6.1 Fixed label versus transported density

At fixed original geodesic label, the physical endpoint moves by
`delta p=-xi`; hence `delta q^A=-xi^A`, with `xi^A=E_mu^A xi^mu`.
This is precisely the angular derivative and the two spatial derivatives
already present in (G1), (G7). If instead one changes integration variables
to the displaced point, the same endpoint density transforms as

```text
delta[mu_c(p) d3p]=partial_mu(mu_c xi^mu) d3p,
delta[nu_c(q) d3q]=partial_A(nu_c xi^A) d3q,
nu_c(q)=rho s_c(q),  s_c=N z^(5/2) tau_w(z) f_c(x,y).        (G10)
```

After integration by parts this gives `-integral mu_c xi.grad phi` again,
with the original endpoint/face prescription. For example, where the
profiles are differentiable,

```text
partial_x f_c=-(x-c_x) f_c/ell^2,
partial_y f_c=chi_-'(y) H_ell(X-c)-(y-c_y) f_c/ell^2,
partial_r[tau_w(r)/sqrt(r)]
             =tau_w'(r)/sqrt(r)-tau_w(r)/(2 r^(3/2)).
```

These heat/cap/radial terms appear if (G10) is used. They are **coordinate
transport**, not an additional variation of the declared heat operator,
cap, w or boundary metric. Do not add them to the fixed-label expression
(G3). Do not insert a separate `delta sqrt(g)` into `dmu_c` either. A
variation of the boundary representative or heat time is a different
derivative, not requested here. The normalizable lower endpoint and upper
weight conditions used in the original [row derivation, lines 18–35](holographic_bulk_interior_normal_results_20261015.md)
remain necessary for the integration by parts; arbitrary rough metric
directions are not thereby admitted.

### 6.2 Explicit ordering contacts

The precise differentiation rule is local on the angular circle away
from its zero join. For three independent slots, define `T3(B0,B1,B2)`
by summing (G2) over domains. A derivative in slot m is

```text
partial_(p_m^mu) T3
 =T3(...,D_mu B_m,...)+C_m^mu,
C_m^mu=E_(m),mu^theta sum_(n != m) delta(theta_m-theta_n)
                T2([B_m,B_n],B_remaining).                (G11)
```

At equality the commutator is inserted at the common angle, with the
remaining insertion placed by its own angle. The order in the commutator
is `[B_m,B_n]`. This follows by differentiating
`Theta(theta_m-theta_n) B_m B_n+Theta(theta_n-theta_m) B_n B_m`.
Tensor-coefficient derivatives still belong to D_mu. No additional i
is present in this Euclidean ordering contact.

This also supplies the full double-derivative rule required by the last
term of (G3), rather than silently dropping coincident paths:

```text
partial_i_0 partial_i_j T3
 =T3(D_i B0,D_i Bj,Bk)
  +C_0^i[B0,D_i Bj,Bk]+partial_i_0 C_j^i[B0,Bj,Bk].         (G12)
```

In the last term the derivative acts on the delta, commutator and
remaining transfer, with all slots still independent. In particular
`partial_i_0 delta(theta_j-theta0)=-E_(0),i^theta
delta'(theta_j-theta0)`. Apply (G11) to the remaining two-slot transfer
when its angle meets the third slot. Thus (G12) retains derivative-delta
and coincident-three-slot terms if the actual cut algebra makes them
nonzero. Their radial endpoint integrals are understood with the inherited
one-sided prescription. The zero of `r_j^2-s^2` at s=r_j alone does not
license deleting a derivative-delta contribution.

For a free **tensor-product** metric/scalar realization preserving
equal-angle scalar configuration commutativity, all contacts in (G3)
vanish: `[h,phi]=[partial h,phi]=[h,partial phi]=0`, and
`[Phi(Y1),Phi(Y2)]=0` at equal angle. Then C_j=0 identically and
`C_0[B0,D_i Bj,Bk]=0`, so (G12) reduces to the strict-domain replacements
of section 5. This statement does not require `[partial_theta phi,phi]=0`:
no second scalar-slot derivative is taken here. It also does not discard
the original normal covariance contact, which the tau_w representation
and fixed C0 already retain.

A finite projection which fails to preserve these commutators must keep
its actual matrix contacts. A constrained gravitational Dirac algebra or
edge-coupled cut can give nonzero metric/scalar contacts; then (G11)–(G12),
with that algebra, are required. We have not derived those brackets here.
The source's functional derivative is fixed; its reduction to a particular
physical operator algebra is the separate cut/gluing question. No
homogeneous-mode or microcausal-cutoff assumption removes it.

## 7. Original action sign, centering and modular placement

Hold the reference transfer/state fixed when taking the **row part** of
the metric derivative. The resolvent/cosh rewriting below assumes a
faithful finite reference state on the supplied cut. The fixed-contour
functional row does not itself establish a physical thermal trace for
the harmonic metric inverse, whose Euclidean conformal form is indefinite.
Define

```text
A_J,row=integral dJ(c) A_c,row,
X_J,row=A_J,row-rho0 Tr A_J,row,
(partial_g partial_lambda rho_R)_row=-X_J,row,
(partial_g delta K_R)_row=L_rho0[X_J,row],
L_rho0[X]=integral_0^infinity dt (rho0+t)^-1 X (rho0+t)^-1
 =integral_R dlambda [4cosh^2(lambda/2)]^-1
    alpha_lambda(rho0^-1/2 X rho0^-1/2),
alpha_lambda(B)=exp(i lambda H0) B exp(-i lambda H0).        (G13)
```

These signs follow from the original action `I_E+lambda integral J Q`,
not from an extra interaction half vertex. They agree with the [source
dictionary, lines 49–73](holographic_bulk_modular_source_results_20261009.md)
and the [accepted transfer tangent, lines 203–247](holographic_bulk_original_modular_assignment_review_20261025.md).
Equations (G1) and (G3) already have the geometric minus from the inverse
embedding, and (G13) has the distinct action-source minus. There is no
extra kappa, 1/2, or identical-scalar factor to fit.

For a dynamical metric promotion the trace and resolvent in (G13) refer
to the same supplied regulated cut realization. A centered free metric
can make a full trace of the linear row zero; it does not make its mixed
metric contraction zero. At fixed classical h its scalar trace is in
general nonzero. Fixed `C0_cc` never becomes `C_g(c,c)`. A term
`-C0_cc delta rho0` in the **full** background derivative belongs to the
reference-state/action variation, not to `delta C0` or this row-only
derivative. Similarly `delta L_rho0` and the bulk preparation Duhamel
derivative belong to the full calculation and are not claimed by (G13).

In particular do not normalize the scalar conditional problem separately
and then drop its h-dependent normalization before integrating the metric.
Its row mean (G14) is the preparation vertex that connects to an external
metric. Full-cut centering subtracts a full trace, not a metric-dependent
replacement for the fixed scalar reference C0.

All imaginary placements remain explicit. For each strict-domain term
in (G2),

```text
rho0^-1/2 T3[pi] rho0^-1/2
 =B_pi1,E(theta_pi1-pi) B_pi2,E(theta_pi2-pi)
                                      B_pi3,E(theta_pi3-pi).
```

Real modular flow adds the SAME `i lambda` to all three arguments,
including the path metric at theta0(s). It does not place that metric
at theta_j, move it onto the real fold, or erase either relative angle.
Here `B_E(t)=exp(t H0) B exp(-t H0)` evolves the insertion; the source,
path coefficients and tensor Jacobians in B remain evaluated at their
original real Euclidean labels. In particular no cap mask or heat
function is evaluated at a complex coordinate. For the metric this is
the angular tensor-component evolution with the original pullback
Jacobians, not a scalar transformation law for a Poincare component.

One may retain the original two-scalar midpoint `m=(theta1+theta2)/2` as
a finite-algebra bookkeeping choice. If `P3_m` denotes the same ordered
three-slot product with arguments `theta_l-m`, then

```text
L_rho0[T3[pi]]=-integral_R dlambda W_m(lambda) alpha_lambda(P3_m),
W_m(lambda)=1/[4sinh^2((lambda+i m)/2)].
```

Centering adds its identity term. This finite identity uses the same
Fourier multiplier as the [accepted two-angle form, lines 260–301](holographic_bulk_original_modular_assignment_review_20261025.md);
the third insertion need not lie between the two scalar angles. If a
slot derivative is applied **after** this rewrite, it differentiates
the midpoint window and all three relative arguments. For a scalar-angle
derivative away from a crossing, `partial_theta_j m=1/2`, including a
`-1/2` shift of the metric's relative argument. The identity

```text
integral dlambda (partial_m W_m) alpha_lambda(P)
            =integral dlambda W_m alpha_lambda([H0,P])
```

follows from `partial_m W_hat_m(omega)=omega W_hat_m(omega)` and makes
these common-shift terms cancel exactly. Equivalently use (G3) first and
only then conjugate/flow it. Adding a separate midpoint shift to that
already differentiated expression counts the coordinate transport twice.
At a crossing include (G11); do not differentiate only a chosen word.

## 8. Check against the known preparation vertex and the remaining boundary

Replacing the metric slot by a smooth classical h and closing the scalar
trace is a check with a previously derived quantity. Write
`L_c(p)=<phi(p) O_c>_0`. Equations (G1)–(G3) then give

```text
Tr_scalar A_c,row[h]
 =-sqrt(2) integral dmu_c(p) xi^mu[h](p) partial_mu L_c(p)
 =-<P_cc,h>/2.                                             (G14)
```

The last equality is the explicit source-vertex identity in the
[source review, lines 84–154](holographic_bulk_source_vertex_review_20261024.md),
obtained by swapping the same radial triangular integrals. Its sign and
mixed-index normalization agree with (G1). Together with the bulk scalar
action derivative it gives `K_full=K_bulk-P_cc=-T_cc`, already present
in the full Euclidean cap response. Equation (G14) is a check, not
permission to replace the ordered matrix (G3) by its Euclidean trace.
It also forbids adding this row once more to a full cap vertex which
already contains P.

The actual advance is an explicit source-row input to the ordered
functional derivative: original source integrals, radial coefficients,
angular domain splits, tensor Jacobians, and contact rules are fixed.
No new bilocal source, crossed topology, normal-ordering subtraction or
free dressing parameter was introduced. The scalar interaction derivative
and internal Euclidean Duhamel terms remain those in the parent's
[preparation note, lines 29–53 and 109–153](holographic_bulk_internal_preparation_derivative_20261025.md).

Two limitations remain material. First, a common gravitational cut
realization must supply the metric insertions, cut algebra and any
constraints/edge brackets in (G11)–(G13). The row formula alone cannot
choose them or identify a physical mixed Wightman leg. Second, keep the
common angular/spectral regulator through the triple transfer, original
endpoint and path integrals, normalization, and modular integral.
Equation (G9) has nonnegative transfer lengths but some lengths approach
zero, and derivatives introduce energy factors. It is not a convergence
proof for separate displaced complex-time products. The [accepted domain
qualification, lines 583–622](holographic_bulk_original_modular_assignment_review_20261025.md)
applies here as well; a common i0 or smooth spatial source does not replace
such a proof. In particular none of this moves an imaginary preparation
row into the selected real E/L fold or asserts a physical cut cancellation.

## 9. Bounded verification

Twenty exact in-memory symbolic checks passed: the nine entries of (G7)
as derivatives of (G5); the identity
`L^2-4a^2 z^2=D_theta`; all six independent components of the pullback
of `diag(1/(rho^2-1),rho^2,rho^2-1)` to `delta_mu_nu/z^2`; the two
three-word permutation sets; the three-slot transfer's commutator sign;
and `partial_m W_hat=omega W_hat`. No numerical campaign, data artifact,
script file, agent, or interval-5 edit was made.

The source coefficient and symmetric mixed-index normalization were
checked by the analytic reduction (G14), not by fitting a response.
Reflection sends every theta to `2pi-theta` and reverses each ordered
word. The corresponding tensor pullback changes the sign of components
with one y index, including h_zy, and of a y derivative. These signs must
accompany the reflected bra; a componentwise real projection or an extra
factor two would change the source. No further tensor Wick-rotation rule
or physical gravitational adjoint is inferred without the parent's
matched cut/state realization.
