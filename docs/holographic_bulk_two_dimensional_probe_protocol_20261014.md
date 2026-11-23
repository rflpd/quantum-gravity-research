# Two-Dimensional Curved Probe Protocol

Evaluate actual source centers in x,y, with both-cap reflection and ell=.16,
radial exponential comparator epsilon=.005. Probe sigma=exp[-(x^2+y^2)/(.5)]
(equivalently radius L=.5). Keep identity-only and candidate curvature
reference responses separate. No physical reference is selected.

Use 2D FFT Duhamel delta L=-{sigma,Delta}. Covariance pairing is
4 sum w int sigma [f Rf+f(-Delta)Jf-grad f dot J grad f], with the
previous radial R,J multipliers and f=chi H delta_b. Reference derivative
is -4 c_R sum w int (Delta sigma)f^2. The factor4 already includes caps
and bilinear symmetry. Do not add another transverse momentum integral.

Run source12,size193,L10,time16 baseline; size257 spatial refinement;
source16 quadrature refinement; y-only comparator at source12,size257
against the prior mixed-representation calculation. Target relative
changes <1e-3 for preliminary acceptance. Failures remain recorded and
require refinement, not threshold changes. Vary box/time before claiming
full numerical control. Two analytic heat tests cover uniform scaling
and a resolved nonuniform plane-wave mixing coefficient.

This remains a probe pairing, not a full trace field or gravitational
boundary tensor. Full 2D mode data, Ward/reference/embedding partners,
infrared domain and bulk solve remain required. Frozen earlier reports
are not changed. Preserve new runs as evidence even if gates fail.
