# Actual-cap infrared completion at a finite wall

## Decision

The actual conformal-boundary candidate admits a tensor-H1 representative
on z>=w>0 at fixed positive heat regulator, preserving its entire wall
collar. The construction below does not assume isotropic infrared source
data or bounded uncut tangential gauge vector. It does not establish a
proper gauge equivalence at all ends, the action-selected physical state,
or a uniform w->0 limit. The wall data are those induced by the new
q(0)=0 candidate, NOT the older q(w)=0 pilot.

The previous goal turn made progress: it recorded and replayed the actual
candidate and its ordered inner-charge proof. This continuation tests the
infrared assumption needed to extend the earlier regular-representative
argument to the filtered cap source, and constructs its replacement.

## Why the earlier argument cannot simply be transferred

Write, in Cartesian external Fourier momentum,

    qD_ij=R_ij+C0_ij+z^2*P_i*P_j*sigma,
    sigma=-C0_TT/2,
    A_ij=C0_ij+2*sigma*delta_ij,
    epsilon_L=(C0_LL-C0_TT)/(2*i*p), epsilon_T=C0_LT/(i*p).

Then A_ij=i*P_i*epsilon_j+i*P_j*epsilon_i. The coefficients C0 have a
continuous Cartesian P->0 limit. This follows from their integral form:
the numerator B is O(Q^2), Q>=2|u|, and 1/|u| is locally integrable in
two dimensions; the filtered profiles uniformly control large momenta.
The P-adapted sigma may have a direction-dependent limit but is bounded.

At P=0, with n=u/|u|, the actual coefficient is

    C0(0)=C*integral d^2u/(2*pi)^2 W(0,u)*(I-n*n)/(2*|u|).

Reflection symmetry makes this diagonal, diag(a,b). For its anisotropic
part the limiting norm obeys p^2*|epsilon|^2=(a-b)^2/4 at every angle.
If a!=b, epsilon is not plane L2: its squared norm diverges logarithmically
at p=0. This concerns a neighborhood of zero, not a removable value at
the single Fourier point. Even without a proof of a!=b, boundedness of
epsilon may not be assumed for the filtered source.

The older isotropic-source argument in
holographic_bulk_heat_regular_argument_20261013.md is retained unchanged.
Its bounded-epsilon inference is not an actual-cap result. In particular,
a fixed radial cutoff of the full epsilon vector creates mixed metric
components proportional to f'(z)*epsilon, which fail plane L2 when a!=b.

Another attempted shortcut removes only the growing sigma term, leaving
qdeep=R+A. Although h=z^-2*A is tensor L2 radially, its tangential derivative
contributes integral dz/z * ||grad A||2^2 to tensor H1. This diverges for
nonconstant A. Thus that shortcut does NOT supply the desired H1 result.
Both failures are preserved, not presented as successful constructions.

## Momentum-dependent completion

Choose smooth f(z)=0 on a collar of w and f(z)=1 for z>=Z0. Choose smooth
F(s)=0 for s<=1 and F(s)=1 for s>=2. Define

    Xi^z=f(z)*z*sigma,
    Xi^i=f(z)*[epsilon_i*F(p*z)-z^2*partial_i sigma/2],
    hreg=hD-Lie_Xi g, g=z^-2*(dz^2+dX^2).

This defines a linear tensor solution, not an assertion that the vector
generates an admissible finite transformation on the compactified space.
Keep the FULL Lie tensor. With q=z^2*h its components before subtraction are

    z^2*(Lie_Xi g)_zz=2*z*f'*sigma,
    z^2*(Lie_Xi g)_zi=f'*(epsilon_i*F-z^2*partial_i sigma/2)
                       +f*epsilon_i*p*F'(p*z),
    z^2*(Lie_Xi g)_ij=f*(-2*sigma*delta_ij+F*A_ij
                         -z^2*partial_i partial_j sigma).

In the deep region, therefore,

    qreg_ij=R_ij+(1-F(p*z))*A_ij,
    qreg_zi=-D_i*F'(p*z), D_i=p*epsilon_i,
    qreg_zz=0.

Bounded C0,sigma,D and their rapid ultraviolet decay suffice. They need
not be differentiable in momentum at zero. The tangential residual is
supported on p<=2/z; the mixed residual on1/z<=p<=2/z. Multiplying a
radial derivative by z produces bounded factors pz and F derivatives;
multiplying a tangential derivative by z produces bounded zP. Plancherel
and the area O(z^-2) of the support imply

    ||qreg-R||2+||z*partial_z(qreg-R)||2
      +||z*grad_X(qreg-R)||2 = O(z^-1).

R is embedded here with zero normal components. The filtered cap profiles
are uniformly Schwartz over the compact source centers at fixed ell>0.
For their scalar legs, Poisson-kernel scaling and Young's inequality give
||L||4=O(z^-1), ||partial L||4+||L/z||4=O(z^-2).
Holder then gives ||S||2=O(z^-4), ||grad_X S||2=O(z^-5), for
S_ij=16*pi*G*(delta_ij*tr_tangent T-Tij), including the source integral.
The same radial remainder used in the candidate obeys

    R(z)=1/2*integral_z^infinity (t-z^2/t)*S(t)dt,
    ||R||2+||z*R'||2=O(z^-2), ||grad_X R||2=O(z^-3).

Including connection terms, the tensor-H1 norm is bounded by a constant
times integral dz*z^-3*(||q||2^2+||z*partial_z q||2^2+
||z*grad_X q||2^2). The deep completion contributes O(z^-5) and R contributes
O(z^-7), both integrable. On the finite transition interval, epsilon*F
excludes a uniform neighborhood of p=0; all its required derivatives are
plane L2. Sigma has all needed plane Sobolev norms. This establishes the
finite-wall H1 statement without the failed uncut-epsilon assumption.

Local smoothness and linearized gauge covariance imply
E(Lie_Xi g)=0. Thus the full sourced interior equation is preserved.
Xi=0 on the wall collar, so the metric and all its normal jets are unchanged.
No tensor boundary contact or source/reference term is removed by this.

## Verification and scope

Protocol: holographic_bulk_cap_infrared_protocol_20261014.md.
Script: scripts/holographic_bulk_cap_infrared.py.
Tests: tests/test_holographic_bulk_cap_infrared.py.
Two symbolic tests check the full Fourier Lie derivative, including normal
components, and the exact angular norm of the1/p anisotropic coefficient.
They do not numerically measure an infinite-domain Sobolev norm.

The actual zero-momentum integration gives C0_xx=1.563735758257554 and
C0_yy=1.5630252715571031 (G=1), with negligible off-diagonal entry.
Their difference is .0007104867004508186, against a summed refinement
change4.501556905012194e-9. The anisotropy is empirically resolved, not
a certified nonzero interval theorem. The largest combined-norm refinement
change is1.6765722115861887e-7 (source quadrature). Both frozen gates pass.
Report: data/derived/holographic-bulk-cap-infrared-v1/report.json.
SHA256: 498c5c05957ff3d8fdee97aa314ee770758a107814286d30b3ef452a263c7b15.
Full replay with all seven input hashes passes. Both symbolic tests pass.
Production, replay and tests are terminal; Dalton is closed. No full-project
test-suite pass is claimed.

The first production computation failed during JSON serialization of a
NumPy boolean, after integration. Its empty output is preserved as
data/derived/holographic-bulk-cap-infrared-v1/serialization_failed_empty.json.
The code now converts gate booleans and serializes before opening the
exclusive output file. No scientific gate or integration setting changed.

Dalton (01a13a17-1054-7ea1-a820-a559f494395c) independently reviewed
the Fourier support, mixed components, connection-term norm estimates,
and collar preservation. It accepted finite-wall tensor-H1 existence with
the conformal candidate's induced data, not global proper gauge equivalence
or physical state selection. This was internal analytic review only.

Next derive the action-selected state/domain condition, including all
source/reference and end pairings. The earlier radial ordered-charge bound
is for hD; do not automatically transfer it to hreg without computing the
full non-radial charge. The regulator removal, modular contour, actual QES,
matter contribution and unfitted entropy sum remain open. Goal ACTIVE.
