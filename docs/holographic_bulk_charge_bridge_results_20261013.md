# Integrated charge bridge and a necessary wall correction

## Conventions and derivation

Use g=z^-2(dz^2+dx^2-dt^2), G positive, q_ij=z^2 h_ij,
radial gauge, t=0. Write Pi_ij=partial_z q_ij; Pi is NOT canonical
TIME momentum. First-order spatial scalar curvature, checked directly
from Christoffel symbols, is

    delta R_slice = z*partial_z q_xx - z^2*partial_z^2 q_xx.

Background time extrinsic curvature vanishes, so its quadratic terms
do not enter the linear Hamiltonian constraint. Thus, defining

    Q(z) = integral_R dx partial_z q_xx / (16*pi*G*z),
    Q(w)-Q(Z) = integral_w^Z dz integral_R dx Ttt/z.

The possible inner charge Q(infinity) must be retained. Setting it to
zero is an additional condition, not a consequence of the local source.
Q is a constraint surface flux. Identifying it with the complete
renormalized Brown-York/Hamiltonian charge requires the action and
boundary terms in the same fixed frame. We do NOT claim that here.

Independently, the Euclidean radial momentum constraint gives

    partial_y integral dx Pi_xx = -16*pi*G integral dx Tzy.

With vanishing x-endpoint flux and decay of the INTEGRATED slope at
y=infinity (pointwise decay alone is insufficient), this fixes integral Pi_xx at y=0 to
16*pi*G integral_0^infinity dy integral dx Tzy. The same-cap kernel has
Bzy=Kz*Ky. Translating the ket time center to -a, and reflecting the bra,
their sum is twice the integral of the odd shifted-time integrand over
v in [a,infinity]. For one such tail,

    I(z,a) = integral_a^infinity dv integral_R dx Kz*Kv
           = 9*z^2*(z^2-4*a^2)/(256*(z^2+a^2)^(7/2)).

This equals z times the independently computed Lorentzian excised
energy. Multiplication by -2*sqrt(2) and the actual ket source weights
therefore matches the source-normalized charges without fitting.
This is a ZERO-HEAT, integrated constraint comparison on a decaying
plane branch, not a finite-heat inversion or full Cauchy-data match.
The symbolic analytic equality also shows Q(infinity)=0 for this branch.

## Consequence for wall data

Integrating this slope with the conformal boundary condition
integral q_xx(0,x,0) dx=0 determines a necessary finite-wall value:

    integral dx q_xx(w,x,0) = -32*pi*G*sqrt(2)*sum_k weights_k P(w,a_k),
    P(w,a) = -3*w^3*(w^2+4*a^2)/(256*a^2*(w^2+a^2)^(5/2)),
    partial_w P = I(w,a), P(0,a)=0.

For positive weights this wall value is strictly positive at w>0.
It is incompatible with q_xx(w,x,0)=0 in the SAME fixed radial frame,
under the preceding decay/branch and conformal-boundary assumptions.
A wall-anchored family with the same slope differs in the integrated
constant of q_xx. A coordinate transformation, a wall displacement or
a different homogeneous branch could change the comparison; those
possibilities require explicit boundary/frame accounting, not dropping
the mismatch. We have not proved the finite-heat pilot has this limit.

This is the smallest explicit zero-heat example of why conformal
Dirichlet data cannot simply be imposed again at a finite wall. It
does not yet identify the full correction tensor or its time momentum.
Next derive the finite-heat effective wall data from the prepared state
and action, then compare the full Cauchy data and boundary charges.

## Reproduction

Run with system Python and OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1:

    python3 scripts/holographic_bulk_charge_bridge.py --verify
    python3 -m unittest discover -s tests -p 'test_holographic_bulk_charge_*.py'

The bridge report is data/derived/holographic-bulk-charge-bridge-v1/report.json.
Its checks cover curvature, Euclidean primitive, analytic charge,
independent x quadrature and source-normalized charge comparison.
The wall supplement tests the primitive symbolically, against numerical
integration, and checks the nonzero source offset at two source orders.
Neither test is an external expert review or evidence of novelty.

Five gates and full replay with five hashes pass. Six charge-pattern
tests pass, including three wall-supplement tests. The energy report
also replays and its three focused tests pass. No full-suite claim.
Maximum source-charge relative difference is 1.30e-14, an identity
check rather than a bound on the physical reconstruction error.
Bridge report SHA256:
`079152b305631c795f941ed15357e6075581e496b18c25c8e791e8652ad35ba5`.
Wall-supplement test SHA256:
`97fed85c00426fe780d45c1970628f446017869e9c13ec4e1e71b76984283f65`.

Nietzsche (01a13627-a328-7733-a10e-6063ded8cf69) independently audited
the charge bridge read-only and found no sign/factor error. It did not
run tests or review the later wall-primitive supplement. The review
emphasized that the script derives a slope from source constraints;
it does NOT sample an independently prepared metric. The mixed Einstein
equation is inherited from the existing radial argument, not rederived
by the new curvature check. The review required the integrated-decay,
inner-charge and renormalized-charge qualifications retained above.
Reviewer completed and closed. All owned calculation sessions terminal.
