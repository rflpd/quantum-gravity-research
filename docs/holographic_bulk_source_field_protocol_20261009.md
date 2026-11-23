# Actual Source to Prepared Bulk Field: Protocol

October 9, 2026. Declared before production. This tests the leading
actual-source dictionary, not the physical metric correlator or entropy.

At X=(t,r,Y) use the source J_R already fixed by the cylinder preparation,
including both reflected sources exactly once. Integrate
F=int dYb dtau J_R [2r cosh(Y-Yb)-2sqrt(r*r-1)cos(tau-it)]^-3.
Differentiate the integrand analytically in t,r,Y. Compare F and each
first derivative independently to join.source_jet at order96, without
fitting or an additional normalization. Check cylinder96 against128.

Sample X=(.06,1.95,.5),(.2,2.4,.35),(-.1,1.7,-.2).
Use exact-support tau panels at orders20,32 and source-Y Gauss orders
80,128 independently: (80,20),(128,20),(80,32),(128,32).
The Y interval is the previously derived exact enclosing support.
Each component's relative tolerance is 1e-5, denominator floor1e-20.
Nonzero-time samples avoid testing a symmetry zero by relative error.
Also test X=(0,1.95,.5): time derivative and modular response must have
absolute magnitude below1e-12; use finest rules there.

An independent distributional evaluation uses causal roots. For
A=2r cosh(Y-Yb), B=2sqrt(r*r-1), R=sqrt(A*A-B*B), ell=acosh(A/B),
and W(u)=1/[4sinh^2((u+i tau)/2)], define
N=W(t+ell)-W(t-ell), S1=W'(t+ell)+W'(t-ell),
D2=W''(t+ell)-W''(t-ell). The delta-double-prime pairing gives
q_single=-pi*(D2/R^3-3A*S1/R^4+N*(3A*A/R^5-1/R^3)).
Integrate q_single against J_R using the same source rules and compare
to 2pi partial_t F and to the independent cylinder time derivative.
Shared-source agreement is an algebraic check, not source convergence.
Require relative1e-5 for both comparisons and independent Y/tau changes.

Unit checks: analytic kernel gradients against central differences;
root formula against differentiated Euclidean kernel at separated
unintegrated points; valid interior input; reflection zero. Tolerances
for these tests are explicit in the test file before production.
Save complex values, all comparisons, gates and immediate dependency
hashes. Exclusive-create report; replay must recompute all integrations.
Failures remain failures and guide a separately specified next batch.

Scope: finite sampled interior points, leading source normalization and
particular scalar only. No uniform horizon/source error theorem, physical
commutator identification, vertical-contour removal, interacting state
map, matter completion, novelty or full-goal completion follows.
