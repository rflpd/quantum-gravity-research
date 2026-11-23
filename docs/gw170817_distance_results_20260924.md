# GW170817 distance capsule: acquired and prior-checked

Date: 2026-09-24. Previous goal batch made progress by fixing the independent
distance route. This batch acquired its real samples and checked their prior.
No discovery or independently rerun parameter estimation.

## Provenance

`scripts/gw170817_distance_fetch.py` acquired only the README and sky-fixed HDF
from commit fcb2a3d2100f784c8e1b0fba2bb2c102b012c048 of
https://github.com/sugwg/gw170817-inclination-angle

Both upstream Git blob checks pass. Receipt with pinned URLs, UTC timestamps,
sizes and SHA-256: `data/raw/gw170817-distance-v1/receipt.json`.
HDF SHA-256: 9c60d438e9ff565e426c7d20e980be615395b9897683bc2312709efd9f95191c.
Added 33,157,891 source bytes; cumulative 3,742,515,030. Free space before
acquisition 129,612,746,752 bytes; projected remainder exceeds 100 GiB.
No old files overwritten or deleted. No notebook or remote code executed.

## Assumptions recovered

[Finstad et al., sections 2-3 and Figure 2](https://arxiv.org/pdf/1804.04179)
specifies a volume-uniform distance prior over 5-80 Mpc and isotropic
inclination for this comparison. The sky-fixed run precedes replacement of
the distance prior by the SBF Gaussian. It uses restricted aligned-spin
TaylorF2, neglecting matter effects. Calibration is evaluated with separate
extreme-response sensitivity runs, not established here as a marginalized
nuisance posterior. Figure 2 reports medians and 90% intervals.

The HDF records TaylorF2, fixed sky coordinates matching the counterpart,
15444 posterior-only rows, 9 sample columns, and thinned-chain metadata.
These labels do not independently establish MCMC effective sample size.
Stored log prior minus 2 log(D) minus log(sin(i)) is constant to a range of
2.756e-10. Flat-distance and flat-inclination negative controls have residual
ranges 2.760 and 5.613. This checks the density shape on sampled support;
the bounds come from the paper, not the observed sample extrema.

## Recovered summaries

| Quantity | 5th percentile | Median | 95th percentile |
| --- | ---: | ---: | ---: |
| GW luminosity distance, Mpc | 23.39217 | 39.78216 | 47.75217 |
| Inclination, degrees | 117.20233 | 145.34478 | 170.43105 |

These are direct summaries of released samples, not a new measurement.
All sample columns finite and aligned; distance/inclination support checks
pass. `scripts/gw170817_distance_audit.py --check` gives exact offline replay
of `data/derived/gw170817-distance-v1/audit.json`, including fresh source hashes.

## Remaining gate and next action

Text extraction could not read Figure 2's numeric plot labels. Browser PDF
screenshot and version-specific PDF fetch returned cache misses. Therefore
the published-figure reproduction gate remains explicitly pending; do not
call matching the stored data a published-result reproduction. Fetch/render
the small paper locally in the next bounded batch and compare blue labels.
The nonexistent v3 URL was tried once in error; the actual paper is v2.

After that check, derive the distance-ratio likelihood under declared priors
and SBF calibration nuisance assumptions. Correct for the recovered D^2
prior; do not combine posterior samples as though they were likelihoods.
Do not infer likelihood zero outside 5-80 Mpc from the original prior cutoff.
Retain GW calibration as an unresolved limitation; no Bayes factor or
precision claim until its treatment is justified. No new full H0/Xi0/n fit.
No jobs remain running. Ultimate goal active.
