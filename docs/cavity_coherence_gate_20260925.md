# Cavity Temporal Coherence Gate

## Decision

Do not pool all four windows with a perfectly coherent six-quadrature model
over the full 0.5 Hz band. A conditional Gaussian-halo calculation shows a
substantial loss of cross-window correlation at high frequencies. This is
known wave physics and a model-qualification result, not a detected signal.
The previous gradient batch was progress: it changed the proposed response.

## Prior Art And Likelihood Caution

Read Section IV, Eqs.20-23 of
[Lisanti, Moschella and Terrano](https://arxiv.org/pdf/2107.10260).
Their coherent limit uses six Gaussian coefficients and assumes an observation
span short relative to coherence time. Their simplified coefficient likelihood
also assumes characterized noise. Our irregular sampling and colored noise
require the full coefficient covariance, not a product of six independent
densities copied without checking orthogonality. The axion coupling normalization
must not be transferred directly to the scalar cavity difference.

## Independent Analytic Check

Assume a homogeneous random-phase field, constant laboratory velocity, and an
untruncated Gaussian velocity density with component standard deviation sigma
and mean u. Set a=pi*f*lag/c^2, z=1-2*i*a*sigma^2. Removing the common Compton
carrier, the complex velocity second moment is

    Z = z^(-3/2) exp(i*a*|u|^2/z),
    M(lag) = Z [sigma^2 I/z + u u^T/z^2].

This follows by completing the square in E[v v^T exp(i*a*v^2)]. At lag0 it
reduces to sigma^2 I+u u^T. Divide transverse and parallel eigenvalues by their
lag0 values to get normalized correlation envelopes. Their magnitudes cannot
be restored to1 by shifting a common carrier frequency. Their relative phase
also cannot be removed by a common frequency shift. These are not measured
correlations between the experimental recordings.

The example fixes |u|=220 km/s and sigma=220/sqrt(2) km/s; these are declared
model inputs, not fitted or newly measured halo parameters. It omits escape
truncation, streams, orbital changes and spatial phase shifts of the moving
detector. Those omissions must be assessed before physical inference.

| Frequency | Lag (s) | Transverse magnitude | Parallel magnitude | Relative phase (rad) |
| --- | ---: | ---: | ---: | ---: |
| 0.01 Hz | 652000 | 0.9997263 | 0.9996722 | 0.0073533 |
| 0.1 Hz | 652000 | 0.9732260 | 0.9680123 | 0.0731101 |
| 0.5 Hz | 652000 | 0.5682374 | 0.5059151 | 0.3222053 |
| 0.5 Hz | 41000 | 0.9972996 | 0.9967669 | 0.0231081 |

The full span652000s comes from the existing mask-only receipt; it is elapsed
time, not total observing exposure. Correlation loss at endpoints is a useful
gate, not a full likelihood-error bound. Small loss at0.01Hz does not alone
certify a coherent inference approximation or discovery sensitivity.

## Verification

`scripts/cavity_coherence_gate.py` independently integrates the Gaussian
velocity moments with32 and64 Gauss-Hermite nodes per one-dimensional integral.
At five fixed frequencies for each of two lags, maximum analytic/quadrature
disagreement was1.063e-15. Zero-lag normalization, negative-lag conjugacy and
unit correlation bounds passed. Results, script hash and span-source hash:
`data/derived/cavity-coherence-gate-v1/checks.json`.

No measured amplitudes loaded, holdouts opened, packages installed or jobs left
running. The calculation refuses to overwrite its receipt. No physical limit
or probability of finding new physics was calculated.

## Next Bounded Task

Evaluate the six-column coherent response's nuisance identifiability on the
actual masks at a declared low-frequency pilot (0.01Hz is a diagnostic point,
not a frequency selected for an observed peak). Retain full fitted-coefficient
covariance. Compare against both an unmodulated carrier and a solar-day-modulated
instrumental carrier. This is an optimistic coherent geometry test only: if it
fails discrimination, do not open held-out amplitudes or tune nuisance freedoms
to manufacture separation. Any future high-frequency joint analysis needs
finite-coherence covariance, not an arbitrary independent-window reset.
