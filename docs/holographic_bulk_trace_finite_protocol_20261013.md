# Nonuniform trace-channel finite conversion

This independently tests the other scalar tensor polarization E=I with
a=s exp(-beta*s), minimal scalar, fixed induced metric. Compare p to p0
before integration to cancel uniform power divergences. For q=rplus+rminus+beta,

    d_p=2*rplus*rminus/q^2-(1+beta*zeta)*E1scaled(q*zeta)+beta/q.

The radial-cutoff kernel instead uses
2*rplus*rminus*exp(-q*eps)*(1+q*eps)/q^2
 -(1+beta*zeta)*exp(-q*eps)*E1scaled(q*(zeta+eps))
 +beta*exp(-q*eps)/q.
Subtract the identical p0 kernel inside the angular integral. The
p-dependent radial-IBP endpoint difference tends to zero; it is not
legitimate to omit the nonzero endpoint from either separate full trace.

The log coefficient of the difference is -p^2/(32pi). The heat difference
also contains (exp(-ell^2*p^2/4)-1)*F0(ell). Retain it: its finite limit
is -p^2/(32pi). Prediction for the finite heat-minus-radial difference:
(1-2L)*p^2/(64pi), L=log2+EulerGamma/2.

Production: p=.5,1,2 at beta3,zeta.04 plus p1,beta1,zeta.08. Cutoffs
.00003,.00001,.000003,.000001,.0000003. Angular order96 versus64 at
finest. Stabilize all q-q0 differences; E1scaled differences use direct
values for argument<5 and a positive Laguerre integral otherwise.
Radial domains/tolerances follow the trace-free finite test.

Gates: finest prediction error<3e-6*p^2; finest angular change<1e-7*p^2;
last cutoff change<3e-6*p^2. Focused tests compare the stable kernel with
direct moderate-momentum subtraction, verify the E1 difference by an
independent integral, and verify the high-momentum shift -p^2/16.
No fitted coefficients or completed general variational principle claim.
