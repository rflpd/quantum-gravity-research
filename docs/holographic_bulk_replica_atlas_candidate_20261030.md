# Explicit sheet atlas for the fixed interval replica cover

2026-10-30. AT1--5 candidate, being completed for scoped challenge.
Use the original interval A=(-R,R), R>0, with zeta=x+i tau on each
boundary sheet. R is the existing interval radius, not a refitted scale.
This constructs geometric labels/frames, not a new source or density matrix.

## AT1. Boundary banks and sheet labels

Let w=u+i theta=Log[(R+zeta)/(R-zeta)], on the sheet slit along A,
with 0<theta<2pi. Its inverse is zeta=R tanh(w/2). For -R<x<R,
the tau=0+ bank tends to theta=0+ and the tau=0- bank to theta=2pi-.
For x outside the interval, the two sides tend to theta=pi from opposite
sides, inside the SAME sheet. The conformal compactification handles
the usual chart point at infinity; it is not an RT boundary condition.

On sheet k=0,...,n-1 use Theta=theta+2pi k. Identify its lower bank
Theta=2pi(k+1)- with the next sheet's upper bank at the same Theta,
with k understood modulo n. This declares the cycle direction; reversing
the convention consistently reverses it. Complementary banks remain
at Theta=(2k+1)pi inside sheet k. Thus the cylinder Theta~Theta+2pi n
has exactly the original right-cycle/complement-identity labeling.

## AT2. Actual smooth filling and its uniformizing coordinate

The admitted smooth saddle is

 g_n=(rho^2-n^-2)dTheta^2+drho^2/(rho^2-n^-2)+rho^2 du^2,
 rho>=1/n, Theta~Theta+2pi n.

Put q=n rho=cosh s, phi=Theta/n, U=u/n. Then
g_n=ds^2+sinh(s)^2 dphi^2+cosh(s)^2 dU^2 with phi~phi+2pi.
For n>=2 each fundamental cell Theta in(2pi k,2pi(k+1)) has physical
normal opening2pi/n. At n=1 work uncut or subdivide into Lipschitz wedges.
This is the metric/cell choice required in SC, not n unchanged g1 sheets.

An explicit Poincare chart for this smooth metric is

 d=q cosh U+sqrt(q^2-1)cos phi,
 z_hat=R/d,
 tau_hat=R sqrt(q^2-1)sin phi/d,
 x_hat=R q sinh U/d.                              (AT2)

Its boundary coordinate is zeta_hat=R tanh[(u+i Theta)/(2n)].
The ORIGINAL sheet coordinate is zeta=R tanh[(u+i Theta)/2]. These are
different for n!=1. The covering projection is their branched relation,
not identification of zeta_hat with zeta on every sheet. The interior
cell faces continue the labeled boundary banks; a complement cut at the
cell midpoint is an ordinary same-cell gluing.

At the boundary, |d zeta|^2=Omega_R(w)^2(du^2+dTheta^2),
Omega_R=R/(cosh u+cos Theta). This Weyl representative and the original
source weights/defining function must be transported, not replaced by
the analogous expression in the uniformizing coordinate.

## AT3. Smooth frames at RT and across cells

Set X=sinh s cos phi, Y=sinh s sin phi. The metric is

 g_n=dX^2+dY^2-(X dX+Y dY)^2/(1+X^2+Y^2)
                         +(1+X^2+Y^2)dU^2.       (AT3)

It is smooth at X=Y=0. Use a smooth orthonormal frame obtained there
from this Cartesian chart, or its smooth continuations; polar components
alone are not a regular frame at RT. In a local cell frame obtained by
rotating the normal pair through phi_k=2pi k/n, vector components at
the next frame transform by R(-2pi/n); a covariant tensor has this
orthogonal rotation in each normal slot. Tangential U slots are unchanged.
In the single common smooth frame, matched traces simply agree. After
n transitions the frame returns by a2pi rotation: vectors and rank-two
tensors are single-valued. Ghosts are vector gauge parameters with
Grassmann coefficients; this is not a spinor antiperiodicity prescription.

Across a matched open face the two OUTWARD conormals have opposite sign.
The common trace and the transported canonical data obey the original
geometric matching, not two independently reset outward-component arrays.
CM's phase-source completion retains its one contact, and any artificial
subregion edge/current/reference stays in the original action ledger.

## AT4. What this supplies to the SC form theorem

The cell interiors, bank cycle, complementary identity and frame
transitions above are explicit on the same smooth saddle. Cutting its
fields with these charts gives the finite-energy matched sections in SC1.
SC2's weak-gluing/log-cutoff argument therefore identifies their proper
form domain with the full smooth-cover H1 domain, with the inherited
condition at infinity. The auxiliary integer tensor/vector/scalar inverse
is accordingly the transported proper inverse. This uses the stipulated
single-interval vacuum filling; it does not select a different topology.

This conclusion is geometric/domain identification for that filling.
It does not equate a gauge-fixed field algebra with a physical boundary
observable algebra, construct nonlinear BRST, or remove the source-dual
test. The full coupled source must be written in this atlas, including
its boundary representative and finite bulk geodesic prescription.

## AT5. Remaining source and continuation requirements

For fixed cylinder representative gamma0,n=du^2+dTheta^2,
F_n^* gamma0,1=gamma0,n/n^2. Thus if r1 is its geodesic defining function
on g1, the defining function for gamma0,n on gn is r_n=n F_n^* r1
in the corresponding boundary collar. With a general position-dependent
Weyl factor the associated geodesic prescription must be transformed too;
no finite radial profile is replaced by a primary scaling at its center.

Keep both scalar source ends, the metric derivative of the preparation,
center measure, fixed C0 and all bank/frame placements. Equality of their
source dual is a separate chain-rule calculation. The map supplies no
unique noninteger continuation of arbitrary sheet-dependent insertions,
no full entropy determinant and no physical selected E/L plus surface value.
