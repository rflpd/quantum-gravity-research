# Metric Boundary and Quantum Contact Protocol

October9,2026. Before production. Test whether classical mixed-boundary
substitution can discard quantum contacts, and evaluate the particular
metric's finite-boundary canonical response. Not a full metric solution.

Use outward n=-z partial_z, K=+Lie_n gamma/2 and
B_ij=(K_ij-K gamma_ij+gamma_ij)/(8piG). Define B by +2 times the
covariant-boundary-metric derivative of the stated Euclidean action.
Check this sign with a radial warp-factor action reduction. For h=-kHF,
k=3G/sqrt(2), derive B and its Codazzi relation to canonical matter flux.
Use the previously established F_J expansion to extract the leading
source contact. Test a candidate intrinsic J R counterterm in the SAME
variation convention, retaining its trace/divergence residual. Exact
symbolic residuals must vanish for identities; do not tune entropy data.

Independently differentiate the nonlinear finite-metric extrinsic curvature
at points(.8,.2,.4),(1.2,-.1,.5),(.6,.5,-.3) for single-plane-source
F=z^3/(z^2+x^2+y^2)^3, G=1. Central amplitudes2e-5,1e-5; finest relative
error against the linear formula <1e-6. This tests geometry, not an
actual source integration or invariant error bound.

Derive Robin boundary traces by differentiating its Green function at
separated radial arguments before taking one-sided wall limits.
These are OFF-DIAGONAL/FINITE-PART traces: the full differentiated Green
distribution also contains a radial delta(s-s'), which has no unrestricted
wall pullback here. Record its coefficient1; do not claim it was absent.
For those specified finite-part traces, check
G_bb-A G_dd A=-A symbolically in the constant Fourier case and with
noncommuting symmetric matrices K=[[2,.3],[.3,1.2]],
A=g[[.7,.2],[.2,.1]], g=.01,.03. Relative tolerance1e-12.
These are renormalized boundary-trace diagnostics, not positive Gaussian
covariance matrices or an existence/stability proof.

Actual-source contact smearing per coupling g:
-int J(b) average_e f(b+epsilon e/2) q(b-epsilon e/2).
Use f(w)=exp(-|w|^2), q(w)=(1+.2 Re w)exp(-.7|w-.2i|^2), epsilon
.1,.05,.025,0, angle64. Source grids(40,80),(64,128), varied jointly.
Require joint source refinement1e-6 and finest finite-split deviation
from epsilon0 below.01, decreasing as epsilon halves. The exact ring
contact is the object tested; no physical entropy interpretation follows.

Preserve frozen outputs, hashes and any failures. Full replay recomputes
symbolic, geometry and smearing checks. All metric/reference/composite
subtractions still needed for the final observable remain in the ledger.
