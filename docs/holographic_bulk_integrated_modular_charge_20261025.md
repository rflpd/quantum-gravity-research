# Original integrated modular charge from the prepared stress

2026-10-25, interval7. Parent construction for a bounded independent
challenge. This concerns the scalar initial matter charge of the SAME
original source, after its full modular integral. It does not identify
one selected E/L graph with the full state response or construct a
physical gravitational reduced density matrix.

## 1. A finite identity before any separated complex-time limit

For a faithful finite reference rho0 and a differentiable normalized
family rho(lambda), put K(lambda)=-log rho(lambda), K0=-log rho0,
X=delta rho and delta K=-L_rho0[X]. Differentiating the exact commutation
relation [rho,K]=0 gives

```text
[rho0,delta K]=-[X,K0].
```

For an arbitrary finite observable O, trace cyclicity then implies

```text
i Tr rho0[O,delta K]=Tr X i[K0,O].                       (M1)
```

There is no positivity or Hermiticity restriction on the test O for
this algebraic identity. The physical perturbation X is Hermitian and
traceless. Equivalently the divided difference in delta K cancels the
factor p_i-p_j in the commutator, leaving log p_i-log p_j. Equal
eigenvalues have their continuous limit. No arbitrary choice of the
source midpoint or interchange of individually shifted Wightman limits
is involved.

For the original source convention I_E+lambda integral J Q,
X=-(A_J-rho0 Tr A_J), and delta K=+L_rho0[A_J-rho0 Tr A_J].
The fixed C0 and identity centering do not contribute to (M1).
Using the already established two-angle representation of delta K,

```text
delta K=-integral dJ(c) integral dmu_c(1)dmu_c(2)
                    integral ds W_m(s) Q_12,s + identities,
m=(theta1+theta2)/2,
Q_12,s=alpha_s(Phi_E(Delta/2)Phi_E(-Delta/2)/sqrt(2)),
K_C,J,mod,ab=-integral dJ(c) integral dmu_c(1)dmu_c(2)
                    integral ds W_m(s) K_C,12,ab,
```

the left side of (M1) for O=T_ab is precisely K_C,J,mod. Thus (M1)
is a route to the COMPLETE integrated scalar charge; its numerical
evaluation need not first isolate the two growing complex-time factors.
The actual two endpoint angles and original same-c source remain in A_J.

## 2. Geometric generator and an explicit finite defect

For an interior weak stress test on the original right wedge, the
continuum vacuum modular generator acts geometrically,

```text
K0=2pi H_R,
i[K0,T_ab]=Lie_xi T_ab,
xi=(pi/a)[(a^2-t^2-x^2-z^2)partial_t
                      -2t(x partial_x+z partial_z)],
a=tan(pi/8).
```

When the state, operator and domain limits justify these pairings,
define tau_J,ab=delta <T_ab>. Equation(M1) then reads

```text
K_C,J,mod,ab=Lie_xi tau_J,ab.                            (M2)
```

This is a modular response identity within the existing theory, not a
new field equation. For a finite realization do not impose geometric
flow by name. Its explicit observable defect is

```text
Delta_geom,Lambda[O]=i[K0,Lambda,O_Lambda]-(Lie_xi O)_Lambda,
i Tr rho0,Lambda[O_Lambda,delta K_Lambda]
 =Tr X_Lambda(Lie_xi O)_Lambda
                       +Tr X_Lambda Delta_geom,Lambda[O]. (M3)
```

The continuum right algebra is not represented by a trace-class
thermal density operator on an infinite wedge. Passing (M1)--(M3)
to that algebra requires the actual state's normal/energy domain and
the stress test's modular domain. Local weak identities do not by
themselves license an RT trace, the full entropy Hessian, or taking
the limit of an isolated sinh-fold factor. Those are assigned to the
combined-source review, not assumed here.

## 3. The actual source fixes tau, with its action sign

At the fixed free scalar background, Wick contraction gives the
connected prepared stress directly. With L_c(X)=<phi(X) O_c>_0,
continued from its ORIGINAL Euclidean cap and its original ordering,

```text
tau_J,ab(X)=-sqrt(2) integral dJ(c) S_ab(L_c,L_c)(X),
S_ab(f,g)=partial_(a f partial_b)g
                 -g_ab[(grad f).(grad g)+m^2 f g]/2,
m^2=-3/4.                                               (M4)
```

The minus is the action-source sign. The factor sqrt(2) is the two
cross contractions divided by Q's sqrt(2). Source weights already
contain ket and reflected bra once. The same normal/cap/heat rows
define L_c; no conformal improvement of the minimal scalar stress
is made. The preparation gap means that this ordinary local stress
has no direct source-path insertion on the untransported real initial
slice. Fixed reference and state-independent stress subtraction cancel
from this connected variation.

Crucially, tau_J is NOT the completed Euclidean metric-source tensor
T_cc=-sqrt(2)S(L_c,L_c)+P_cc. The preparation P lives on its actual
geodesic contour and already enters the cap metric vertex. It must
not be inserted a second time into this real initial matter charge.
Nor is the cap-first M0 automatically delta<h>; their action/order
dictionary has to be carried explicitly.

## 4. Time-reflection consequence for the full original state

For the original REAL source together with its matched reflected bra,
the prepared tangent is invariant under time reflection. At t=0,

```text
tau_ti=0, partial_t tau_tt=0, partial_t tau_ij=0,
i,j in {x,z}.
```

The factor of i in a Lorentzian time derivative is retained when
using Euclidean L_c. Applying the full tensor Lie derivative, not
just differentiating its scalar coefficients, gives

```text
(Lie_xi tau)_tt=0,     (Lie_xi tau)_ij=0,
(Lie_xi tau)_ti=(2pi)[f partial_t tau_ti
                    -(x tau_xi+z tau_zi+r_i tau_tt)/a],
f=(a^2-x^2-z^2)/(2a),    (r_x,r_z)=(x,z).                (M5)
```

On the Poincare initial slice n=z partial_t, the integrated constraint
source therefore has

```text
rho_mod=n^a n^b K_C,J,mod,ab=0,
j_mod,i=n^a K_C,J,mod,ai
       =2pi z[f partial_t tau_ti
                    -(x tau_xi+z tau_zi+r_i tau_tt)/a].  (M6)
```

This is a parity result for the FULL reflected real source after the
modular sum, provided (M2) holds on the tested domain. It is not true
for a general individual endpoint term, nor asserted for the diagnostic
ket47/reflected-bra83 pair. It does not set the momentum charge to zero
and does not set the selected E/L graviton diagram to zero. If a finite
cutoff breaks the symmetry or geometric generator, retain (M3).

Away from real source insertions, conservation of the actual minimal
matter stress makes the remaining derivative explicit in initial data:

```text
partial_t tau_tx=partial_x tau_xx+partial_z tau_zx-tau_zx/z,
partial_t tau_tz=partial_x tau_xz+partial_z tau_zz
                                      +(tau_xx-tau_tt)/z. (M7)
```

Thus (M4),(M6),(M7) determine the integrated original momentum source
from the Euclidean prepared scalar fields and spatial derivatives.
This is a concrete simplification of the original-source calculation,
not a new adjustable initial datum. Distributional contacts or a
stress conservation defect at a regulator are retained before using M7.

## 5. What this fixes in the next gravitational step

The completed root calculation gives n^a D F_root,ab=kappa q_b
for a matched local jump, with its explicit finite-jump corrections.
Equations(M2),(M6) now specify its FULL modularly integrated matter
input. On the auxiliary maximal complete-H2 constraint prescription,
the forced scalar initial-metric block proportional to G0[rho_mod]
vanishes, while the momentum block -kappa L G1[j_mod] remains. RT
Poisson, slicing, homogeneous and boundary-charge data are not removed.

If a physical mean metric Mhat=delta<h> obeys E Mhat=kappa tau_J,
the Killing commutation E Lie_xi Mhat=Lie_xi E Mhat implies

```text
E Lie_xi Mhat=kappa K_C,J,mod.                           (M8)
```

This is a sourced comparison leg, conditional on the actual mean
metric and common domain. It does NOT identify the physical metric
commutator with Lie_xi Mhat by fiat. Their homogeneous initial data,
edge terms, geodesic variations, placements and physical modular
operator still need matching. In particular a scalar modular identity
alone does not justify a gravitational Hilbert-space factorization.
The paper's stress-volume term remains in that comparison.

Small exact checks of M1's sign and the coordinate identities M5--M7
are planned as algebra checks only. No numerical source campaign,
boundary target fit, full-residual value or new-physics claim is made.
