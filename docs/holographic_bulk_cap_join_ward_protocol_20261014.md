# Compact Actual-Source Join Ward Protocol

For the previously fixed profile and ell=.16, use a join diffeomorphism
f_e(z,x)=(z,x+e v), where v=x(1-((z-.5)/.3)^2)^4(1-(x/.6)^2)^4
inside z in(.2,.8), x in(-.6,.6), and zero outside. Its extension into the
cap can vanish near the asymptotic source boundary. The implemented vector
helper is only evaluated on this interior; it is not a global bump API.

Because z is fixed, both the physical field and canonical psi pull back
without a field-rescaling correction. In the flat join pairing the source
kernel transforms B_e=(1+e partial_x v) B(z,x+e v). At fixed psi,

    delta_g I1=sqrt(2) integral J a integral [partial_x(vB)] psi,
    delta_phi I1=sqrt(2) integral J a integral B v partial_x psi.

Their sum vanishes by compact integration by parts. Independently evaluate
the metric term by centered finite differences of B_e at step1e-4.
The sign is for I1=-partial_lambda log Psi. This is a scalar functional
identity under a specified covariant pullback, not a solved gravity action.

Use source_grid(ns,2ns) and the prior profile source mean a_b. Integrate the
effective source rho(s)=chi(s_y) integral J(b)a_b Gaussian_ell(s-b) db.
Boundary integration x in[-4,4], y in[-6,-GAP] plus[-GAP,-GAP/2], using
Gauss-Legendre order nb on the first intervals and32 on the transition.
The actual source support is strictly inside these windows; discarded heat
tails remain a separate error, not a claimed certified total bound.

Run(ns,heat,nb,join)=(32,48,96,24),(48,48,96,24),
(48,72,128,24),(48,72,128,32). Require scalar relative refinements<1e-5,
balance relative error<1e-6, nonzero scalar pairing>1e-9, and relative
balance error>.01 when the determinant Jacobian is omitted. Preserve failures.
Source and heat helpers remain frozen. The conditional normalization/reference
term is invariant only with covariant measure/reference transport; that is a
premise here, not a tested regulator-renormalization claim.
