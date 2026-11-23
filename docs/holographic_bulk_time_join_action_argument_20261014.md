# Local Time-Join Action, Momenta and Constraints

## Conventions and derivation

Keep the minimal real scalar m^2=-3/4 and AdS radius one. Start with the
same action signs as `holographic_bulk_gravity_hessian_argument_20261013.md`:

    I_E,g = -integral sqrt(g)(R+2)/(16piG)
            -integral_boundary sqrt(gamma) K_out/(8piG).
    ds^2=N^2 d tau^2+gamma_ab(dx^a+N^a d tau)(dx^b+N^b d tau).
    K_ab=(dot gamma_ab-L_N gamma_ab)/(2N).

Work locally on a smooth time-boundary patch, with tangential variations
compactly supported or periodic. Radial boundaries and their corners require
separate terms. The increasing-tau unit normal points out of the upper cap.
In Gaussian normal coordinates R=R_gamma-K^2-K_ab K^ab-2 partial_tau K.
Integration by parts using partial_tau sqrt(gamma)=sqrt(gamma) K and the
outward GHY term removes the endpoint derivative. Restoring lapse and shift:

    I_E,g = integral N sqrt(gamma)/(16piG)
              [K_ab K^ab-K^2-R_gamma-2].
    I_E,m = integral N sqrt(gamma)/2
              [(partial_n phi)^2+|D phi|^2+m^2 phi^2].

The canonical momenta are densities conjugate to gamma_ab and phi:

    pi_E^ab = sqrt(gamma)/(16piG)(K^ab-K gamma^ab).
    pi_phi = sqrt(gamma) partial_n phi.

At the lower endpoint, reverse the increasing-time endpoint sign, or use
its own outward normal consistently. On background AdS with zero shift,
N=1/z, sqrt(gamma)=1/z^2, phi=sqrt(z)psi, fixed background z gives
pi_psi=sqrt(z)pi_phi=partial_tau psi. This field-chart statement is not a
general metric-dependent canonical transformation.

## Lapse and shift must be varied before gauge fixing

Holding gamma, dot gamma, shift, phi and dot phi fixed gives

    G_nn=(K^2-K_ab K^ab-R_gamma)/2,
    T_nn=[(partial_n phi)^2-|D phi|^2-m^2 phi^2]/2,
    delta(I_E,g+I_E,m)/delta N
      =sqrt(gamma)/(8piG)[G_nn-1-8piG T_nn].

For shift variation, delta K_ab=-(D_a delta N_b+D_b delta N_a)/(2N).
Integrating by parts on the slice, including the scalar action, gives

    delta I_E/delta N^b = 2 D_a pi^a_b - pi_phi partial_b phi.
    D_a(K^a_b-K delta^a_b)=8piG (partial_n phi) partial_b phi
       at stationarity.

Here D acts on a weight-one tensor density in the first equation. The
discarded tangential boundary term is -2 integral_boundary n_a pi^a_b delta N^b;
it must be restored at an actual edge. Reflection symmetry or radial metric
derivatives cannot substitute for these action-derived time constraints.

## Verification and limits

`tests/test_holographic_bulk_time_join_action.py` has four passing tests:
gravitational momentum from a velocity finite difference at an off-diagonal
metric; combined lapse variation; scalar field-chart conversion; and an
integrated shift variation on a periodic two-dimensional slice. The shift
test uses varying lapse, nonzero shift, nonconstant velocities/scalar, and
spectral spatial derivatives. Omitting the scalar shift term fails its
negative control. It tests a constant spatial metric, not the general curved
slice covariant derivative or edge terms. These tests differentiate the
reduced action; they do not independently test full EH+GHY reduction.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_time_join_action.py'

Internal reviewer Feynman independently checked the action, lapse, momentum,
and shift signs. No external expert review has occurred.

For a weight exp(-I_E+iS_L), contour stationarity requires the sum of
-delta I_E and i delta S_L boundary terms to vanish after transporting
outward-oriented variations to common join variables. This general rule does
not fix the actual contour, counterterms, corners, or allowed boundary data.

NEXT: derive the regulated coupled cap's boundary variation, including
geometry-weight response, and its source-supported constraint/edge terms.
Specify the actual contour and admissible boundary conditions before choosing
a homogeneous metric mode. Then compare induced metric AND canonical time
momentum to the published state's preparation, with all renormalized boundary
terms retained. Only a successful match licenses the modular/QES and missing
matter work. No full physical state, order-G entropy, or novelty claim follows
from these local classical identities.
