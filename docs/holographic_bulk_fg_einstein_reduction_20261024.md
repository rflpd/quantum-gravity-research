**Independent full FG Einstein reduction, 2026-10-24.**

The spatial equations in three bulk dimensions admit an exact radial
integration of the spatial stress. Conservation plus appropriate endpoint
conditions can make this a solution of **all six** Einstein equations.
This does not by itself select the original fixed-boundary physical
response. In particular, `tail_metric` returns the conformally rescaled
spatial tensor **H_ij**, not the covariant metric perturbation h_ij. Its
decay at the upper radial end does not impose H_ij(0,x)=0.

This document derives the component equations and boundary constraints,
checks the existing radial construction, and supplies an exact point-source
control. Only this file is written. Checks were symbolic calculations in
memory; no numerical grids, production runs, regulator refinement, external
search, or goal change were performed. Hilbert-domain and admissible-gauge
identification are left to the separate reviews.

Take radius-one Euclidean H3 and covariant source components:

```text
g_ab dx^a dx^b = z^-2 (dz^2 + dx^2 + dy^2),   Ric_ab = -2 g_ab,
E_ab[h] = delta(G_ab - g_ab),                 E_ab[h] = kappa T_ab,
kappa = 8 pi G,
h_zz = h_zi = 0,                             h_ij = z^-2 H_ij.
```

Indices i,j run over x,y and are contracted with delta_ij when acting on
H. A prime denotes partial_z at **fixed x,y**, not differentiation along
a ray x=z*w. All E_ab and T_ab below are covariant coordinate components;
there is no implicit factor of z^2 on their right-hand sides. Define

```text
tau = H_xx + H_yy,
Delta = partial_x^2 + partial_y^2,
D[H] = partial_i partial_j H_ij - Delta tau,
L = partial_z^2 - z^-1 partial_z,
M_i[H] = partial_j H_ij - partial_i tr H,     D[H] = partial_i M_i[H].
```

To derive the equations, write the perturbed metric as z^-2 times
dz^2+(delta_ij+H_ij)dx^i dx^j. The linearized Ricci tensor and scalar are

```text
delta R_zz = -tau''/2 + tau'/(2z),
delta R_zi = (partial_j H'_ij - partial_i tau')/2,
delta R_ij = R2lin_ij[H] - H''_ij/2 + H'_ij/(2z)
             + delta_ij tau'/(2z) - 2 H_ij/z^2,
delta R = z^2 (D[H] - tau'' + 2 tau'/z),

R2lin_ij[H] = (partial_k partial_i H_kj + partial_k partial_j H_ki
              - Delta H_ij - partial_i partial_j tau)/2.
```

Here delta R includes variation of the inverse metric. Because the
background scalar curvature is -6,
E_ab=delta R_ab-g_ab delta R/2+2h_ab. In two spatial dimensions the
identity R2lin_ij=delta_ij D[H]/2 cancels every tangential derivative in
E_ij. The resulting complete system is

```text
E_zz = -(tau'/z + D[H])/2,
E_zi = (partial_j H'_ij - partial_i tau')/2,
E_ij = (delta_ij L tau - L H_ij)/2.
```

In explicit components, including every sign and factor,

```text
E_zz = (partial_x^2 H_yy + partial_y^2 H_xx
        - 2 partial_x partial_y H_xy - (H'_xx+H'_yy)/z)/2,
E_zx = (partial_y H'_xy - partial_x H'_yy)/2,
E_zy = (partial_x H'_xy - partial_y H'_xx)/2,
E_xx = (H''_yy - H'_yy/z)/2,
E_xy = -(H''_xy - H'_xy/z)/2,
E_yy = (H''_xx - H'_xx/z)/2.
```

An independent symbolic calculation using delta Christoffel symbols,
their background covariant derivatives, and variation of Ricci verified
all six expressions for three arbitrary functions H_xx(z,x,y),
H_xy(z,x,y), H_yy(z,x,y). Thus the spatial evolution is exactly

```text
L H_ij = S_ij,
S_ij := 2 kappa (delta_ij T_kk - T_ij),
L H_xx = 2 kappa T_yy,
L H_xy = -2 kappa T_xy,
L H_yy = 2 kappa T_xx.
```

The symbol S_ij in this radial equation is the trace-reversed spatial
forcing; it is not the canonical point-source tensor S_bb used below.
The trace T_kk here includes only x,y. The absence of spatial derivatives
in these three equations is special to this dimension and gauge; the
spatial derivatives remain in the constraints.

For Fourier convention exp(i k.x), rotate a nonzero momentum to k=(p,0),
p>0. Suppressing Fourier hats, the same complete system becomes

```text
H''_xx - H'_xx/z = 2 kappa T_yy,
H''_xy - H'_xy/z = -2 kappa T_xy,
H''_yy - H'_yy/z = 2 kappa T_xx,

-(H'_xx+H'_yy)/(2z) - p^2 H_yy/2 = kappa T_zz,
-i p H'_yy/2 = kappa T_zx,
 i p H'_xy/2 = kappa T_zy.
```

These equations apply to traceful T as well as traceless T. No TT
projection or auxiliary trace subtraction was used.

Conservation is essential. Direct evaluation of the background divergence
of any symmetric covariant T gives

```text
(nabla^a T_az)/z^2 = T'_zz + partial_i T_zi + T_kk/z,
(nabla^a T_ai)/z^2 = T'_zi - T_zi/z + partial_j T_ji.
```

In particular, the first equation has **no** T_zz/z term. For conserved T,
after imposing the spatial evolution, let

```text
C = E_zz - kappa T_zz,        V_i = E_zi - kappa T_zi.
```

The linearized Bianchi identity gives, exactly,

```text
V'_i - V_i/z = 0,            C' + partial_i V_i = 0,
V_i = z v_i(x),              C = c(x) - z^2 partial_i v_i(x)/2.
```

All three component Bianchi identities were independently checked
symbolically with arbitrary H. Thus evolution plus the constraints on
one radial slice implies all six equations throughout the connected
smooth interval. Alternatively, V_i/z -> 0 and C -> 0 at infinity exclude
v_i and then c. Decay of H alone, without control of its needed derivatives
and of the source, is not a substitute for these residual conditions.
For example, H_ij=z^2 delta_ij solves all three vacuum spatial equations
but has E_zz=-2; it is not a vacuum Einstein solution.

The exact initial-value reconstruction makes the boundary constraints
particularly transparent. At any finite z_*>0 prescribe
Q_ij=H_ij(z_*) and P_ij=H'_ij(z_*)/(2z_*). Then

```text
H_ij(z) = Q_ij + (z^2-z_*^2) P_ij
          + (1/2) integral_(z_*)^z (z^2/t-t) S_ij(t) dt,

M_i[P] = kappa T_zi(z_*)/z_*,
tr P + D[Q]/2 = -kappa T_zz(z_*).
```

All integrals hold x,y fixed. These are restrictions on the initial
radial derivative, not additional spatial evolution equations. For
k=(p,0), they fix

```text
P_yy =  i kappa T_zx(z_*)/(p z_*),
P_xy = -i kappa T_zy(z_*)/(p z_*),
P_xx = -kappa T_zz(z_*) - p^2 Q_yy/2 - P_yy.
```

At p=0 the momentum constraints require T_zi=0 in a translation-invariant
FG mode; conservation otherwise permits a z-proportional normal-tangential
source which upper-end decay excludes. The Hamiltonian constraint fixes
tr P, leaving its traceless part. Do not interpret the value at a single
point in a continuous Fourier transform as an independently adjustable
constant mode, or add delta-supported/polynomial modes without specifying
the boundary function space.

When the upper integrals converge, define the rescaled radial tail

```text
R_ij(z,x) = (1/2) integral_z^infinity (t-z^2/t) S_ij(t,x) dt,
R'_ij = -z integral_z^infinity S_ij(t,x)/t dt,
L R_ij = S_ij,
H_ij = R_ij + A_ij(x) + z^2 B_ij(x).
```

A and B are tensor fields on the plane, or constants in z for each
Fourier momentum; they are not six spatially constant numbers. If R is
already a full Einstein solution, the necessary and sufficient constraints
on these solutions of the homogeneous radial ODE are

```text
M_i[B] = 0,
tr B + D[A]/2 = 0.
```

For a radial particular solution with residuals V_i=z v_i and
C=c-z^2 div v/2, the corresponding equations instead read

```text
M_i[B] = -v_i,
tr B + D[A]/2 = c.
```

These formulas include the normal constraints that an arbitrary choice
of integration constants can violate. For a full R and p>0 they reduce
to B_yy=B_xy=0 and B_xx=-p^2 A_yy/2. At zero momentum they require tr B=0.

If R has a finite conformal-boundary limit R0 and the desired perturbation
of the boundary representative is a_ij=delta g0_ij, then

```text
A = a - R0,
M_i[B] = 0,
tr B = -D[a-R0]/2.
```

Thus fixed g0 means A=-R0, and generally also requires nonzero B. Merely
subtracting R0 changes E_zz by D[R0]/2. At a finite wall the condition is
instead A+zeta^2 B=Q_wall-R(zeta), with the same full constraints on A,B.

For the original regulated source, it is useful to state the sourced
boundary constraints as well. Suppose T_ij=O(z), T_zz -> t0(x), and
T_zi/z -> u_i(x), as in the declared collar prescription. Then

```text
H = H0 + z^2 H2 + O(z^3),
M_i[H2] = kappa u_i,
tr H2 + D[H0]/2 = -kappa t0.
```

For fixed g0, H0=0, so tr H2=-kappa t0 and M_i[H2]=kappa u_i.
These need not be the vacuum trace/divergence conditions: the preparation
normal components reach the conformal boundary. If the tail moments
converge with the needed derivatives,

```text
R0 = (1/2) integral_0^infinity t S(t) dt,
R2 = -(1/2) integral_0^infinity S(t)/t dt,
H0 = R0+A,                             H2 = R2+B.
```

The homogeneous conditions constrain B, not the entire sourced H2.
The stated expansion assumes T_ij=O(z); sources with other leading
powers can require logarithms and must use the exact slice constraints
instead of this expansion.

For comparison, local residual FG diffeomorphisms have

```text
xi^z = z sigma(x),
xi^i = epsilon_i(x) - z^2 partial_i sigma(x)/2,
z^2 (Lie_xi g)_ij = partial_i epsilon_j + partial_j epsilon_i
                    - 2 sigma delta_ij - z^2 partial_i partial_j sigma,
(Lie_xi g)_zz = (Lie_xi g)_zi = 0.
```

Their A,B satisfy the displayed homogeneous constraints; all six Einstein
components were checked to vanish symbolically. At nonzero plane momentum
these parametrize the homogeneous FG solutions. This is a local statement,
not permission to quotient by these vectors in a prescribed boundary
problem. Nonzero boundary epsilon or sigma need not preserve the boundary
representative, and z^2 B in H can spoil upper-end tensor regularity. For
example, a nonzero B in L2 of the plane contributes a divergent
integral z*||B||_2^2 dz to the upper-end tensor L2 norm. A smooth radial
cutoff of a **full** Lie derivative can change this behavior, but then
normal metric components generally reappear and the metric leaves FG
gauge. Which such construction is admissible belongs to the separate
gauge/domain analysis.

The spatial stress can also reconstruct the normal stress under the same
upper-end conditions. Integrating the conservation equations, with
T_zi/z -> 0 and T_zz -> 0, gives

```text
T_zi(z) = z integral_z^infinity partial_j T_ji(t)/t dt,
T_zz(z) = integral_z^infinity [partial_i T_zi(t)+T_kk(t)/t] dt
        = integral_z^infinity T_kk(t)/t dt
          + (1/2) integral_z^infinity (t^2-z^2)
                    partial_i partial_j T_ij(t)/t dt.
```

These formulas are precisely the normal equations of R after substituting
S_ij=2kappa(delta_ij T_kk-T_ij). They show why a spatial integral can solve
the complete sourced equation without a TT tensor convolution: a
conserved source with this endpoint behavior has no independently
adjustable normal components. Conversely, sources with the same T_ij can
differ by T_zi=z v_i and T_zz=c-z^2 div v/2 if those endpoint conditions
are not supplied. Boundary/contact-supported equations require their own
matching data; these open-bulk formulas do not discard them.

In [holographic_bulk_heat_realspace.py](../scripts/holographic_bulk_heat_realspace.py),
`actual_source` forms the spatial forcing
16pi(delta_ij tr_tangent T-T_ij), with G=1. Its `tail_metric` returns

```text
(z^2/2) integral_0^1 (v^-3-v^-1) S_ij(z/v,x) dv = R_ij(z,x).
```

Therefore the output named `metric` in the report is **R=H**, while the
covariant perturbation is h_R,ij=z^-2 R_ij and h_R,za=0. In particular,
the reported ray scaling R~z^-3 corresponds to h_R,ij~z^-5 in these
coordinate components. The orthonormal-frame perturbation is again R.

The unapproximated scalar leg in that script is sqrt(z) times the flat
Poisson kernel at depth z-wall, convolved in the plane with a Gaussian.
It solves (Box+3/4)B=0 on z>wall. Its canonical quadratic stress is
conserved there, and integration over the reflected preparation centers
preserves conservation. The Poisson decay and its differentiated versions
give R=O(z^-3), R'/z=O(z^-5), and second spatial derivatives of R=O(z^-5)
at fixed spatial points, with decaying normal source components. Hence
V_i/z -> 0 and C -> 0. The continuum upper-tail expression is consequently
a solution of **all six smooth interior Einstein equations for that
script's source**, not merely one tensor component or only the evolution
sector. Finite quadrature outputs approximate this expression; the
quadrature tests alone do not establish exact constraint satisfaction.

This supports the open-bulk portion of the
[October 13 regular-representative argument](holographic_bulk_heat_regular_argument_20261013.md)
and clarifies the notation in the
[October 13 results](holographic_bulk_heat_realspace_results_20261013.md).
The bare tail does not generally obey the original wall data or fixed g0.
The cited argument explicitly adds a full cutoff Lie derivative to restore
wall data; that operation is distinct from claiming the bare FG tail
already has them.

It is also a different source construction from the later original
fixed-regulator Ttotal. The latter uses inhomogeneous radial collar legs,
heat/cap data, and Tprep; see
[ContinuumCollar](../scripts/holographic_bulk_continuum_collar.py) and
[ContinuumPreparation](../scripts/holographic_bulk_continuum_preparation.py).
In that declared model Tprep_ij=0, but Tprep_zz and Tprep_zi are generally
nonzero and restore conservation of Tbulk+Tprep. The documented exterior
decay in the
[fixed-regulator domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md)
and conservation of the original Ttotal imply that the upper-end formulas
recover its normal components from its spatial components. Thus its
Tbulk_ij can in principle supply the radial forcing **when evaluated with
the original collar-regulated legs throughout the integral**. This does
not identify the older shifted-wall `actual_source` with those legs, nor
allow one to treat Tbulk alone as conserved inside the collar. Preparation
stress is encoded through conservation and endpoint data, not declared
absent from the full equation.

An exact analytic control exhibits the boundary obstruction. Set G=1,
D=z^2+x^2+y^2, r=sqrt(x^2+y^2), and

```text
B = (z/D)^(3/2)/sqrt(2pi),                 F = B^2,
S_bb,ab = partial_a B partial_b B
          - (g_ab/2)(|grad B|^2 - 3 B^2/4)
        = (3/16)(Hess_ab F - g_ab F),
Box F = 3F,
hTT_ab = 3pi(Hess_ab F - g_ab F),          E[hTT] = 8pi S_bb.
```

This is the supplied point-source normalization, also derived in the
[coincident-source review](holographic_bulk_crossed_metric_coincident_review_20261024.md).
Because Hess F is a Lie derivative and E[Fg]=-(Hess F-gF)/2, the conformal
representative h_conf=-3pi Fg solves the same equation. Define

```text
I(z,x) = integral_z^infinity F(t,x)/t dt,
J(z,x) = integral_z^infinity (t-z^2/t) F(t,x) dt,
R_ij = 3pi(-F+I) delta_ij - (3pi/2) partial_i partial_j J.
```

This R is the upper-end FG radial tail for 8pi S_bb. One explicit gauge
derivation first adds Lie_[-(3pi/2) grad F] g to hTT, obtaining h_conf, and
then adds the vector

```text
xi^z = -(3pi/2) z I,
xi^i = -(3pi/4) partial_i J.
```

The identities I'=-F/z and J'=-2zI remove h_zz and h_zi and give the stated
R. The spatial forcing is explicitly

```text
L R_ij = 3pi[delta_ij(2F/z^2-F'') - partial_i partial_j F]
       = 16pi[delta_ij (S_bb,xx+S_bb,yy) - S_bb,ij].
```

For a check independent of constraint propagation, use the closed forms

```text
I = [atan(r/z)/r^3 - z(z^2-r^2)/(r^2(z^2+r^2)^2)]/(16pi),
K = [3 atan(r/z)/r + z(5z^2+3r^2)/(z^2+r^2)^2]/(16pi),
J = K-z^2 I.
```

Symbolic substitution into the six FG components gives E[z^-2 R]=8pi S_bb
exactly. Rotational tensor identities retain the transverse derivatives;
on y=0 the zz,zx,xx,yy residuals vanish identically, while zy,xy vanish
by reflection. Rotation gives the general spatial point. No axis-only
substitution before differentiation was used.

For r>0, the upper-end solution has the explicit nonzero boundary value

```text
I0 = 1/(32 r^3),                         J0 = 3/(32 r),
R0_ij = (15pi/(64 r^3)) delta_ij - (27pi/(64 r^5)) x_i x_j.
```

By contrast z^2 hTT_ij -> 0 away from the insertion. The gauge conversion
to the decaying FG tail changed the boundary representative. Choosing the
FG conversion anchored at z=0 instead gives

```text
H_fixed0,ij = R_ij - R0_ij - (3pi/2) z^2 partial_i partial_j I0,
A_ij = -R0_ij,
B_ij = -(3pi/64) partial_i partial_j(r^-3).
```

Here M_i[B]=0 and tr B=D[R0]/2=-27pi/(64 r^5), exactly as required by
the homogeneous constraints. This completion restores H(0,x)=0 for r>0
and solves the full bulk equation, but it has a growing z^2 coefficient
in H at the opposite end. These formulas are local away from the boundary
insertion; they neither specify distributional boundary contacts nor
prove that either gauge conversion is globally admissible.

As a normalization cross-check, the point-source tail on the interior
axis is R_ij(z,0,0)=-(2/5)z^-3 delta_ij. For one unsmoothed, zero-wall
leg the script's `stress_from_jet` is -sqrt(2) times the canonical S_bb.
Its tail is therefore +(2sqrt(2)/5)z^-3 delta_ij, precisely the script's
axial rescaled-H coefficient. Treating that output as covariant h would
miss an additional factor z^-2.

The conclusion is conditional in the physically relevant sense: radial
integration plus the displayed constraints reconstructs a full local
Einstein response to the original conserved fixed-regulator source, and
can avoid a bulk TT tensor convolution for this PDE task. It does not
establish equality to the chosen global fixed-g0 regular inverse. The
point-source calculation demonstrates why endpoint regularity, boundary
representative, and admissible gauge cannot be collapsed into one choice
of an upper radial integral.

**One decisive next implementation test:** with the original regulated
legs, compare the two displayed normal-stress radial formulas against
Tbulk_zi+Tprep_zi and Tbulk_zz+Tprep_zz on one slice inside the preparation
collar. Equivalently check all three C,V_i there for the reconstructed R,
using the analytic radial derivatives above. Exact agreement as functions
on that slice, together with conservation, propagates to every radial
slice; point samples are only diagnostics. This specifically detects
substitution of the older wall source or omission of preparation normal
stress. Boundary constants must still obey the fixed-g0 equations above,
and identification with the physical inverse remains the separate
gauge/domain question. No new physical inverse is claimed here.
