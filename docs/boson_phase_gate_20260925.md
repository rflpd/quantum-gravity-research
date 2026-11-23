# Boson Phase Gate

## Result And Decision

Previous goal turn was progress: the chirp identity lost first-order sensitivity.
This batch confirms substantial nuisance degeneracy in one fixed physical
matched-waveform example. Do not download strain or launch a sweep to search
for this already-known correction. Neither this result nor the prior identity
is new physics; neither excludes detectable effects in other configurations.

## Reproduction

`scripts/boson_phase_gate.py` verifies the pinned SuperRad 0.3.0 wheel SHA256,
extracts only its package into a temporary directory and runs the author model.
No pip install, environment changes or table regeneration. Temporary files are
removed. Results: `data/derived/boson-phase-gate-v1/checks.json`.
Inputs fixed before execution: vector, relativistic model, matched evolution,
initial mass 60 solar masses, spin 0.7, alpha 0.15, physical+alpha units.
No source distance, detector noise or measured event is attached to this example.

Output: m=1, final BH mass 58.225283 solar masses, cloud mass 1.774717 solar
masses, tau=190903.4331 seconds. Model f=f0+a/u+b/u^2 with u=1+t/tau:
f0=159.906495795 Hz, a=-0.071323895396 Hz, b=-0.000622303728 Hz.
Three frequency evaluations determine these coefficients; 1001 times over
0<=t<=tau check the resulting curve, max error 5.69e-14 Hz.

Independently integrated phase is

    phi(x)=2*pi*tau*[f0*x+a*log(1+x)+b*x/(1+x)], x=t/tau.

It agrees with the author phase to 8.95e-8 radians. Adaptive quadrature of
the author's frequency, with carrier removed, agrees to 5.81e-9 radians at
three interior/end points. Quadrature's reported integration error excludes
floating point subtraction error. This checks the fixed matched example,
not full evolution, all masses, or astrophysical truth.

The unfitted quadratic contribution at tau is -373.22095 radians. Fit a simpler
phase c0+c1*x+c2*log(1+x/s), with all c free and 0.5<=s<=1.5. The achieved
s=0.99143580 yields RMS 0.000887153 rad and max 0.00333404 rad. Interleaved
evaluation points, not used to fit, give RMS 0.000883139 rad. This demonstrates
an achievable approximation, not a certified global minimum or detector match.
The carrier is subtracted before fitting to avoid losing small phase residuals.
Parameters are phenomenological and not constrained by a remnant posterior;
such constraints could reduce this degeneracy. No time-dependent amplitude,
antenna response, redshift, gaps or detector-weighted covariance is included.

## Physics Qualification

[May, East and Siemonsen, IV.2](https://arxiv.org/html/2410.21442v2)
describe frequency-shift uncertainties and accumulated phase errors, often
of order radians in vector examples. These estimates are not a calibrated
post-fit uncertainty for our chosen source, and cannot be compared directly
as a likelihood against the milliradian residual here. A coherent error model
after the same nuisance projection is missing. The known quadratic correction
must not be fitted as an unexplained new coupling.

## Tests And Next Action

Three tests check exact simple-model recovery, carrier/offset invariance and
the retained author-run consistency. Four preceding chirp tests also pass.
The numeric tolerances in the regression test were added after the audit;
they are software regression thresholds, not preregistered scientific gates.

Close this free-nuisance chirp discriminator as a discovery route for now.
The next substantive gate is whether independently measured remnant parameters
can constrain its time/amplitude degeneracy sufficiently to identify a new,
explicit physical parameter. First derive the parameter Jacobian and identify
which *independent* measurement would add rank. If none is available in the
retained public results, close this route without another observational scan.
No return to the closed population-spin comparison or ringdown sampler.
The unification goal remains open and no significant finding is established.
