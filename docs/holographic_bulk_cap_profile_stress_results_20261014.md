# Actual Conditional Profile Stress and Scalar Momentum

## Decision and retained failed gate

The actual regulated source, evaluated with a nonzero smooth joining-field
profile, produces nonzero conditional mixed stress at the ket time boundary.
The source and smearing refinements pass, but the preregistered requirement
that omitting the mean term change the total stress norm by more than1%
FAILS at both points: the fractions are0.590899% and0.797524%.
The threshold, profile amplitude, and frozen report were not changed.
This is a failure of that effect-size criterion, not a failure of the KG
equation or evidence for a physical inconsistency. Its small overall norm
does not justify removing the only contribution to the tested mixed component.

Report: `data/derived/holographic-bulk-cap-profile-stress-v1/report.json`.
SHA256: 7855dcd05b21ebe6b5a3d9d2bf8a13ad3ea03e19e7dc43bc2d3249373b278a60.
Full replay matches all values and five provenance inputs, then intentionally
exits1 because the original effect-size gate remains failed. Three other
gates pass. Three profile/gradient/KG/normalization tests and two supplemental
momentum tests pass. No full-suite, full error certificate, or entropy claim.

## Actual continuum data

See the frozen protocol for the harmonic image-pair profile a=.7,t=.8,
source quadrature and heat width ell=.16. Coordinates are(z,x,y); matrix
indices use precisely that order. No reflected-bra factor is inserted.
The flat canonical profile psi decays as r^-2 on the join and is regular
at z=0; the physical phi=sqrt(z)psi has a different asymptotic power.

At the interior point(.4,.2,-.3), source32->48 changes the total tensor by
3.317e-9 relative; smearing48->72 changes it by3.249e-15 relative.
At the join point(.4,.2,0), corresponding changes are4.866e-9 and4.037e-15.
These are empirical local refinements, not uniform or certified total errors.
The plateau Gaussian integral is truncated at ten standard deviations;
the omitted Gaussian probability alone is not a stress-error certificate.

At the join, the fluctuation contribution has zero mixed components.
The source-linear mean cross contribution gives

    delta_lambda T_yx = -2.4758636306848383e-6,
    delta_lambda T_yz =  1.5628889168698040e-5.

The conditional field leg and its z/x derivatives vanish exactly there,
but its coordinate y derivative does not. For an unsmeared ket source s,

    q_s=partial_y L_D,s|0
       =6 z^(3/2) s_y/[sqrt(2pi)(z^2+(x-s_x)^2+s_y^2)^(5/2)]<0.

The source mean a_b is positive for the chosen profile and nonnegative
smearing/source. Hence integral J a_b q_b is strictly negative; the mixed
component is not explained by a cancellation-sensitive numerical residual.
At x=0 the profile's x symmetry would force T_yx=0; the test is off-axis.

## Canonical boundary map

On the upper ket join, n=z partial_y and sqrt(gamma)=z^-2. Momenta are
densities with respect to dz dx. The conditional mean response is

    delta_lambda u_phi(X)=-sqrt(2) integral_ket J(b) a_b L_D,b(X) db,
    delta_lambda pi_phi=-sqrt(2)/z integral J a_b q_b,
    delta_lambda pi_psi=sqrt(z) delta_lambda pi_phi.

The time-Poisson adjoint kernel is B_b=-q_b/sqrt(z). It can independently
be obtained by a source-normal derivative of the spatial Dirichlet image
of the flat time-Poisson kernel. Therefore, with Q=B*JB and join pairing
in the canonical flat measure,

    delta_lambda pi_psi=sqrt(2) Q phi_psi.

This is the continuum counterpart of the earlier Gaussian action derivative,
not a different source convention. At fixed join, tangential mean variations
vanish. For i=x,z the mixed stress identity is

    delta_lambda T_yi/z
       =delta_lambda pi_phi partial_i u_phi
       =sqrt(gamma) delta_lambda T_ni.

The supplemental test independently differences the time-Poisson kernel to
check its adjoint sign and factor. It then integrates the conditional normal
response at source32/smearing48 and compares the momentum/stress identity
against the saved source48/smearing72 tensor (relative tolerance1e-7).
This shares the source/leg implementation; it is not an independent solver.
Both supplemental tests pass, without modifying any frozen report input.

## Scope and physical next step

Internal reviewer Kuhn checked the KG reduction, image normalization, field
regularity, sign of q, minimal stress coefficients, coordinate versus unit
normal, and scalar canonical map. This is internal AI review. The profile
and local action derivations do not rely on a newly asserted literature claim.

These are ONE-SIDED CONDITIONAL KET quantities at fixed scalar join data.
They do not imply nonzero momentum for the sewn reflection-symmetric state.
The join-weight response, gravitational geometry average, and renormalized
edge/contact terms still need to be included. Do not impose vanishing
conditional canonical momentum merely because the sewn state is symmetric.

NEXT use this actual conditional momentum source in the coupled cap boundary
variation and tangential constraint, retaining source/reference transport.
Identify the gravitational functional derivative or an explicit obstruction,
with its boundary conditions and measure, before selecting a homogeneous
metric solution. A local scalar stress check does not establish the full
gravitational wavefunctional, modular contour, QES term, or missing matter
entropy. The full objective remains active.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_profile_stress.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_profile_stress.py'
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_profile_momentum.py'

The first command must exit1 after matching the frozen failed report.
