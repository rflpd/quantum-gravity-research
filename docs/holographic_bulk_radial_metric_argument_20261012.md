# Local finite-wall Einstein response

Use the fixed minimally coupled real scalar, positive Euclidean action
source tangent, and the same finite-wall reference as the October 9 work.
Restore G analytically; numerical checks set G=1. Coordinates are (z,x,y),
outward wall normal is -z partial_z, and E=G_ab-g_ab.

## Full equations, not a TT truncation

In radial gauge h_zz=h_zi=0, h_ij=z^-2 q_ij. Write t=tr q and
D=partial_i partial_j q_ij-Delta t. Direct Christoffel/Ricci variation gives

```
E_zz = -t'/(2z) - D/2
E_zi = (partial_j q'_ij - partial_i t')/2
E_ij = [delta_ij(t''-t'/z) - (q''_ij-q'_ij/z)]/2.
```

The last equation is equivalent, in two tangential dimensions, to
q''_ij-q'_ij/z=S_ij=16*pi*G*(delta_ij tr_tangent T-T_ij).
It retains the traceful canonical source. Its absence of tangential
derivatives is specific to the tangential Einstein equation in this setup;
spatial information remains in both constraints and source dependence.

For any symmetric covariant tensor R on the background:

```
nabla^a R_az = z^2(partial_z R_zz+partial_i R_iz) + z tr_tangent R
nabla^a R_ai = z^2(partial_z R_zi+partial_j R_ji) - z R_zi.
```

The script independently derives these using the background connection
and checks Bianchi identities for the metric operator. Canonical minimal
stress is conserved when its scalar legs satisfy their fixed-background
Klein-Gordon equation. The established finite-wall kernel satisfies that
equation in the interior. On a source-separated patch all derivatives and
source integrals are smooth, so conservation survives integration.

Set C=E_zz-8*pi*G*T_zz and V_i=E_zi-8*pi*G*T_zi. Once tangential evolution
is solved, conservation implies

```
V_i' = V_i/z
C' = -partial_i V_i
V_i(z) = (z/zeta) V_i(zeta)
C(z) = C(zeta) - (z^2-zeta^2)/(2*zeta) partial_i V_i(zeta).
```

Thus wall constraints propagate exactly. This argument is local, without
using an inverse graviton kernel or assuming a physical homogeneous state.

## Explicit wall data for the actual preparation

The source supports have |Im b|>=tanh(.25); choose the open strip
|y|<tanh(.25), or any compact subset of it. At the wall, pointwise kernels
and tangential derivatives vanish there while the normal derivative is
finite. The already verified source stress gives
T_zz=-zeta I6/(2*pi*sqrt(2)), T_zi=0, with
I_n(w)=integral J(b)|w-b|^-n d2b over both reflected supports.

For q(zeta)=0, let p=q'(zeta). The constraints become

```
tr p = -16*pi*G*zeta*T_zz = 4*sqrt(2)*G*zeta^2 I6
partial_j p_ij = partial_i tr p.
```

Because Delta I4=16 I6 off source support, one explicit choice is

```
chi = G*zeta^2 I4/(2*sqrt(2))
p_ij = partial_i partial_j chi.
```

This produces a smooth actual-source initial tensor, not an isotropic
substitute. Its radial solution is

```
q_ij(z,w) = (z^2-zeta^2) p_ij(w)/(2*zeta)
          + integral_zeta^z [(z^2-u^2)/(2*u)] S_ij(u,w) du.
```

On every finite radial slab and compact subset of the strip, the integral
and all needed derivatives are well-defined and smooth. This is an actual
local solution of the linearized equations, not merely a formal Taylor
series. It is perturbative: no uniform claim at arbitrary coupling or z.

## What remains undetermined

Add any smooth symmetric initial tensor r with tr r=0 and div r=0. Then
delta q=(z^2-zeta^2)r/(2*zeta) is a homogeneous solution preserving the
wall metric and constraints. In particular r=Hess H for harmonic H gives
such local freedom. No global condition has selected or excluded it.
Whether a given mode is an allowed gauge transformation depends on wall
and gauge domains; do not quotient it away merely because gravity is 3D.

In the declared action convention, the resulting wall tensor is
B_ij=(delta_ij tr p-p_ij)/(16*pi*G*zeta). It obeys the necessary trace
and divergence but changes under the undetermined tracefree data. Matching
this tensor to the combined regulated quantum boundary metric variation,
including the reference, is a physical selection test that remains open.

I4 is singular on source support. This construction has no global source-
supported extension as an ordinary integral. A complete tangential quantum
regulator, reference prescription and metric variation remain required.
Nor does radial coordinate growth alone decide physical regularity.
The selected solution has not been identified with the physical mixed
correlator or continued through the modular/QES contours.

## External boundary-condition check

Read October 12: Edward Witten, [A Note On Boundary Conditions In Euclidean
Gravity, v3](https://arxiv.org/html/1805.11559v3), introduction and section 3.
Dirichlet gravity is not generally elliptic. Definite extrinsic curvature
can improve the Fredholm properties; ellipticity itself does not establish
existence or uniqueness. Our unperturbed wall has definite K_ij=gamma_ij,
but applying a global theorem requires checking its domain and hypotheses,
especially noncompactness and the quantum source. This source supports
caution, not a no-go theorem for our case. Conformal/mean-curvature data
would change the boundary problem and cannot silently replace the chosen
state prescription. This is a feasibility reference, not a novelty audit.
