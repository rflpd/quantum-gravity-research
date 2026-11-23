# Coincident Parity Branch Control

Previous goal turn: progress (high-spin source review and production hold).
This batch checks a specific local identifiability assumption. It is not a
refutation of published inference, a new theorem, or new physics.

## Source Scope

[Chung and Yunes v2](https://arxiv.org/html/2506.14695v2), sections III and
appendix C2, includes parity branches and free amplitudes. Most events use the
fundamental quadrupolar harmonic; GW250114 also uses an overtone whose coupling
correction is set to zero. Sky/inclination and start-time inputs use full-signal
estimates. Priors include mass/spin/amplitudes, distance information, and
coupling/decay restrictions. Posterior contour appearance is presented as a
degeneracy check. These choices require their own sensitivity audit; they are
not evidence that a simple count of branch frequencies gives independent data.

GW190521_074359 in that paper is NOT the high-mass GW190521 event we downloaded.
No event or posterior from this newer analysis was acquired or fitted here.

## Conditional Analytic Calculation

Take one observed complex harmonic with a common angular/detector factor:

    h(t,q) = A exp[-i(w+q*dA)t] + B exp[-i(w+q*dB)t],
    q = (alpha_GB/M^2)^2, C=A+B != 0.

At q=0 both parity branches coincide. Its derivative is

    dh/dq = -i*t*exp(-i*w*t)*(A*dA+B*dB).

It equals the derivative of a single exponential C exp[-i(w+q*dEff)t], where
dEff=(A*dA+B*dB)/C. If the real two-by-two Kerr mass/spin frequency Jacobian
is invertible, two real mass/spin shifts reproduce this complex derivative.
Allowing free amplitudes does not remove that degeneracy. This statement is
local to the GR point and the specified response assumptions; different
detector/angular responses, additional harmonics or external information can
change the problem.

For the explicit linear-in-q spectral model, the split-minus-common waveform
has the leading remainder

    -q^2*t^2*exp(-i*w*t) * A*B*(dA-dB)^2 / (2*C).

This is a waveform expansion, NOT a physical second-order EdGB prediction.
Higher coupling corrections, changes in excitations, and scalar-led content
have not been supplied. The common comparison exponential is not a full
nonlinear refit of Kerr mass/spin, so its residual does not measure optimal
distinguishability or a detector threshold. Destructive C=0 is excluded.

## Numerical Check

Use published METRICS axial/polar 220 derivatives at spin 0.5, converted /16,
and the frozen numerical Kerr frequency/spin derivative. Independently verify
both selected table values against manual transcription. Source and Kerr hashes
match retained receipts. For A=1, B=0.7 and B=0.7*exp(0.3i), nuisance derivative
residual norms are below 1.4e-16. Halving q from .04 to .02 to .01 reduces
the exact split/common difference by factors 3.9989-4.0011, as the analytic
q^2 remainder predicts. Relative remainder-coefficient errors decrease from
about 1.2% to 0.3%. Setting B=0 gives identically zero split/common difference.
These are deterministic model controls with no observational significance.

## Consequence

Do not replace the high-spin 220/330 production hold with a single-harmonic
parity fit merely because there are formally two eigenfrequencies. In the
coincident limit the leading coupling response is tangent to nuisance changes.
Finite-coupling beating, independent harmonics, parity-dependent detector
responses or physical excitation constraints may supply information, but must
be demonstrated in the actual likelihood and within controlled theory errors.

Next inspect the newer analysis's actual excitation/detector implementation
and prior-normalization/support contract, if publicly available. Determine
which term breaks the conditional degeneracy before commissioning another
sampler run. No inference that all finite-coupling bounds are prior-only follows.

    .venv/bin/python scripts/edgb_parity_coalescence_control.py --verify

Exact offline replay passes. Artifact:
`data/derived/edgb-parity-coalescence-v1/report.json`.
All jobs terminal. Broad goal active/incomplete; no new physics.
