# Radial Wall Removal Protocol

Keep L=3,T=4,ell=.16 and physical source/metric perturbation fixed.
Replace the wall harmonic factor by P_E=exp(-Ez), P'_E=-E exp(-Ez).
Use existing weighted form and all coupled y modes. Here Z in the
integration helper is an integration endpoint, NOT a wall, for decaying
runs. Preserve the original wall factor for comparison runs.

Base modes/orders: (mx,my,radial,source,projection)=(56,128,192,64,384).
Run walls Z=3,6,10; decaying integrations R=8,10; independently refine
the R=10 radial order to256, x modes to76 and y modes to160.
Require wall10 versus decaying10 and all independent decaying changes
below0.001. Earlier walls are diagnostics, not gates.

For each normalized bottom datum, Parseval gives at z>0:
||grad Pf||^2=2 sum E^2 exp(-2Ez)|f_E|^2.
Since (Ez)^2 exp(-2Ez)<=exp(-2), the weighted form tail is bounded by
||f||^2 integral_R^infinity [exp(-2)+1/2+z^2/2] exp(-z^2) dz.
Using integral_R^infinity exp(-z^2) dz<=exp(-R^2)/(2R), a bound is

    B(R)=exp(-R^2)*[R/4+(exp(-2)+3/4)/(2R)].

The exact source obeys ||f_b||^2<=1/(4*pi*ell^2). Both-cap source mass
is <261 by the conservative cap-clock source bound. Thus the absolute
response tail is at most 261*B(R)/(2*ell^2), independent of mode count.
This bounds integration tail only, not quadrature or source errors.
No infinite lateral-volume or full entropy claim is permitted.
