# Conditional drift-projection response

Previous batch established mask-dependent stability selection. This batch
quantifies a different issue: a prospective offset/drift nuisance fit can
absorb a slow sinusoid. Only the validity mask is used from the observations;
no observed amplitudes are fitted and no noise covariance is assumed.

At fixed frequencies, S=[cos(2*pi*f*t),sin(2*pi*f*t)] and
N=[1,(t-mean(t))/span(t)]. With Q an orthonormal basis for N,
R=S-Q Q^T S. Generalized eigenvalues of (R^T R,S^T S) bound the fraction
of sampled signal energy retained for every possible phase. These are not
amplitude fractions, probabilities, or sensitivity confidence levels.

Grid: the 28804 valid original timestamps, starting at relative t=0 with
one-second spacing before masking. Frequencies were fixed before execution:
(.1,.25,.5,1,2,10)/41000 Hz plus .01 and .1 Hz. No frequency optimization.

| cycles across 41000 s | minimum retained energy | maximum retained energy |
| --- | --- | --- |
| 0.1 | 0.0000187084 | 0.000249959 |
| 0.25 | 0.000773224 | 0.0105441 |
| 0.5 | 0.0151533 | 0.195710 |
| 1 | 0.427735 | 0.996190 |
| 2 | 0.691252 | 0.999968 |
| 10 | 0.973749 | 0.999690 |

All fixed noiseless joint signal+nuisance injections recovered four coefficients
within 1e-9 (worst observed error <8e-15). This says nothing about noisy recovery:
the scaled design condition number reaches about2180 at0.1cycles. No physical
coupling sensitivity or statistical uncertainty is inferred from the condition.

Three tests pass: QR projection versus independent least squares and nuisance
orthogonality; phase bounds and invariance to a common time-origin shift; joint
injection recovery. Time-shift invariance applies to free sinusoidal phase and
the polynomial nuisance span, not a known sidereal/geographic modulation model.

## Scope and decision

The archive reports drift subtraction; it does NOT specify that the drift was
estimated using our N on these samples. Subtracting an independently known
fixed ramp is not the same operation as projecting fitted nuisance parameters.
Consequently this is a conditional future-analysis diagnostic, not a recovered
archive transfer function or an explanation of the published stability value.

Do not detrend observed data and then fit unprojected sinusoidal templates.
A joint fit, or projection of both data and signal with the same nuisance
operator and noise weighting, is required under the specified nuisance model.
The present unweighted calculation does not qualify the experiment's colored
noise, counter averaging, active link response, or missing-data mechanism.

This completes the mask/drift algebra check. Do not expand it into a large
synthetic scan. The next required physical input is a defensible counter/link
response and noise prescription from instrument documentation, rather than
another estimator validation. If unavailable, retain this dataset as a
reproducibility control instead of claiming a new physical bound.

Code: scripts/cavity_drift_response.py. Tests: tests/test_cavity_drift_response.py.
Receipt: data/derived/cavity-drift-response-v1/checks.json pins source and script.
No raw acquisition, physical fit, discovery, or live jobs. Goal remains active.
