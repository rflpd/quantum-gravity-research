# Harmonic-gauge continuation and its explicit cut-current defect

2026-10-25. Parent action-based construction for independent challenge.
This keeps the original scalar, source, fixed reference, EH/GHY action
and full Euclidean inverse. It is a proposed gauge-fixed representation
of that same response, not a replacement by an independent physical
graviton vacuum or an assertion of positive norm for all metric components.

## Local gauge-fixed operator

Use kappa=8piG, Ric=-2g, E_ab=G_ab-g_ab, and lower metric variations h.
Define trace reversal and the harmonic functional

```
bar h_ab=h_ab-g_ab h/2,
F_a(h)=nabla^b bar h_ab,
(D F)_ab=nabla_(a F_b)-g_ab nabla.F/2.
```

The linear Einstein operator on AdS3 is

```
E^(1)[h]=E_H[h]+D F(h),
(E_H h)_ab=-(Box+2)h_ab/2+g_ab Box h/4.                 (1)
```

It follows from the fixed action by adding the Lorentzian quadratic
gauge-fixing term

```
S_gf=-(1/(4kappa)) integral dvol F_a F^a,
S_H^(2)=-(1/(4kappa)) <h,E_H h>,
S_int=+<h,T>/2.
```

All integration-by-parts faces are retained or fixed in obtaining this
bulk expression. Its Faddeev-Popov operator is Box-2 on one-forms,
since F(Lie_v g)=(Box-2)v. The ghost and boundary prescription cannot
be omitted when claiming physical cut observables.

The tracefree and pure-trace blocks of E_H are local normally hyperbolic
operators. Formally, with matched boundary/domain choices, the Euclidean
inverse covariance is

```
D_H,E=4kappa (-Box_E-2)^-1_(tracefree) Pi_tracefree
                         -(8kappa/3) g_X g_Y (-Box_E+4)^-1.
R_H[T]=D_H,E T/2.                                        (2)
```

The tracefree inverse is NOT the transverse-traceless inverse; Pi_tracefree
is an algebraic projector only. The conformal negative sign does not
define a positive physical oscillator. Equation(2) needs the same
admissible Euclidean contour and analytically continued boundary data
as the original Gaussian metric response.

## Explicit relation to the accepted conserved-source response

For a full conserved T let the already accepted representative be

```
h_L=2kappa U_TT T+g f,
f=-kappa (-Box_E+3)^-1 tr(T).
```

Then F(h_L)=-df/2. Put G4=(-Box_E+4)^-1 and

```
chi=-G4 f/2,
v=d chi,
h_H=h_L+Lie_v g=h_L-nabla nabla(G4 f).                   (3)
```

For a gradient, (Box_E-2)d chi=d(Box_E-4)chi, so F(h_H)=0.
The source equation remains E^(1)h_H=kappa T. Its trace is
`tr h_H=-4kappa G4 tr(T)`, agreeing with(2), by the resolvent identity
G3-G4=G3 G4. The gauge shift pairs to zero with a complete conserved
test source only when its faces are justified; it need not have zero
RT charge. Source windows must not be inserted into that argument as
though they preserved conservation. A one-sided gauge transformation
of the conserved-source response does not define the full symmetric
kernel on arbitrary unconserved tests; that extension is instead fixed
by the local operator(1).

## Window divergence is a specific vector response

The exact Bianchi identity gives

```
nabla^a(E_H h)_ab=-(Box-2)F_b(h)/2.
```

For an advanced or retarded response satisfying E_H h=kappa J with
the same vanishing homogeneous gauge data,

```
F(h)=-2kappa (Box-2)^-1_(A/R) nabla.J.                   (4)
```

For J=w K, retain both terms
`nabla.J=(dw).K+w nabla.K`. An otherwise conserved Lorentzian stress
commutator yields lower and upper fold fluxes from dw. For the reduced
two-angle insertion, its internal preparation and ordered contacts
must also accompany the vertex; do not infer their absence from a
point-local equal-time commutator. Equation(4) is not permission to add
a constraint response already contained in the same inverse.

## Which current the local cut actually sews

Keep the project's ordered current omega=delta_2 theta[h1]-delta_1 theta[h2].
Writing forms with epsilon_a=i_(partial_a) epsilon, the gauge-fixing
current from the stated action is

```
omega_gf^a(h1,h2)=(1/(2kappa))
                  [F_b(h1) bar h2^(ab)-F_b(h2) bar h1^(ab)],
omega_H=omega_EH+omega_gf.                               (5)
```

Use the same oriented pullback of epsilon_a on every slice. No extra
timelike-normal sign is inserted into only one term. Only if the actual
Cauchy data have F(h1)=F(h2)=0 does this extra slice current vanish.
That property is not inferred from a full-source Euclidean pairing or
from a separated free boundary-mode norm.

At a common finite gauge-fixed regulator, suppose W_H is the ordered
Euclidean-vacuum continuation and C_H=i[h,h] its matched causal kernel
for(1). The Green/canonical cut on the WHOLE initial slice is then

```
W_H(X,Y)=Omega_H,Sigma(W_H(X,.),C_H(.,Y)),
```

with the fixed action normalization and all outer faces. Hence for a
subregion r of that same slice, its Einstein-current defect is explicitly

```
W_H(X,Y)-Omega_EH,r(W_H(X,.),C_H(.,Y))
 =Omega_H,Sigma\r(W_H(X,.),C_H(.,Y))
  +Omega_gf,r(W_H(X,.),C_H(.,Y)).                         (6)
```

This is conditional on the displayed matched Green realization and
outer-face control; it is not a free boundary-mode completeness claim.
Contracting(6) with the ACTUAL full cap source and reduced two-angle
fold source gives the corresponding bare selected remainder, retaining
the canonical-1/4 and the original source measures. It assigns a
complementary-slice contribution and a gauge-fixing flux rather than
silently setting an unspecified sewing defect to zero.

The physical completed legs still require their source variations,
initial constraints and common cut/edge data. Gauge conversion to the
declared physical representative retains its RT charge and sourced
stress-volume term. The full conserved-source Euclidean bridge(3)
alone does not prove the physical operator identification, allowed
Lorentzian domain, or the vanishing/cancellation of either term in(6).
No numerical value or completed source-contracted E/L identity is claimed.
