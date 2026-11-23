# Covariance Completion for the Flat Lapse Family

The nonuniform time-only metric dx^2+exp(2sigma F(y))dy^2 is flat.
With Y=y+sigma v(y)+O(sigma^2), v'=F, choose the product-AdS pullback
extension, fixed radial smear and ell. It is an exact known family,
not an arbitrary curved product extension or a determined gravitational
response to the state. Fixed coordinate scalar J and chi do not transform
along with it, so the preparation response need not vanish.

The scalar covariance pulls back as C(Y-Y'), giving, after integration
by parts, delta <f,Cf>|cov=-2<v f'+Ff,Cf> for each source and cap.
Use the same radially contact-subtracted effective covariance as the
explicit source calculation. With both caps the covariance term is
-4 sum J_b <v f_b'+F f_b,Ceff f_b>.

Independently transform the external source and cap mask into Y coordinates:
delta J=-v J', delta chi=-v chi'. Integrating the J derivative by parts
gives the full quadratic response per two caps

    2 sum J_b [F(b)<f,Cf>+2v(b)<partial_b f,Cf>
                          -2<v chi' H delta_b,Cf>].

Compare this with preparation+covariance, retaining the cap derivative.
Evaluate(source,size,length,timeorder,korder)=(16,513,10,16,64),
(24,769,10,24,96),(24,1077,14,24,96). Require relative balance and total
refinement<1e-3. The FFT covariance is a periodic approximation to the
full-plane kernel, while v is not periodic; only vanishing boundary tails
and box refinement can justify the plane interpretation. No exact torus
diffeomorphism claim, total error bound or regulator-removal claim is made.
The contact sector is already handled separately; no additional local UV
or finite reference subtraction is introduced. Preserve all failed gates.
