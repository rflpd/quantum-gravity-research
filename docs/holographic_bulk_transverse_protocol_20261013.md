# Nonzero-momentum transverse mixed response protocol

Prospective protocol. Goal unchanged. This is a fixed-source response in
the declared finite-wall DN/radial-contact prescription, not yet a global
physical graviton or entropy calculation.

Use the already checked pure-AdS pullback at sigma=cos(px). At wall zeta,
the graph displacement is -zeta*sigma and tangential vector is
t^x=-a*sin(px)/p, a=1+zeta^2*p^2/2. Keep J and cap fixed in new coordinates.
The induced compact metric varies by hxx=-zeta^2*p^2*sigma, hyy=2*sigma.
Do not replace this by its leading boundary metric before UV subtraction.

For k-l=(+/-p,0), r=|k|, s=|l|, u=-zeta^2*p^2/2,

    delta Lbar_kl=[2u*kx*lx+2ky^2+(u+1)*p^2/2]*sigma_kl,
    delta D_kl=[-zeta*(rs-k.l)-(r+s)/2
                 +a*(kx+lx)^2/(2*(r+s))]*sigma_kl.

Use the stable heat divided difference and both heat legs. At r+s=0
the tangential term is its zero limit. Production p is strictly positive.
Independent tangential transport predicts
delta F_perp=delta F_graph-a*F_cos, where F_cos integrates the unvaried
profile trace with actual J*cos(px). Its proof uses the half-density
generator T=t.partial+(div t)/2, fixed scalar J, and t.partial chi=0.
It is a source-force Ward channel, not the full Ward tensor.

Production actual source: p1,zeta.04, ell .16,.08,.04, length64,n32768,
513 source positions,128/256 source quadrature, transverse order144.
Compare source96/192,257 positions, order96, and length128/n65536 on257
positions. Use the frozen graph report as a genuinely separate stored
component calculation, with hashes. Normalize raw cross/refinement errors
by max(1,sum absolute graph components); threshold1e-5. Report absolute
box differences of subtracted totals, without a residual-resolution gate.

Direct Fourier-profile checks at p=.5,1,2, distance.3, ell.16 compare the
full transverse trace with freshly evaluated graph-aF. Relative-to-raw
threshold1e-5. The actual source result is not a representative profile.

Independent finite-matrix tangential test: symmetric Fourier cutoffs m5,8,
ell.7, J=1+.2cos(x)+.15cos(2y), chi=.75+.2cos(y), t=-sin(x).
Conjugate H,D by exp(epsilon*T), keeping J,chi fixed. Check central
differences at .001,.0005 against the commutator derivative (<1e-5
normalized error), exact trace Ward identity (<1e-10), and continuum
source-force coefficient at the fine cutoff (<1e-7). This tests a smooth
periodic control, not the actual cap or continuum inverse.

UV subtraction per Jcos is the archived graph divergence minus
a/(8sqrt(pi)*ell^3), in the same mu=1 scheme. Its full-plane finite
heat-removed limit is unchanged and proportional to zeta*p^4*log(p).
Do not fit finite coefficients or infer full primary-scheme completion
from its vanishing as zeta tends to zero. The old full-suite failure is
preserved. All scripts, tests, protocol and used reports are hashed.
