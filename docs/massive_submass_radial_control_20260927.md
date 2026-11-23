# Submass Scalar Radial Pilot

## Result

Nine real-frequency radial solves pass the predeclared checks. Three
fixed (mM, omegaM, ell) cases are (0.2,0.1,0), (0.4,0.2,1), and
(0.4,0.3,2). Each uses outer radius/horizon offset/outer expansion order
(60,0.01,4), (90,0.003,6), and (120,0.001,6), in M=1 units.
This is a known scalar propagation control, not a gravitational pole,
quantum stress response, observation or discovery.

The source equation and pinned PDF are recorded in
[the channel decision](finite_mass_channel_decision_20260927.md).
The source receipt is verified before calculation and copied into the report.

## Boundary Derivation

Write v=du/drstar, f=1-2/r, and
V=f*(m^2+ell*(ell+1)/r^2+2/r^3). The bulk system is
du/dr=v/f, dv/dr=(V-omega^2)*u/f.

For the decaying infinity solution set q=u'/u. Its radial Riccati equation is

```
f^2*(q'+q^2) + f*f'*q + omega^2 - V = 0
q = -k + p/r + O(r^-2)
k = sqrt(m^2-omega^2)
p = (2*omega^2-m^2)/k
```

The higher coefficients follow by power matching. Thus the solution includes
exp(-k*r)*r^p, not just a flat-space exponential. The arbitrary outer
amplitude is set to one and removed by horizon normalization.

At the horizon use u_s=exp(s*i*omega*rstar)*F_s(r-2), s=+1,-1,
with F_s(0)=1. Its equation is
f^2*F_s''+(f*f'+2*s*i*omega*f)*F_s'-V*F_s=0.
The coefficient at order n has divisor n^2/4+s*i*omega*n.
Six coefficients seed both travelling solutions. The tortoise convention
is rstar=r+2*log(r/2-1), so reported phases have a fixed origin.

## Controls And Limitations

The decaying solution is integrated inward and decomposed into the two
horizon solutions. Division by the outgoing-from-horizon coefficient gives
unit incident radial amplitude. Separately integrate both horizon solutions
outward and compare their reconstructed combination at r=3.

- Maximum direction mismatch: 2.263e-11, below 2e-7.
- Boundary-variant mode differences at r=3: below 1e-10, below 2e-6.
- Unit-reflection modulus error: at most 4.45e-16, below 1e-10.
- Sampled net flux divided by omega: below 1.14e-16, below 1e-9.

The mode-difference norm uses max(1,norm(mode)) as denominator, so these
are scaled absolute errors for the small modes, not uniformly relative
errors. Floating-point agreement is not a rigorous error bound.
Reflection and zero flux follow automatically for a real decaying solution;
they do not independently certify the outer boundary. Both integrations
share the same radial ODE and library. Only three cases are tested, with
no certification near omega=0, omega=m, or at large ell.

Three unit tests check the analytic long-range exponent, invalid frequency
channels, and conjugate horizon waves with their conserved incident flux.
No full-suite claim. No new download or package installation.

Crucially, unit radial incident amplitude is NOT Klein-Gordon quantum-mode
normalization. The latter must be derived before forming any Wightman or
stress correlator. No state occupations have yet been applied.

## Next Gate

Derive the Klein-Gordon normalization and axial stress angular projection
from the stated mode convention. Keep the external gravitational ell
distinct from both internal scalar angular momenta. A separated-point
stress calculation must include all allowed scalar pairs; these three
pilot modes do not constitute that sum. Full retarded contact terms,
renormalization, conservation, mean backreaction and pole continuation
remain missing. Do not expand radial grids before the projection is defined.

## Reproduction

```
python3 -m unittest discover -s tests -p test_massive_submass_radial_control.py -v
python3 scripts/massive_submass_radial_control.py
```

Report: `data/derived/massive-submass-radial-v1/report.json`.
It retains each variant, thresholds, source receipt and script hash.
