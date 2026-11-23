# Actual-Source Compact Join Ward Pairing

## Result

For the previously fixed nonzero scalar join profile and ell=.16 source,
the metric-kernel pullback response cancels the scalar-field response.
The compact x-directed vector is given in the frozen protocol. It is C3
after extension by zero, not an infinitely differentiable bump; that is
sufficient for the displayed first-order integration by parts.

Finest scalar action pairing: -1.0792329271963675e-7.
Finest metric pullback pairing: +1.0792329271814583e-7.
Maximum relative balance discrepancy across four configurations:2.193e-10.
Maximum source/heat/boundary/join refinement change:3.748e-9.
Omitting the join Jacobian produces relative balance error1.66210.
All four frozen gates pass. These are empirical local quadrature checks,
not a certified total error bound or a full gravitational Ward calculation.

Report: `data/derived/holographic-bulk-cap-join-ward-v1/report.json`.
SHA256: 594e66b657702e0fd040f3aa6bbd491e15c984e4fba454d2a1cef22bd67b163c.
Full replay matches numerical output and all six provenance inputs, exit0.
Two focused tests check the vector Jacobian and compact integration by parts.
One supplemental test checks finite simultaneous field/kernel pullback at
two unsmeared source points and three nonzero amplitudes. Its relative
invariance tolerance1e-12 passes. It does not alter the frozen inputs.
The finite family is a coordinate map, not the exact flow of the vector.
On its support |partial_x v|<=9, so |epsilon|<1/9 is sufficient for
orientation preservation; tested amplitudes are at most.02.

## What the pairing means

Use I1=-partial_lambda log Psi and the flat join measure dz dx. For the
z-preserving map f_e=(z,x+e v), B is a join density:

    B_e(r)=det(Df_e) B(f_e(r)),
    psi_e(r)=psi(f_e(r)),
    delta_g a=integral partial_x(vB) psi=-integral B v partial_x psi,
    delta_phi a=integral B v partial_x psi,
    delta_g I1=-delta_phi I1.

The numerical metric term is a centered difference of the full transformed
kernel. The scalar term independently integrates the analytic field derivative.
The finite joint test verifies the change-of-variables identity directly.
Covariance is built into this construction; agreement does not independently
determine the response to a general physical metric perturbation.

For a fully specified coupled action, tangential diffeomorphism invariance
would require 2 D_i pi_g^i_j=pi_phi partial_j phi, with the appropriate
density derivative. The tested x component obeys
pi_phi partial_x phi=pi_psi partial_x psi because z is unchanged.
This result supplies a necessary smeared boundary constraint, not pi_g itself.
It does not determine transverse/homogeneous gravitational data.

The cap extension of the coordinate change can be chosen to vanish near
the asymptotic source boundary. Invariance of the scalar c-reference term
still assumes covariant transport of its regulator, measure and reference;
this calculation has not proved the renormalized coupled measure exists.
Nonzero fixed joining phi already gives mean stress at zero insertion
source. Thus its coupled background saddle can differ at order G from
the reference AdS geometry used for this leading scalar computation.

Internal reviewer Epicurus independently checked the signs, density factors,
regularity, invertibility, and limits of the gravitational interpretation.
This is internal AI review, not external specialist validation.

## Next independent action test

Do not merely repeat a coordinate identity. Evaluate the actual minimal
stress volume pairing independently on z in(.2,.8), x in(-.6,.6),
y in(-T,0), T=.4. Take xi^x=v(z,x)h(y), where h is zero near -T and
h(0)=1. Let rho(s)=chi(s_y) integral J(b)a_b Gaussian_ell(s-b) db,
W(X)=integral rho(s)L_D,s(X) ds, and u the physical scalar profile.
The conditional mean cross stress is delta T=-2sqrt(2) B(W,u).
For this conformal metric and xi^z=0 the action integrand is

    -1/2 sqrt(g) delta T^ab (Lie_xi g)_ab
    =-z^-1 [delta T_zx h v_z+delta T_xx h v_x+delta T_yx v h'].

Direct bulk integration should give

    -integral_join z^-1 delta T_yx v
      =-delta_phi I1=+1.0792329271963675e-7,

up to declared numerical errors. This follows from interior stress
conservation and the outward upper ket normal n=z partial_y. It has NOT
yet been numerically evaluated. The separately conserved fluctuation sector
has zero mixed join flux and hence zero integrated pairing, not necessarily
a pointwise zero integrand. Regulator/source/contact support must remain
outside this compact bulk variation or be included explicitly.
The reviewer independently confirmed this next-test sign and coordinate form.

Even successful volume/boundary agreement would not construct the coupled
gravitational inverse, select the actual state, or complete modular/QES/matter
entropy. Those remain the objective; no novelty or order-G completion claim.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_join_ward.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_ward.py'
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_pullback.py'
