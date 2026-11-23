# Host-confirmed siren inventory and distance-test decision

Date: 2026-09-24. Bounded primary-source inventory, not an exhaustive live
counterpart census. No new measurement or discovery. Previous goal response
was a requested status explanation, not research progress; this batch resumes
from the verified local propagation-rank handoff.

## Evidence and decision

- [Salvarese, Chen and Holz, v2, July 2026](https://arxiv.org/abs/2604.28132v2)
  identifies GW170817 as the only confidently counterpart-associated host at
  writing. Its candidates S250207bg, GW190814 and S250830bp depend on a bright
  galaxy selection and have reported random-association probabilities of
  29-36%. Do not promote these to known redshifts.
- [Morton et al.](https://arxiv.org/abs/2310.16025v2) favors the proposed
  GW190521/AGN-flare association under its analysis. Conditional association
  evidence is not a secure-host certificate; exclude it from this branch.
- [Cantiello et al.](https://arxiv.org/abs/1801.06080v2) provides an independently
  light-based NGC4993 distance: modulus 33.05 +/- 0.08 random +/- 0.10 systematic
  mag, or 40.7 +/- 1.4 +/- 1.9 Mpc. These are published summaries, not a recovered
  likelihood. Keep the systematic term explicit and identify calibration
  assumptions before constructing an approximate likelihood.

NO-GO: fit H0, Xi0 and n as independently measured parameters using this
inventory. One source cannot supply the separated-redshift leverage required
by `gw_propagation_rank_results_20260924.md`.

GO: one bounded GW170817 amplitude-distance consistency analysis with an
independent SBF distance. This tests a phenomenological ratio, not quantum
gravity specifically. GW generation, inclination, detector calibration and
the electromagnetic distance calibration remain assumptions/nuisances.
An anomaly would not by itself identify modified propagation.

## Circularity and data choice

The [Finstad et al. author release](https://github.com/sugwg/gw170817-inclination-angle)
explicitly separates three files. GitHub contents API inspected this date:

| File | Bytes | Git blob SHA-1 | Use |
| --- | ---: | --- | --- |
| gw_and_skyloc_posteriors.hdf | 33152024 | 22b0f7e2ed3e9c18105daf4283b89924b9bd2b3d | Primary candidate: sky fixed, no SBF distance prior |
| gw_only_posteriors.hdf | 33403440 | 9c364a98f055c178a12369d891ad1e9044b8e718 | Optional sky-conditioning sensitivity check |
| gw_skyloc_and_dist_posteriors.hdf | 33146480 | df4946a868bca66027fa3ee1d6d2dcbc893928f2 | Exclude: already uses Cantiello Gaussian distance prior |

README blob: 9637f2622d3297d5b06c23522b15e0cacd56bb0c, 5867 bytes.
API: https://api.github.com/repos/sugwg/gw170817-inclination-angle/contents/
These are upstream Git object identifiers, not SHA-256 file hashes. No files
acquired this batch. Pin a commit and verify blob and SHA-256 on acquisition.
Never combine the distance-conditioned posterior with the same SBF datum as
independent evidence. Sky conditioning is not distance conditioning.

## Official-release alternative and mismatch

[P1800061-v11](https://dcc.ligo.org/LIGO-P1800061/public) offers low/high-spin
PhenomPNRT samples and figure_4 distance/inclination products. Its README was
successfully read via curl after the browser rejected text/markdown:
https://dcc.ligo.org/public/0150/P1800061/011/README.md

The linked [T2100165 configuration](https://dcc.ligo.org/LIGO-T2100165/public)
instead explicitly names IMRPhenomD_NRTidal, low spin, distance-max=75 and
spline calibration. The release requires tagged LALSuite lalinference_o2.
Do not transfer its defaults or distance bound to the PhenomPNRT samples
without establishing the actual run correspondence. No configuration executed.

## Frozen next batch

1. Pin and acquire only the Finstad sky-fixed HDF and README, at most 40 MiB,
   preserving the standing 100 GiB free floor and 10 GiB source cap. Record
   URL, commit, timestamps, bytes, upstream blob check and local SHA-256.
2. Inspect HDF safely without executing the notebook. Recover distance units,
   original distance/inclination priors, sample structure and thinning metadata.
   Consult the primary paper for calibration/waveform assumptions. Do not infer
   an absent prior from the appearance of the posterior.
3. Reproduce the published distance summary before a new combination. If the
   prior remains unknown, report the limitation and stop inference, not data
   integrity work. Do not download all three products by default.
4. Specify an explicit approximate SBF modulus likelihood with random and
   calibration nuisance terms. Distinguish an exploratory posterior-ratio
   distribution from a likelihood-based test under a chosen prior on R.

For amplitude-only modification and factorized GW distance prior,
L_GW(D) is proportional to p_GW(D|data)/pi_GW(D), after marginalizing the same
other nuisance priors. A fixed-R likelihood can then integrate
L_GW(R*d) L_EM(d) pi(d) over d, with calibration nuisance integration as needed.
There is no arbitrary R Jacobian in this forward-model integral; Jacobians
enter if changing integration variables. Check prior factorization and support
before applying this formula. Do not call uncorrected posterior division a
new independent measurement or a GR Bayes factor.

No full propagation-shape fit, hypothetical precision forecast or strain
reanalysis is authorized by this decision. Cumulative retained source bytes
remain 3,709,357,139. No jobs running. Ultimate research goal remains open.
