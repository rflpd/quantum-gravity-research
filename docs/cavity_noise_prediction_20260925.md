# Conditional noise prediction

Previous batch transcribed the physical noise coefficients. This batch derives
and evaluates their prediction for a specified ideal counter, without fitting
observations or introducing a low-frequency cutoff.

Primary counter reference: [Benkler, Lisdat, Sterr, 1504.00466v3](https://arxiv.org/pdf/1504.00466).
Its fractional-frequency/phase convention and Lambda weighting motivate the
idealization below. Browser PDF inspected; no locally pinned copy acquired.
Actual instrument kernel calibration is NOT established by that reference.

## Explicit model

Assume one-sided Sy(f)=sum_a h_a f^a with the measured-column coefficients
already pinned locally. This follows from S_phi=nu0^2 sum h_a f^(a-2) and
y=phi_dot/(2*pi*nu0), with f in cycles/second and phase in radians.
Take each sample as convolution with the unit-area triangle w(t)=1-|t| for
|t|<1 second, zero elsewhere, with one-second report spacing. The assumed
triangle has TWO-second total support; report interval alone does not prove it.

Its frequency amplitude response is sinc(f)^2. Combining it with our discrete
double-box MDEV and m-step difference cancels the sampling sine denominator:

    variance(m) = integral_0^infinity Sy(f) *
                         2 sin(pi*m*f)^6 / (pi*m*f)^4 df
                = sum_a h_a m^(-a-1) C_a
    C_a = (2/pi^4) integral_0^infinity u^(a-4) sin(pi*u)^6 du.

This integrates frequencies above Nyquist too: it is not an unexplained
brick-wall cutoff at0.5Hz. At zero, the integrand scales as u^(a+2); all five
components are integrable after differencing. At infinity they are integrable
for a<=2. Thus the statistic is finite even though undifferenced random-walk
frequency does not have a stationary finite-variance distribution.

Integrate u=0..1000 in unit panels with32- and48-point Gauss-Legendre rules.
Their maximum relative difference is3.34e-15. The omitted positive tail is
bounded by 2/pi^4 * 1000^(a-3)/(3-a). This is a tail bound, NOT a certified
quadrature bound or physical uncertainty. Four known power-law integrals and
direct finite-sum transfer evaluation pass two separate tests.

## Result

| tau seconds | sqrt(predicted variance) | data diagnostic |
| --- | --- | --- |
| 30 | 7.40682e-17 | 8.59610e-17 |
| 50 | 7.05473e-17 | 8.38600e-17 |
| 100 | 7.10747e-17 | 8.21524e-17 |
| 200 | 7.74379e-17 | 8.36287e-17 |

The model gives the published stability scale under declared assumptions.
It does not reproduce the data diagnostic exactly. No confidence interval,
degrees of freedom, excess significance or fitted coefficient was computed.
These are square roots of expected variances, not expectations of the finite
sample deviations. Fixed mask selection leaves that variance expectation
unchanged only for stationary differenced noise independent of the mask;
glitch-dependent selection or nonstationarity can violate that assumption.

## Decision

The predicted scale is now checked. Do not tune coefficients or counter width
to force agreement, and do not expand into a discovery periodogram. A full
sample covariance/process, finite-sample uncertainty, and physical transfer
calibration remain unverified. The calculation supplies only one statistic
of a declared process, not all entries of an observational likelihood.

Next decision must address whether a novel, independently testable observable
exists in the released windows beyond the already published scalar search.
If not, retain this as a successful conditional noise benchmark and end this
branch's discovery production. More benchmark agreement alone is not progress
toward a new physical result.

Code scripts/cavity_noise_prediction.py;2tests in test_cavity_noise_prediction.py
pass. Receipt data/derived/cavity-noise-prediction-v1/checks.json pins code and
transcription; prior input/observed receipts retained. No live jobs/newphysics.
