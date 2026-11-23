# Cap-preserving local Lorentzian stress

Use unit-normalized AdS3 scalar boundary leg
K=(z/D)^(3/2)/sqrt(2pi), D=z²+(x-bx)²+(it-by)², continued from t=0
with ket by<=-d. Smear each leg with the two-dimensional Gaussian and
the existing ket cap filter, then square; do not coherently sum source
centers before squaring. The reflected bra contribution is the complex
conjugate at real spacetime points. For null n=(1,0,1) in(t,z,x),
DnK=3K*(t+i by-x+bx)/D, Tnn=-sqrt2 integral J(DnK)^2 over both caps.

At ell=0 compare to -C/(16pi) Dn²F, C=3/sqrt2,F=(z/D)^3,
the established hpart/(16pi) Einstein source. Direct finite differences
of F at a single separated point must agree to relative<1e-5.

For actual source points(t,z,x)=(0,.2,.1),(.15,.2,.1),(.4,.3,-.2),
ell=.04,.02,.01, use source48x96 and Gaussian Hermite40 in each source
coordinate. Compare source32x64 and Hermite24 separately. Relative errors
normalized by max(abs(target),1e-8) must be<1e-4. Require finest cutoff
error<.03 and smaller than coarsest. Record norm-error/ell² but do not fit
a convergence exponent. If a gate fails retain its report.

Analytic proof must justify uniform source-derivative bounds on compact
real bulk sets z>=zmin>0, including the cap transition and branch choice.
It may establish local Ck stress convergence, not uniform horizon,
asymptotic-boundary, infinite boost, metric inverse, or entropy convergence.
Use exclusive report with input hashes, replay and independent review.
