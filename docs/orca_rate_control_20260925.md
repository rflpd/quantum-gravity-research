# ORCA No-Oscillation Rate Control

Previous turn made progress by pinning the prediction sources and identifying
bin averaging requirements. This batch evaluates the actual detector response
with a tested Honda flux parser, but deliberately no oscillations. It is not
a reproduction of the standard-oscillation fit or an anomaly search.

## Implementation and Verification

`scripts/orca_rate_control.py` verifies both raw input hashes, parses all20
azimuth-averaged cosine bins and101 energies for four initial flavors. It
follows the inspected NuFlux interpolation convention: linear interpolation
in cosine and regularized log10-energy, on log10-flux; flat extrapolation at
tabulated edges. Table energies are printed rounded; the interpolation axis
is regularized like the inspected Julia `_makerange`, not taken as irregular.

Four tests in `tests/test_orca_rate_control.py` passed: literal header flavor
mapping, all grid-node recovery, geometric midpoint/edge behavior, invalid
coordinates. Tests are local controls, not an executed Julia comparison.

`.venv/bin/python -W error scripts/orca_rate_control.py` exited zero.
Report and full binned arrays: `data/derived/orca-rate-control-v1/`.
Versions, input/runner hashes and output-array hash are recorded. No free
normalization was fitted, and no extra time factor was introduced.

For charged-current entries, no-oscillation weighting uses matching initial
electron/muon flux; tau CC is zero. Neutral-current weighting uses the sum
of active initial electron and muon flux with the corresponding particle
sign. W multiplies flux, WE multiplies flux squared. Muon template added.
WE aggregation is only the supplied MC-weight variance, not total predictive
uncertainty, data variance or a complete covariance model.

## Results

430 selected reconstructed bins: upward-going, with the100-1000GeV bin
excluded for both track classes as prescribed in the paper. Excluded data
bins contain zero observed events.

| Class | Nominal no-oscillation prediction including muons | Observed |
| --- | ---: | ---: |
| High-purity tracks | 2440.8773644932076 | 1868 |
| Showers | 2478.8639594036276 | 1958 |
| Low-purity tracks | 2278.6493769920344 | 2002 |

Total prediction approximately7198.39 versus5828 observed. This does NOT
establish anomalous disappearance or quantum decoherence: ordinary
oscillations are deliberately absent, and nuisance parameters are nominal.
No likelihood, confidence interval or significance was calculated.

The event scale supports the reader's prescription of applying flux directly
to exposure-scaled weights. It rules out an obvious additional exposure-sized
factor in this diagnostic, but does not verify exact normalization against a
published no-oscillation benchmark. Dependency/flux-copy caveats in
`orca_prediction_contract_20260925.md` remain in force.

## Next

Use a pinned established Earth-matter propagation implementation with the
paper's fixed mixing values; test vacuum/unitarity/antineutrino controls and
energy-bin integration convergence. Then fold the resulting probabilities
through these same response arrays. Keep the no-oscillation result as an
immutable control. Do not fit new-physics parameters before validating the
standard prediction and nuisance treatment. All jobs terminal; no discovery.
