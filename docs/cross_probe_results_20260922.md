# Real-data cross-probe result

2026-09-22. Canonical output: `data/derived/cross-probe-v1-final/`.
Status: **CANDIDATE_FAILS_PRIMARY_TEST**, not a falsification of quintessence
and not a discovery. Calibration-only gate remains incomplete.

## What actually ran

One canonical constant-w scalar extension was fitted to13 DESI DR2 BAO distance
measurements, with their full covariance. Its predictions were evaluated on1590
Pantheon+ light curves representing1473 distinct SNe, with the published full
statistical-plus-systematic covariance. All1701 original rows remain cached;
the standard zHD>0.01 mask selects1590. Duplicated light curves were not treated
as independent supernovae. No cosmology parameter was retuned to held-out SN
residuals; only the common magnitude offset was fitted there.

These are2025 DESI DR2 BAO products, NOT the2026 joint Ly-alpha AP release.
This is a known restricted dark-energy model, not a proposed theory of everything.
No CMB, calibrated sound horizon, Cepheid distance anchors, or old Hubble
placeholder CSV was used. The result does not measure H0 independently.

## Baseline check

| Check | Local result | Published reference |
| --- | --- | --- |
| BAO-only LambdaCDM Omega_m | 0.29746182 | 0.2975 +/- 0.0086 |
| BAO-only h*r_d (Mpc) | 101.539773 | 101.54 +/- 0.73 |
| SN-only LambdaCDM Omega_m | 0.33157578 | 0.334 +/- 0.018 |

The prespecified implementation tolerances pass. BAO closely matches Eq17 of
[DESI DR2 II](https://arxiv.org/html/2503.14738v3). SN agrees within the frozen
0.003 tolerance with [Pantheon+ cosmology](https://arxiv.org/abs/2202.04077),
but is not an exact reproduction of the published posterior mean. Ours is a
profile optimum; we did not rerun the collaboration's full posterior chain.
The local SN profile Delta-chi2=1 interval is[0.313608,0.349999].
This caveat is recorded, not hidden by changing the tolerance after fitting.

## Prediction result

| Quantity | LambdaCDM | Canonical constant-w scalar |
| --- | --- | --- |
| BAO-trained Omega_m | 0.29746182 | 0.29769349 |
| BAO-trained w | -1 fixed | -0.91189914 |
| BAO chi-square | 10.271041 | 9.041047 |
| Held-out SN chi-square | 1406.608041 | 1402.486386 |
| SN common magnitude offset | 23.796141 | 23.810911 |

The offset is for dimensionless distance convention, not an absolute SN
magnitude measurement. Held-out improvement T=**4.12165560**. This is a plug-in
predictive chi-square comparison; not a Bayes factor or a posterior-predictive
likelihood marginalized over cosmological parameters.

## Null calibration and sensitivity

Fixed1024 independent scientific cases:256 nulls at each Omega_m=0.28,0.30,0.32,
plus256 injections at Omega_m=0.30,w=-0.8. BAO was refitted in every case;
SN retained its covariance and free offset. SeedSequence(20260922),32 process
workers, one native numerical thread per worker. Final compute run8.82seconds.
No cases were discarded. Every task, optimizer start and score is retained.

| Null Omega_m | T >= observed /256 | Plus-one p |
| --- | --- | --- |
| 0.28 | 2 | 0.0116732 |
| 0.30 | 1 | 0.0077821 |
| 0.32 | 2 | 0.0116732 |

Worst tested-grid p=**0.01167**, missing the preset p<0.01 follow-up gate.
This is a coarse Monte Carlo estimate: at2/256 exceedances the95% binomial
interval for the underlying tail probability is[0.000948,0.027935]. Thus the
miss is NOT a confident distinction between p=0.009 and0.012, and NOT an
exclusion of the model. These three null points do not certify a global
composite-null test. Public-data familiarity and wider historical theory
selection also prevent treating this as blind discovery significance.

223/256 w=-0.8 injections pass the exact primary empirical-p rule:87.11%
power,95% binomial interval[82.38%,90.96%]. This is sensitivity at ONE specified
injection, not discovery probability or power near every allowed w. It omits
the unfinished calibration gate, so is not the full pipeline's success rate.
No extra simulations were added to chase the near-threshold result.

## Calibration limitation

The downloaded separate CALIB covariance cannot be safely decomposed as
STATONLY+K using the current STATONLY file: on the selected rows, the difference
has minimum eigenvalue-0.093976 mag^2. That is far larger than rounding error.
CALIB itself is positive definite; its difference from STATONLY is not.
The grouping-file convention/order/statistical baseline is not sufficiently
documented in inspected release material. This does not invalidate the full
published likelihood. We did NOT clip eigenvalues, relabel files, or invent K.

Consequently the proposed extra-calibration-budget competitor was NOT fitted.
Do not describe this batch as a completed three-model comparison. The main fit
already uses full published calibration/systematic uncertainty. Resolving the
separate response covariance is a specific next input requirement, not a reason
to replace the held-out dataset after seeing residuals.

## Verification and provenance

- Twelve focused tests pass. Input dimensions, Git blob hashes, raw/compressed
  SHA256 receipts and positive-definite full covariances verified.
- Independent analytic-distance/quadrature checks, known-model recovery,
  correlated nuisance projection, finite-sample decision and optimizer fallback
  covered by tests.
- 48-versus96-node quadrature changes predicted magnitudes by at most
  3.55e-15. Adding fixed Omega_r=0.00009 shifts T to4.15945 and best-fit w
  to-0.911225; the small-gain sign is unchanged. No radiation-specific simulation
  significance is claimed.
- Offline replay with FOUR workers reproduces the observed fit and all1024
  case records exactly, including optimizer traces. This tests reproducibility,
  not independent validation of the underlying scientific assumptions.
- 114 failed L-BFGS-B starts are retained; other starts converged. Case131 needed
  the documented Powell fallback. Across excluded failed starts, the largest
  improvement over the accepted optimum was only4.93e-13 in BAO chi-square.
- First attempt's one failed case and subsequent power-reporting correction
  remain documented in `cross_probe_execution_notes_20260922.md`. Canonical
  final results supersede earlier attempt summaries; no extra independent seeds.
- Every executed final artifact is hashed in `run.json`; code snapshots saved.
  Offline verification record and12-test log are in
  `data/derived/cross-probe-v1-verification/`.

Source receipts: `data/index/cross_probe_sources_v1.json`. Original repository
URLs, immutable versions, file lengths and hashes are sufficient to re-download.
New source payload99,014,774bytes, stored losslessly in19,137,026bytes.
Cumulative counted source acquisition2,316,617,622bytes. Three attempt folders
use about5.7MiB combined. Free disk after execution132,104,876,032bytes,
above100GiB floor. No installs, paid work, outreach or background jobs.

## Reproduce locally

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/cross_probe_fetch.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/cross_probe_verify.py
```

Fetch verifies cached files without re-downloading. Verifier replays the frozen
analysis with four workers and checks final artifact hashes. To create a fresh
full execution, `cross_probe_analysis.py --workers 32 --output NEW_DIRECTORY`
uses the same fixed cases; it refuses to overwrite an existing output folder.

Diagnostic figure: [predictive test](../data/derived/cross-probe-v1-verification/predictive_test.png).
Rules: [frozen contract](cross_probe_contract_20260922.md).
Exceptions: [execution notes](cross_probe_execution_notes_20260922.md).

## Next decision

Do not promote this model or claim new physics. Resolve the calibration
response provenance, then propose a new fixed analysis if justified. Do not
inflate simulation counts or switch SN samples until a preferred p-value
appears. Additional data may improve a future test; this result does not
demonstrate a new law, a solution to Hubble tension, or a GR/quantum bridge.
