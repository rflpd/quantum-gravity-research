# Nonuniform Actual-Source Preparation Contraction

Fix ell=.16, exponential radial width e=.04, actual cap source weights,
and scalar J,chi,O. Vary g_yy=exp(2sigma F(y)), g_xx=1 with
F(y)=exp(-y^2/(2*.5^2)). This even nonuniform lapse overlaps both source
caps. It is independent of x, permitting the exact spatial-momentum
integral to be performed first; it is not the previous uniform Weyl probe.

For each source center define f_b=chi H_y delta_b. The transverse x heat
factor remains exp(-ell^2 k^2) for the quadratic form because delta Lbar
has no x derivative in this family. Use the effective covariance

    Ceff(q)=integral_0^infinity dk/pi exp(-ell^2 k^2) C_e,fp(sqrt(k^2+q^2)).

At fixed physical O, explicit heat response is4 sum_b J_b <delta f,Ceff f>,
and endpoint response2 sum_b J_b <F f,Ceff f>. These include both caps;
there are no ket-bra cross-source products. Construct delta H by Duhamel
using the exact weak spectral half-density derivative
-.5(F Delta_y+Delta_y F)-partial_y F partial_y.

The identity-contact effective covariance is(pi/e)/(2sqrt(pi)ell).
Record its heat and endpoint terms separately. Its scalar-coordinate
covariance variation cancels the endpoint term; its declared reference
variation cancels the heat term. This contact-only ledger does not compute
the physical finite covariance variation. Do not call explicit_finite the
full metric derivative or renormalized gravitational boundary forcing.

Use periodic y FFT with actual continuous source phases, holding size odd.
Base(source,size,length,timeorder,korder)=(16,513,10,16,64); refinements
(24,513,10,16,64),(16,769,10,16,64),(16,1077,14,16,64),
(16,513,10,24,96). The k integral splits at1 and truncates at48.
Require all relative explicit-response changes<1e-3. Preserve box/grid
failures rather than treating the torus as the physical full plane.

A separate small finite-grid control at one spatial momentum compares
the analytic heat-plus-endpoint contraction with exact varied metric
matrix exponentials, tolerance1e-6. Require endpoint fraction>.01 and
contact-ledger absolute residual<1e-10. Contact cancellation is an
algebraic bookkeeping control, not an independent physics test.
