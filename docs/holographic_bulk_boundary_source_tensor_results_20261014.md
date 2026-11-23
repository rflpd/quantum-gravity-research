# Explicit Boundary Source Metric Tensor

## Result

The general explicit metric derivative of the finite-heat source now includes
both heat-leg and endpoint measure terms, for fixed scalar J,chi,O. This
extends the existing gap-supported lapse identity, whose endpoint term
vanished by support. It does not replace the physical covariance derivative
or identify the renormalized gravitational boundary force.

Periodic spectral benchmark, grid13:

    tensor prediction = 4.916450507624934,
    exact metric finite difference = 4.916450508751780,
    endpoint contribution = 4.760473320672040,
    heat contribution = 0.1559771869528941.

Maximum relative derivative discrepancy across grids13/17:2.292e-10.
Resolved grid predictions agree to approximately1.4e-15 relative.
Omitting the endpoint gives96.8274% relative error in this chosen benchmark.
This percentage is not an estimate for the actual cap or an entropy result.
All four gates, two focused tests, and full replay with three input hashes
pass. No production failure occurred.

Report: `data/derived/holographic-bulk-boundary-source-tensor-v1/report.json`.
SHA256: 2952ede5dd7544a4066b04d16a1ef609b5a18d4af1431dfb533e0ef6e3618020.

## Derivation at the flat boundary

For A_gamma=integral sqrt(gamma) J [exp(a Delta_gamma)(chi O)]^2,
a=ell^2/2, define U=(det gamma)^1/4 and Lbar=U Delta_gamma U^-1.
For h_ij=delta gamma_ij at flat gamma,

    delta Lbar=-partial_i(h_ij partial_j)-Delta(tr h)/4,
    delta(U chi O)=(tr h)chi O/4  at fixed scalar O.

The second term in delta Lbar is a multiplication operator. Write
f=chi O, H=exp(a Delta), b=J Hf, p_t=exp((a-t)Delta)b,
q_t=exp(t Delta)f. Duhamel differentiation and integration by parts give

    delta A=integral h_ij K_ij,
    K_ij=delta_ij f H b/2
          +2 integral_0^a [partial_(i p_t partial_j)q_t
                           -delta_ij Delta(p_t q_t)/4] dt.

Symmetrization includes1/2. The endpoint is fHb/2, not in general
J(Hf)^2/2. At a=0 it becomes delta_ij J(chi O)^2/2, as required.
The numerical oracle recomputes the exact varied metric determinant,
inverse metric, half-density Laplacian and matrix exponential. It does
not finite-difference the derived tensor expression. Fourier product
rules hold on the chosen resolved smooth functions, not on arbitrary
aliased lattice vectors; the test explicitly checks that distinction.

## What is held fixed matters

The source above holds J as a scalar. Holding the coordinate density
j=sqrt(gamma)J instead gives an additional term

    K_ij|fixed j = K_ij|fixed scalar J-delta_ij J(Hf)^2/2.

One cannot exchange these prescriptions while claiming unchanged metric
boundary data. With the established action convention and a separately
varying normal-field operator O,

    delta [lambda(A-r)/sqrt(2)]
      =lambda/sqrt(2) [integral h_ij K_ij
                       +2 integral chi H b delta O-delta r].

This is the action-insertion sign. A log partition-function response has
the opposite insertion sign. The quantum covariance response is separate;
do not count it once via a stress insertion and again via a total derivative.

For a regulated covariance C of O at the flat base, the expectation of K
is obtained by Wick contraction, not by plugging a classical profile into
the final gravitational problem. Let C_f=chi C chi,
P_t=exp((a-t)Delta) J H, Q_t=exp(t Delta). Then

    <f H b>(x)=diag[C_f H J H](x),
    <p_t q_t>(x)=diag[P_t C_f Q_t^T](x),
    <partial_i p_t partial_j q_t>(x)
       =diag[partial_i P_t C_f Q_t^T partial_j^T](x).

Insert these into the displayed K, retaining regulators before coincident
limits. These contraction formulas have not yet been evaluated for the
actual source and independently radially smeared covariance.

A fixed scalar-bilocal reference agreeing with C at the base can cancel
the explicit contracted source variation under its declared transport;
it does not cancel the physical covariance derivative. A fixed total
reference instead has delta r=0. A local UV reference has its own local
metric derivative. These agree neither as gravitational actions nor as
boundary forces just because they normalize the same fixed-background state.
No reference scheme has been switched to obtain a desired response here.

The radial contact term also requires care: a covariant identity kernel
changes its scalar-coordinate representation with the measure. Cancelling
its complete variation using the declared identity-contact subtraction
does not permit deleting only the heat or endpoint part in isolation.
Normal displacement, scalar normal momentum, and radial-smear transport
remain in the full boundary calculation.

## Review and next step

Internal reviewer Socrates independently derived the tensor, its factors,
the fixed-scalar versus fixed-density distinction, and the delta O/reference
terms. The review confirms compatibility with the older lapse identity.
This is internal AI review, not an external or novelty assessment.

NEXT evaluate the contracted tensor for the actual cap source at the declared
radial and heat regulators, with the existing reference/contact prescription
carried explicitly. Assemble its normal/embedding and counterterm partners
before imposing the gravitational boundary condition. Reuse the accepted
Euclidean TT inverse plus the trace reduction only on this combined source
and domain; test the resulting induced curvature rather than a trivially
vanishing reflection-join momentum. No full boundary force, selected metric,
modular/QES term, or order-G entropy sum is claimed by this operator test.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_boundary_source_tensor.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_boundary_source_tensor.py'
