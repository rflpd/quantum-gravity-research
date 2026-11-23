# Two-Site Alpha Response Contract

## Physical Question

Can two local, different-species clock ratios at separate laboratories support
a common oscillation in delta(alpha)/alpha, with the predicted relative sign
and amplitude, after characterized response and noise? This is a test of a
specific varying-constant phenomenology, not a theory of quantum gravity and
not yet a selected dark-matter discovery run.

Primary source: [Filzinger et al., arXiv2301.03433v1](https://arxiv.org/pdf/2301.03433v1),
Eq4 and the following paragraph. It reports differential sensitivities6.95 for
E3/E2 and6.01 for E3/Sr, with fractional ratio change equal to minus that
coefficient times delta(alpha)/alpha. Its PTB data analysis is prior art, not
our discovery. Coefficients refer to transitions; its historical instrumental
noise and interrogation settings are not automatically the2023 settings.

## Selected Channels And Prediction

Use only:

- NPL_YbE3-NPL_Sr1: normalized response k_N=-6.01.
- PTB_Yb1E2_CombYb-PTB_Yb_CombKnoten: k_P=+6.95 because this archive uses
  E2/E3, the reverse of the source's E3/E2 ratio.

No clock is shared between these two laboratory comparisons. PTB's two
transitions share a physics package and interleaved operation; treating their
noise independently would be incorrect. The two laboratories are not proven
statistically independent merely by being geographically separated.

Divide each stored comparator by nu0B/sB before interpreting its leading
fractional response. The prior rank audit bounds the residual nominal-ratio
approximation. The stored scales were evaluated from metadata using Decimal;
they are extremely close to1. Retained extra arithmetic digits are NOT physical
accuracy claims for the rounded sensitivity coefficients.

For a spatially uniform field and equal calibrated transfer functions:

    y_N(t) = -6.01 a(t) + n_N(t)
    y_P(t) = +6.95 a(t) + n_P(t)
    y_P(signal)/y_N(signal) = -6.95/6.01, approximately -1.16.

A diagnostic null is y_N/k_N-y_P/k_P. It cancels this signal, but nonzero
residuals do not uniquely identify an instrument fault, and small residuals
alone do not establish a physical detection. With transfer functions H_N(f)
and H_P(f), the ratio instead contains H_P/H_N. Equal responses must be
demonstrated or nuisance-bounded, not assumed from1s storage cadence.

At finite separation and coherence time, replace the perfectly shared waveform
by its appropriate field covariance. Do not transfer the older spatial-gradient
cavity formula to these differential-species local comparisons. Converting an
alpha amplitude into d_e additionally requires explicit field normalization,
density and stochastic-amplitude assumptions; none is fitted here.

## Verified Coverage And Controls

Script `scripts/clock_alpha_contract.py` rehashes the archive and parses only
time/flag columns for the selected channels. Nonzero flag counts are910415
(NPL) and2640555(PTB);406416 matching published microday tags span
MJD60016.670255..60034.454016. This span is not contiguous exposure.
Time-scale/lag and timestamp serialization limitations remain as documented.
The release-specific nonzero-valid rule is explicit; all nonzero values are1.

Receipt `data/derived/clock-alpha-contract-v1/checks.json` records coefficients,
normalizations, signed ratio, null weights, coverage and hashes. Algebraic
signal cancellation, timestamp-grid consistency, allowed flags, finite timing
and archive integrity checks pass. No measured amplitudes or uncertainty
columns were analyzed. The selection is based on sourced response and separate
laboratory hardware, not observed spectral peaks. No new files downloaded.

## Next Qualification

Use these two channels for one bounded response/noise qualification, not another
all-network search. First establish the usable low-frequency response band from
clock interrogation/servo documentation, including interleaved PTB transitions.
Then predeclare a noise-estimation and validation split and a correlated-noise
null model before inspecting candidate frequencies. Test synthetic common-alpha
and single-site instrumental injections through the identical pipeline. Require
coverage and false-positive calibration under plausible colored/correlated
noise; same-sign or wrong-amplitude residuals cannot be retuned into a signal.
If response information remains missing, report conditional sensitivity only.

The prior rank turn was progress; this turn supplies a specific sourced
cross-site response and checks available overlap. Ultimate goal remains open.
No jobs running, signal fit, discovery, or GR/quantum unification claim.
