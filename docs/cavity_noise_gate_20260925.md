# Cavity physical noise-model gate

Previous batch established conditional drift-projection loss. This batch
acquired the original full paper and transcribed the measured noise budget.

[Institutional source PDF](https://eprintspublications.npl.co.uk/9597/1/eid9597.pdf)
is saved as `data/raw/cavity-methods-v1/main.pdf`, SHA256
`c4b520c022689bca3f192cefadd3f442f5e8a14f2b435bb4606a89f83aa63f2c`.
Bounded public GET:30s,8MiB maximum; text extraction succeeded. Pages5-6 were
visually inspected. No access-check bypass or author code execution.

Table1's measured2220km column has h2=4.8e-30Hz^-3, h1=1.8e-30Hz^-2,
h0=1.9e-31Hz^-1, h-1=3.6e-33, h-2=2.2e-36Hz. Eq2 defines the phase PSD.
The 7Hz cutoff and shorter-link coefficients belong to a hypothetical model.
Methods describe synchronous Lambda counting with1s reports and shared
timestamped data, but do not establish our exact archive estimator convention.
Machine-readable transcription: `data/raw/cavity-methods-v1/noise_transcription.json`.

## Inference requirements

The budget is useful input, not an acquired covariance matrix. From its colored
components, independent per-sample Gaussian perturbations cannot simply be
asserted to implement the model. A conditional simulation would need a stated
frequency/phase PSD convention, counter weighting, sampling/aliasing, and a
low-frequency prescription. Random-walk frequency is not stationary with a
finite unconditional variance; a finite-time process needs initialization or
an equivalent explicitly conditioned construction. A chosen FFT cutoff is a
model assumption, not an observed instrumental property.

Coefficient uncertainties and possible time variation must be addressed before
coverage claims. Counter transfer and drift conditioning affect both signal
and noise. A constant timestamp offset is harmless only for the previously
checked free-phase sinusoid, not automatically for a geographic response.

## Decision

The available sources support a conditional methodological study; they do not
yet qualify OUR discovery likelihood or a new coupling constraint. Do not
replace missing calibration with convenient independent noise or use the
hypothetical 7Hz cleanup filter. No scan is launched.

Next finite task: derive one fully declared sampled-noise covariance/process
from these coefficients, with units and counter convention checked against
the cited primary counter literature. Compare its predicted stability against
our fixed diagnostic before considering any observed-frequency fit. If that
requires unconstrained calibration choices, stop this empirical inference
route and retain the source/controls rather than multiplying model variants.
This does not invalidate the authors' existing analysis.

No numerical noise realization, spectrum, new bound or discovery in this batch.
All earlier negative results remain preserved; no jobs remain.
