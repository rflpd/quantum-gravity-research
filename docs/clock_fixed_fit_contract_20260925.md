# Frozen Instrumental Fit Contract

Written before executing this fit. Frequency 0.0001 Hz was selected before
measurement-amplitude inspection in the earlier response-control work. This
is a descriptive training diagnostic, not a physical alpha search or significance
test. Do not scan adjacent frequencies or optimize phase origin after this run.

Use unchanged 930 NPL and 2027 PTB samples, first valid per600s bin, strictly
before2201767.488seconds since MJD60000, with prior normalization/hashes. Fit
each site's fractional comparator separately to:

    y(t) = offset + slope*(t-mean(t))/86400
           + cosine*cos(2*pi*0.0001*t) + sine*sin(2*pi*0.0001*t).

t is seconds since MJD60000 using the published timestamp tags, not a claim
of verified hardware simultaneity. Amplitude=hypot(cosine,sine); phase for the
convention amplitude*cos(omega*t-phase) is atan2(sine,cosine). Near zero
amplitude, phase is poorly determined; report coefficients, not phase evidence.

Use the previously saved white-noise model and all previous grid models with
delta negative log likelihood <=2, deduplicating the white entry. Freeze their
scales, OU fractions and times; do not refit them with a sinusoid. Save all four
coefficients and their full GLS covariance, plus the input model identifiers.
Conditional covariance treats noise parameters as known and is not a validated
confidence interval; the stationary NPL warning remains in force. Differences
across this finite grid are sensitivity checks, not complete uncertainty bounds.

No cross-site pooling, transfer-function inversion, alpha coefficient division,
dark-matter coupling, p-value, discovery threshold, physical limit or late-data
access. Numerical tests must compare dense GLS and recover a synthetic sinusoid
with nuisance terms. The original no-signal noise summaries remain unchanged.
