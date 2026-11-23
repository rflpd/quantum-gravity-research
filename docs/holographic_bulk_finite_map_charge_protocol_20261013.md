# Einstein charge forms for the total finite map

Continue the actual-source surface map, not the older different vector.
Coordinates(t,z,x), g=z^-2 diag(-1,1,1), epsilon_tzx=-z^-3, G=1.
This orientation gives positive Q_K pullback1/4 on the RT curve directed
by increasing Y. K^t=pi(R^2-t^2-z^2-x^2)/R,
K^z=-2pi tz/R,K^x=-2pi tx/R. At RT K=0.

Construct full reflected-source scalar derivatives through order3,
including F_tt,F_ttz,F_ttx by eta=it continuation. Construct gamma,dgamma,
h_part,dh_part,h_comp,dh_comp from the documented lower I,D integrals.
Evaluate separately k_[K,gamma](h_part) and k_gamma(Lie_K h_comp),
with k_v=delta_g Q_v-i_v theta and fixed upper generator inside delta_g.
Do NOT call either form or their sum the full physical surface term.
The source, field-dependent generator and oriented-boundary bookkeeping
must be separately retained in the gauge-transformation identity.

Independent checks before interpretation: full tensor h_comp-h_part=
Lie_gamma g relative<1e-10; k_K(h)=h(u,u)/8 absolute<1e-11;
differentiate the independently reconstructed metric Q at step1e-4
to verify analytic deltaQ, absolute<1e-10 at Y=0,.7,2. Both real source
caps counted once. Require at least one retained even-time gamma jet
>1e-8; zero time component does not mean zero time derivative.

Surface integrations: L=4,6,8, order96, source48x96, radial24.
Refine L=8 to order64 and source64x128. Both charge coefficients must
be nonzero>1e-12, endpoint/source/surface relative changes<2e-5.
Record cancellation-sensitive differences and all failures; do not fit
the result to the preceding matter shape pairing.
