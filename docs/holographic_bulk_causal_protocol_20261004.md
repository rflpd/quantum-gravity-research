# Causal Continuation and Interior Modular Protocol

October 4, 2026. Frozen before implementation or numerical comparison.
The previous Euclidean inverse qualification is progress under the full
active bulk-reconstruction goal. This batch tests real-time conventions,
the actual Rindler discontinuity and the interior modular pole. Finite
oscillators alone cannot prove the constrained AdS3 SK composition.

## Fixed Conventions

Use Lorentzian signature (-,+,+), physical metric h, Sint=+(1/2) integral
h_ab T^ab, and first interaction-picture Hamiltonian HI=-(g/2) h0 T0.
Define C_AB=i<[A,B]> with operator order as written. Wightman positive
frequency continues from tau=epsilon+i t, epsilon>0.
The canonical first-order fold to test is

    partial_g C_hQ(0,s)|0 = -(1/2) integral_0^s du C_hh(0,u) C_TQ(u,s).

The integration is oriented also for s<0. Corrections to the preparation
density cancel from this first-order commutator because [h0,Q0]=0 as an
operator. This is not a general permission to discard Euclidean vertices
from Wightman functions or from interacting/dressed operator definitions.

## Finite Canonical Control

Use two truncated oscillators of dimensions 5 and 8, frequencies 1.3 and
0.8. Position q=(a+a^dagger)/sqrt(2 omega). Let A=q_h, Q=q_phi^2-I/(2omega_phi),
and H(g)=H0-(g/2) A tensor Q. These are finite algebra controls, not a
stable interacting continuum model or physical graviton-mode regulator.

Use the free vacuum and product thermal state beta=2; s=-1.1,-.3,.3,1.1.
Compare central derivatives at g=1e-4 and 5e-5 against the oriented fold
with 80-point Gauss-Legendre integration. Use absolute tolerance 1e-7.
Repeat the commutator with the interacting finite-matrix ground/Gibbs
state: its derivative must agree under the same tolerance. Omitting the
minus sign or half-vertex must fail with difference above 1e-6.

At s=0, the ground-state Wightman derivative of <A Q> is nonzero, while
the fixed free-state derivative is zero; require difference above 1e-3.
This preserves the Euclidean-preparation contribution where it belongs.

## Actual AdS Rindler Kernel

At bulk (t,rho,Y), rho>1, and boundary spatial point y=0,

    A=2rho cosh(Y), B=2sqrt(rho^2-1),
    f_E(t;tau)=[A-B cos(tau-i t)]^-3.

For relative Lorentzian time t-s and D=A-B cosh(t-s), the scalar causal
prepotential is pi sign(t-s) delta''(D). The Q mixed metric is
3G(nabla nabla-g) applied to it; unit T2 divides once by sqrt(2).
No source-insertion minus sign is added to this vacuum mixed correlator.

With w_tau(s)=1/[4sinh^2((s+i tau)/2)], let
r(d)=acosh((A-d)/B), R(d)=sqrt((A-d)^2-B^2). The causal root pullback is

    I=-pi d_d^2{[w_tau(t+r(d))-w_tau(t-r(d))]/R(d)} at d=0.

Compare it to 2pi partial_t f_E=6pi i B sin(tau-it)/[A-Bcos(tau-it)]^4.
Use (rho,Y,t,tau)=(1.2,.4,0,.7),(2,-.3,.2,1.2),(3,1,-.4,2.2),
60 digits, scalar relative tolerance1e-30 and the full covariant Hessian
relative tolerance1e-25. Use the actual Rindler Christoffel symbols.
This is an interior equality away from the horizon, not the surface term.

Independently integrate the regulated discontinuity over d in
(-infinity,A-B), using

    pi delta_epsilon''(d)=2epsilon(3d^2-epsilon^2)/(d^2+epsilon^2)^3.

The smooth pullback simplifies to
-i B sin(tau-it)/[A-d-Bcos(tau-it)]^2. Test epsilon=1e-3,3e-4,1e-4.
Require strictly decreasing errors and final relative error below1e-2.
Keep both tails and the upper endpoint; do not replace the integral by
its limiting derivative. An all-zero pointwise-cut answer and reversed
Wightman ordering must fail the nonzero interior comparison.

## Limits and Evidence

Continue tensor time indices and derivatives, not just a denominator.
Check sign/orientation independently, and preserve all failures.
Document the canonical joins and remaining constraint/projector gates.
No surface-distribution limit at rho=1 is inferred from interior tests.
The complete selected diagram, interacting counterterms, physical SK
composition and final order-G entropy remain open unless independently
established beyond these controls. Freeze report, source receipts, code,
tests and independent review; no coefficient fitting to replica data.

## Implementation Failure Retained

The first execution stopped before producing comparisons: the tensor
constructor used a SymPy-style callable with mpmath.matrix, which yielded
zero matrices and a zero-denominator error. The implementation now builds
an explicit nested list before constructing the matrix. No physical
formula, parameter, threshold or zero-tensor interpretation was changed.
A nonzero tensor-norm test will guard this construction.

## Prospective Actual TT Homogeneous Cut Falsifier

Added before evaluating this additional test. The canonical fold review
requires a check on the actual continued TT projector, not only finite
oscillators. The qualified complete inverse has the radial contraction

    S(r)=n^a n^b n^c' n^d' P2_ab,c'd'
        =[2cosh(r)^2-3cosh(r)+1]/[pi sinh(r)^5].

This follows from the two source terms in its checked radial ODE. At
timelike separated global-center points continue r=epsilon+i theta,
0<theta<pi. The prospective nonzero discontinuity is

    i Disc S=2[2cos(theta)^2-3cos(theta)+1]/[pi sin(theta)^5].

Use theta=.4,.9,1.3 and epsilon=1e-3,1e-4,1e-5 at 60 digits. Require
decreasing relative errors and final error below1e-6; the magnitude must
exceed1e-4. Independently continue the complete g expression and apply
(2/3)[d_r^2+6coth(r)d_r+8]g before taking its discontinuity; require
agreement with S to relative1e-40 at the finest cutoff.

If nonzero, the continued covariance is NOT a sum solely of ordinary
homogeneous Einstein TT modes. This falsifies an uncorrected mode-only
cut for this covariant kernel, not gravity, the paper's entire result,
or all conserved-source/surface cancellations. Additional constraint or
auxiliary cut data must be derived. Independent review must assess this
conclusion before choosing the next route.
