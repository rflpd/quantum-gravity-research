# Induced-metric raw-action bridge protocol

For a0!=0 the DN integrand minus the old raw-remainder radial expression
is a0*(2rt/(r+t)-(r+t))=-a0*(r^2+t^2)/(r+t). Adding both induced heat
legs gives the intrinsic product-family response with spectral function
f(lambda)=sqrt(lambda) exp(-ell^2 lambda). This is not the full gravitational
boundary action. Test the identity by independent radial integrations for
a=exp(-beta*s), beta1,2,4, wall=.04,.1 and unequal momenta; abs error<1e-10.

The plane momentum kernel is
-(r^2+t^2)*(r exp(-ell^2 r^2)-t exp(-ell^2 t^2))/(r^2-t^2).
Integrate the difference from p=0 before quadrature. Its only proposed
power divergence is the p-independent 1/(4sqrt(pi)ell^3); the proposed
finite remainder is +3|p|^3/256, not a local polynomial. This coefficient
comes from analytic elliptic finite parts, NOT fitting quadrature results.
If numerical evidence contradicts this prediction, retain the failed report.

At p=1 use ell=.2,.1,.05,.025,.0125, with radial adaptive integration
split at ell*p/2 and ell*p, angular orders128 and192. Require fine-cutoff
relative discrepancy from3/256 <.03 and last-step error smaller than
first-step error. Require angular refinement absolute<2e-6 on every point.
Check p=.5,2 at ell*p=.05 for cubic homogeneity to relative1e-8.
Independent review must challenge UV subtraction, sign, nonlocality and
the distinction from a full physical failure. Preserve all inputs/replay.
