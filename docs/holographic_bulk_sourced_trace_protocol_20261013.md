# Sourced trace-sector action protocol

Use v=2a(s)I, a=s exp(-beta*s), s=z-wall, fixed wall>0, G=1.
Gravity is normalized by sqrt(2)*pi. Starting from the decaying metric
tail, derive Gbar=integral_loop E integral a' exp(-Qs)[2rs/Q-1/z]ds,
where Q=|u+P/2|+|u-P/2| and rs is the product of those norms.
Compare metric finite differences and direct radial quadrature to the
independent scalar response, not to a definition using Einstein stress.

With no heat and s>=epsilon, keep separately the scalar IBP endpoint Hs,
gravitational Green endpoint Hg and net Htr=Hg+Hs. Predictions:

    Htr=epsilon integral_loop (2rs/Q)exp[-(Q+beta)epsilon],
    Hs=epsilon/(wall+epsilon) integral_loop exp[-(Q+beta)epsilon],
    Htr(0)=exp(-beta*epsilon)/(8*pi*epsilon^2),
    Hs(0)=exp(-beta*epsilon)/(8*pi*epsilon*(wall+epsilon)),
    Htr(p)-Htr(0) -> -p^2/(32*pi),
    Hs(p)-Hs(0) -> 0 at FIXED positive wall.

Compare heat-minus-raw-radial trace-minus-uniform finite parts to
(-1-2L)*p^2/(64*pi), then restore the endpoint to obtain
(1-2L)*p^2/(64*pi), L=log(2)+EulerGamma/2. Retain the heat prefactor
exp(-ell^2*p^2/4) on the uniform response. Omitting its contribution
should shift the heat result by +p^2/(32*pi). No coefficients are fitted.

Freeze cases (p,beta,wall)=(0.5,3,0.04),(1,3,0.04),(2,1,0.08);
cutoffs=3e-5,3e-6,3e-7. Use angular order96, compare64 at finest.
Require both finite conversions and endpoint limit to error/p^2<3e-6;
Green identity, scalar-heat match and angular refinement <1e-7;
last-step finite difference change/p^2<3e-6; scalar endpoint difference
at finest divided by p^2<1e-6. Heat prefactor omission control must match
1/(32*pi) to1e-6 after dividing by p^2.
Metric derivative error <1e-6 relative to max(1,|prediction|); direct
radial integral error <1e-10 on the same scale. At moderate radial
cutoffs 0.02,0.1 independently integrate uniform endpoint moments and
require relative error <1e-10.

Preserve report and failures, replay and hash inputs. This tests the
trace-minus-uniform sector and separately identifies uniform endpoints;
it is not full uniform renormalization, all radial jets, physical action
at a new cutoff wall, heat/wall interchange, source-reference completion,
or actual modular/QES entropy. Exact-source convergence claims, if made,
must have analytic domination, not rely on finite Fourier samples.
