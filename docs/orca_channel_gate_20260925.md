# ORCA Channel-Level Reproduction Gate

Previous turn made progress: independent fold and additional convergence
checks passed. This batch evaluates explicit normalization factors by channel
and acquires the cited primary implementation reference. No physical fit.

## Normalization-Only Diagnostic

`scripts/orca_channel_control.py` ran with `-W error`, exit0. Report:
`data/derived/orca-channel-control-v1/report.json`.
Raw/gridded inputs hash-checked; the sum of channel-level nominal counts
recovers the previous full-spectrum totals within1e-12relative tolerance.
The report preserves all8neutrino channels plus atmospheric muons.

Applied rounded table5 factors: global1.11, HPT/showers0.92, high-energy1.59,
muon0.51, tauCC0.92, NC0.86. High-energy thresholds follow the paper: true
energy>500GeV for CC and>100GeV for NC. HPT/showers scaling is applied to
neutrino channels, not muons, consistent with the previous muon-count anchor.
Omitted: spectral/angular flux shifts, flavor/polarity skews, energy-scale
response redistribution. Thus these are explicitly NOT best-fit predictions.

| HPT / showers / LPT | HPT | Showers | LPT |
| --- | ---: | ---: | ---: |
| Nominal | 1874.6363 | 2069.9238 | 1903.7845 |
| Normalization-only | 2081.9451 | 2129.8994 | 2208.8730 |
| Published best fit | 1869.6 | 1959.0 | 2001.1 |

Normalization-only replay is incomplete, with class excesses about8.7-11.4%.
Do NOT call these discrepancies anomalies or fit away their overall scale.
Muon channel matches rounded published values; neutrino channels do not yet.
The earlier near match of nominal grand totals cannot establish reproduction.

## Cited Author Thesis Acquired

HAL returned an Anubis Access Denied page in the web tool. No bypass/retry.
Public INSPIRE record2688049 supplies the same-titled author thesis:
https://inspirehep.net/files/4de795366e5595050fd87876166ac621

`scripts/orca_nuisance_source.py`:13,115,045bytes; PDF SHA256
`f417ecafacabb033b8e71f8924cf8933884cdc81c7f23374cd3f0109e463e163`.
PDF, extracted text and receipt in `data/raw/orca-nuisance-source-v1/`.
Title: Thien Nhan Chau, Study of atmospheric neutrino oscillations with the
deep-sea Cherenkov detector KM3NeT/ORCA and synergies with reactor neutrinos.
2021thesis, HAL deposit2023. Independent source snapshot, not original code.

Printed page108/PDFpage125, section7.2.1 and Fig7.3 visually checked:
energy-scale xi shifts a source true-energy bin [E1,E2] to[xiE1,xiE2] and
redistributes its content over original bins by overlap. Eq7.25 defines the
shifted R as reconstruction PDF times PID probability times effective-mass
ratio. That R is not obviously identical to the release's exposure-scaled W
per incident flux. Determine whether cross-sections, bin widths or exposure
factors have been absorbed before shifting W wholesale. Boundary leakage and
MC-variance correlations under splitting also require explicit treatment.

Thesis flux-skew parametrization (Eqs7.6-7.9) differs algebraically from the
later measurement's Eqs4.3-4.6. Do not silently replace the later formulas
with older ones just because more detail is available in the thesis.

## Next Bounded Action

Trace the release W construction or response normalization definition and
derive the correct transformation from R to W. Implement the overlap operator
with identity/conservation/edge tests, but do not designate it the published
energy-scale treatment until that mapping is justified. Establish the flux
integration domain/measure for shape-preserving changes using the primary
framework description. Then repeat the channel benchmark with all declared
nuisances; no parameter tuning to hide mismatches. Numerics are no longer the
main limitation. All jobs terminal; goal active; no discovery.
