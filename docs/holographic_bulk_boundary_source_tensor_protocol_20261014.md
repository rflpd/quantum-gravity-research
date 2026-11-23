# General Explicit Boundary Source Tensor Protocol

For a two-dimensional boundary metric gamma and fixed scalar J,chi,O,
define A_gamma=integral sqrt(gamma) J [exp(a Delta_gamma)(chi O)]^2,
a=ell^2/2, ell=.16. This varies the explicit preparation at fixed O,
not the metric dependence of its normal-field definition or covariance.
Transport by U=(det gamma)^1/4. At flat gamma and h=delta gamma,

    delta Lbar=-partial_i(h_ij partial_j)-Delta(tr h)/4,
    f=chi O, H=exp(a Delta), b=J Hf,
    p_t=exp((a-t)Delta)b, q_t=exp(t Delta)f,
    K_ij=delta_ij f H b/2
         +2 integral_0^a [partial_(i p_t partial_j) q_t
                          -delta_ij Delta(p_t q_t)/4]dt,
    delta A=integral h_ij K_ij.

The first term is the endpoint half-density/measure contribution; it
cannot be dropped for general probes. It reduces at a=0 to the expected
delta_ij J f^2/2. There is no use of a geometry-following reference.

Test on the periodic square[0,2pi]^2 with odd Fourier grids13 and17,
nonconstant smooth O,J,chi, and h with trace plus shear. Use20-node
Gauss-Legendre Duhamel integration. Independently form the exact varied
half-density Laplacian U^-1 partial_i(sqrt(gamma) gamma^ij partial_j)U^-1
and source A at gamma=I+epsilon h, epsilon=+/-1e-5, using matrix exponential.
Require tensor-versus-finite-difference relative error<1e-6, resolved
grid change<1e-8, and omission of endpoint relative error>.01.
The strong continuum product-rule formula is checked on the resolved
profile against the exact weak matrix variation, norm tolerance1e-10;
it is not assumed equal on all aliased grid vectors.

This is a general operator identity test on a periodic regulator, not
an evaluation of the actual compact source's renormalized boundary force.
Normal/embedding, reference, contact and counterterm contributions remain
separate required terms. Preserve all failed gates and frozen inputs.
