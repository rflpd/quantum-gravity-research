# Coherent Carrier Discrimination Gate

## Decision

Stop the proposed standalone discovery search in the currently assembled
single-baseline cavity windows. No holdout amplitude fit or frequency scan is
justified by this qualification batch. A flexible solar-day instrumental carrier
is almost indistinguishable from the coherent vector response under the tested
equal-weight metric. This is weak discrimination, not exact mathematical
nonidentifiability, not a universal limit on this experiment, and not a rejection
of the original authors' constrained dark-matter analysis.

The previous coherence turn was progress: it excluded naive full-band coherent
pooling. This turn executes its predeclared0.01Hz mask-only pilot and closes our
proposed route pending genuinely additional information.

## Calculation

64,547 valid timestamps across652000s; original development and three disjoint
supplementary windows. Files hash-checked against the earlier mask receipt.
Only validity indicators enter; no amplitude estimates or spectra were computed.

Astropy GCRS baseline uses the sign-corrected author coordinates and offline
IERS B. Exact cavity survey remains unverified. Normalize the baseline to unit
length, then form the six columns n_x,y,z(t)*cos(2*pi*f*t) and
n_x,y,z(t)*sin(2*pi*f*t) at fixed f=0.01Hz. This is the coherent approximation,
not the full finite-coherence random-field covariance.

Two instrumental nuisance spaces were declared before execution:

- Unmodulated carrier: cosine and sine at the same frequency.
- Solar-modulated carrier: each carrier quadrature multiplied by1, solar-day
  cosine and solar-day sine, with period86400s.

QR-orthonormalize the signal columns to Qs and nuisance columns to Qn.
Squared singular values of (I-Qn Qn^T)Qs bound the residual energy fraction
over every signal coefficient vector. These are geometric energies, not
probabilities or physical coupling limits. Equal independent unit noise is
only a declared diagnostic metric, not a calibrated noise model.

## Results

Unmodulated carrier residual-energy fractions:

    [1.6243e-11, 1.6372e-11, 1, 1, 1, 1]

Solar-modulated carrier residual-energy fractions:

    [7.0935e-14, 7.1185e-14, 0.00046728, 0.00047061,
     0.00556604, 0.00559491]

Thus even the best-separated signal direction retains at most0.5595% of its
energy after allowing the stated solar-modulated nuisance. At least99.4405%
is reproducible by that nuisance space. Conversely, a purely unmodulated
instrumental carrier cannot absorb four of the signal-space directions.
The outcome therefore depends materially on defensible instrumental freedom;
we have not measured how much solar modulation this apparatus actually has.

The signal design condition number is11.3414. Full6x6 coefficient covariance
(S^T S)^-1 for unit independent noise and its correlation matrix are retained,
not replaced by six independent errors. A physical stochastic prior weights
these directions differently; that likelihood is not evaluated here. Additional
drift nuisance, colored noise, finite coherence and orbital phase are not
included. Their effects cannot be inferred from these percentages alone.

## Checks And Provenance

Script: `scripts/cavity_carrier_gate.py`.
Receipt: `data/derived/cavity-carrier-gate-v1/checks.json`.
Hashes cover input files, geometry helper, IERS table and script.
Checks passed: QR projection versus independent least-squares projection,
same-space residual below1e-24, signal matrix rank, bounded energies, and
noiseless six-coefficient recovery. These validate linear algebra, not
astrophysical sensitivity. No jobs remain running.

## Reopening Criterion

Do not tune frequencies, reduce nuisance flexibility merely to obtain a pass,
or repeat tiny geometry variants. Reopen only with independent instrument
calibration that bounds the competing modulation, or synchronized measurements
on additional non-collinear baselines with usable noise/cross-covariance
information. More observations on the same short campaign are not automatically
that evidence. Next bounded action is a primary-source metadata audit for such
released multi-site recordings; no bulk acquisition until a usable measurement
and calibration contract is identified. All current evidence and holdouts stay.
