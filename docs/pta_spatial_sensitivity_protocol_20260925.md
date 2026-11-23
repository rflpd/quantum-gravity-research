# PTA Spatial-Nuisance Sensitivity Protocol

Fixed before evaluating the additional configuration. Use the released
`30f_fs{hd+mp+dp+cp}_ceffyl_hd-only` HD marginal with bins1-14, its own frequency
grid and the same priors, quadrature resolutions, numerical criteria and
boundary treatments as the conditional HD-only baseline. Do not substitute the
HD-only frequencies: the released configurations differ slightly in span.

Motivation: release maintainer PTArcade issue72 says the sampler correction
mostly affected multiple-free-spectrum models. This is an analysis-assumption
stress test, not a new physical model or an independent dataset.

Report all quantiles, floor mass, refinement changes and difference of medians
from the baseline. No sigma conversion of that difference: the configurations
share observations and their covariance is unavailable. Do not multiply their
posteriors, compare their unnormalized evidences, or select the most interesting
configuration for a discovery claim. Additional spatial components are nuisance
alternatives, not established physical signals.

The original-prior preservation assumption remains unverified for the corrected
rerun, and posterior compression still loses correlations. Either agreement or
disagreement is conditional on these assumptions. This check can identify
sensitivity; it cannot validate a quantum-gravity explanation.
