# Causal assembly and the actual horizon test

26 October2026. Parent calculation, pending the bounded action and domain
challenges. This extends the original compact fold without replacing its
source, its two endpoint angles or its full minimal stress. It does not
identify the assembled matter vertex with the selected published E/L graph.

## 1. Sum the signs before taking spatial estimates

Use the conventions of [FA1--8](holographic_bulk_compact_fold_action_review_20261026.md).
Let beta=2pi, alpha=theta_>-theta_<=2d, and define optical waves

```text
C(r;Q)=i sin(r h) Q/h,
G_d(r;Q)=[(1+n_h) exp((-2d+ir)h)
                         +n_h exp((2d-ir)h)] Q/(2h).
                                                        (CG1)
```

The Bose leg is its already established local kernel limit at zero
frequency; CG1 does not assert a global h^-2 domain. In the first FA8
term sum epsilon, and in the second sum eta. The remaining sign sums
are respectively G_d(r) and G_d(-r). Thus ONE ordered Wick assignment is

```text
-i/(2sqrt(2)) int ds int_0^s dt {
 W_theta_>(s) V_H(t)(C(s-t;Q_A),G_d(s-t;Q_B))
+W_theta_<(s) V_H(t)(G_d(t-s;Q_A),C(s-t;Q_B)) }.
                                                        (CG2)
```

V uses phi=N^-1/2 u on every optical argument. Its vertex time jet is
ALWAYS -partial_r with r=s-t, also when the displayed function is G_d(-r).
The other Wick assignment remains to be added once. The b-cap halfvertex
and entropy outer sign remain outside CG2, as in FA8. There is no new
choice of mean time, metric time, source normalization or endpoint row.

Let C_src be the common compact closed optical support of the original Q
from OS, including its possible contact with v=0. Finite propagation for
the Dirichlet shifted wave equation gives

```text
supp C(r;Q) and its weak first jets subset (C_src)_[|r|],
||C(r;Q)||_2 <= |r| ||Q||_2,
||h C(r;Q)||_2 <= ||Q||_2,
||grad_opt C(r;Q)||_2^2
                  =||h C(r;Q)||_2^2+||C(r;Q)||_2^2/4.    (CG3)
```

Here (C_src)_[R] is the closed optical R-neighborhood. Odd reflection
implements Dirichlet propagation; reflected-source distances cannot
beat the direct half-plane distance. The bounded potential -1/4 changes
energy estimates but not propagation speed. At r=0 the time jet is
-iQ, so support remains valid even if the value itself vanishes. An
individual spectral band is NOT spatially supported there: use CG3 only
after the compact-test spectral limits, not on projected source rows.

## 2. A concrete global norm to challenge

Write the static orthonormal metric components as H_hat. The lapse factors
in the minimal action can be collected exactly: its derivative forms use

```text
D_v u=partial_v u+(coth v)u/2,
D_u u=(cosh v)^-1 partial_u u,
D_t u=-partial_r u,
mass term m^2 N^2 u_A u_B,  N=csch v, m^2=-3/4.          (CG4)
```

The common volume is dmu_opt and the remaining tensor coefficients are
H_hat, with the original Lorentz signs. Dirichlet Hardy bounds control
the 1/v factors near v=0. No conformal improvement of the stress is made.

If the global scalar challenge proves a uniform stress bound with a
polynomial P(R)>=1 multiplying the two original row norms, a sufficient
metric norm is

```text
N_P[H]=sum_(sigma=+/-) int_0^infinity dt int_0^infinity dr
 w_g(t+r) P(r) ||H_hat(sigma t)||_Linf((C_src)_[r]),
w_g(s)=1/[4(sinh(s/2)^2+sin(theta_g/2)^2)].              (CG5)
```

The signed fold still has its orientation and complex W in CG2. CG5 is
only an absolute majorant. Same-c angular domination remains exactly
CF2, with factor at most 2pi I_c before the center measure. This paragraph
is conditional until the domain review fixes P and its cutoff scope.
Even a proof of CG5 is not yet proof that the actual cap has this norm.

## 3. Exact metric boost in the original wedge

Use Poincare coordinates (T,x,z), and static wedge coordinates (t,v,u):

```text
D=cosh(v)cosh(u)+cosh(t),
(T,x,z)=a (sinh(t),cosh(v)sinh(u),sinh(v))/D.
                                                        (CG6)
```

The static orthonormal vectors are sinh(v)partial_t,
sinh(v)partial_v,tanh(v)partial_u. Relative to the Poincare frame
z(partial_T,partial_x,partial_z), their component matrix Lambda has
rows (T,x,z), columns (t,v,u):

```text
Lambda=1/D *
 [ 1+cosh(t)cosh(u)cosh(v), -sinh(t)sinh(v)cosh(u), -sinh(t)sinh(u);
  -sinh(t)sinh(u)cosh(v), sinh(u)sinh(v)cosh(t), cosh(t)cosh(u)+cosh(v);
  -sinh(t)sinh(v), cosh(t)cosh(v)+cosh(u), -sinh(u)sinh(v) ].
                                                        (CG7)
```

This follows by differentiating CG6 and dividing by z; it includes the
Lorentzian spatial signs. Lambda^T eta Lambda=diag(-1,1,1). A Poincare
frame tensor M transforms as H_hat=Lambda^T M Lambda. Both tensor indices
must be transformed; a scalar norm cannot replace this operation.

On u=0,t=v -> infinity the point tends to (a/2,0,a/2), a regular point
on the future wedge horizon. Nonetheless Lambda_00~exp(v)/4 and
Lambda_01~-exp(v)/4. For a smooth tensor with only M_TT=1 near this point,

```text
H_hat_tt ~ exp(2v)/16,
H_hat_tt-2H_hat_tv+H_hat_vv ~ exp(2v)/4.                (CG8)
```

Take M compactly supported in a small regular Poincare spacetime box
around that point and constant in a smaller box. For all large t, the
point (v=t,u=0) is in (C_src)_[r] whenever r is in [t+c,t+c+1], for
some fixed sufficiently large c. CG8 and w_g(t+r)~exp(-t-r) give a
positive constant lower bound on the integrand of N_P on this strip.
Therefore N_P[H]=infinity for EVERY P>=1. This is an explicit smooth
physical tensor counterexample to automatic admissibility in CG5.
It is not the actual b-cap and is not asserted to obey its field equation.

The actual cap is the homogeneous continuation of the original recombined
Cauchy data, not the sourced mean metric substituted in its place. Its
existing Y2 bound supplies no vanishing future-horizon null trace.
If that actual trace is nonzero on an open patch, the same local argument
obstructs this absolute criterion. Its value has not been computed here.
Failure of a sufficient norm is NOT a proof that the signed response
diverges, requires a new counterterm, or contradicts the published result.

## 4. Identify the component that a sharper calculation must retain

For fixed q_a=exp(t-v)>0 as v tends to infinity, put C_u=cosh(u),
S_u=sinh(u), and define the future-horizon point and a Poincare null vector

```text
Y_+(q_a,u)=a(q_a,S_u,1)/(C_u+q_a),
k(u)=(C_u,-S_u,-1),       eta(k,k)=0.
H_hat_tt-2H_hat_tv+H_hat_vv
 ~ exp(2t) M(Y_+)[k,k]/(C_u+q_a)^2.                    (CG9)
```

This is a local geometric asymptotic, uniform for q_a and u in compact
sets with q_a>0, if M is continuous on that horizon patch. It does not
assume horizon regularity of the actual cap from initial Sobolev data.

The corresponding candidate scalar calculation is also precise but
CONDITIONAL. Suppose the two physical contracted scalar fields in a
term have first-jet radiation limits f(q_c,u),g(q_c,u), where
q_c=exp(r-v)>0. Then J_t phi=J_v phi -> -q_c partial_qc f
for their leading equal-null jets. The other derivatives and the mass
term are lower in this scaling. Since N^3 cosh(v) sinh(v)^2=coth(v),
the leading action density times W has the following limit after the
change from (t,r,v) to (q_a,q_c,v):

```text
W_theta(t+r) V-density dt dr dv du
 -> exp(-i theta) [M(Y_+)[k,k]/(C_u+q_a)^2]
       (partial_qc f)(partial_qc g) dq_a dq_c dv du.     (CG10)
```

The Jacobian dt dr=dq_a dq_c/(q_a q_c), the two scalar derivatives,
the boost and exp(-t-r) cancel to give exactly the coefficient shown.
For CG2 retain the TWO separate phases exp(-i theta_>) and
exp(-i theta_<), their actual C/G profiles, both Wick assignments, and
the original angular square. Existence of these scalar limits, their
integrability, cancellation between terms and the negative-s branch
have NOT been established by CG10. In particular it is NOT a calculated
nonzero logarithmic divergence. It specifies the horizon functional
whose treatment an honest global extension must resolve.

## 5. Relation to the physical target

The primary [Bhattacharya--Parrikar v2](https://arxiv.org/abs/2512.11754v2),
equations4.57--4.65, retains null-horizon distributions from boosted metric
components even where pointwise correlator decay suggests zero. That is
consistent with the warning in CG8; CG10 is not yet their horizon term.
Their selected graph, excess-angle continuation and source differ from
an arbitrary replacement by our assembled two-angle matter vertex.

The next physical question is now the SIGNED horizon functional with the
original endpoints and metric source rows, followed by its conversion
to the common EH/GHY/RT current and the actual state dictionary. The
older scalar stationarity identity M1--M8 does not close this metric
matching by itself. No full E/L value, Res_EL, entropy correction,
external peer review or new physics follows from this interval.
