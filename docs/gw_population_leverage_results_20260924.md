# Frozen control leverage diagnosis

## Result

The large importance weights reproduce on independent scalar evaluations of
the original rows. They are not evidence of unusual astronomical objects: these
are simulated injections. No weights, target support or detection thresholds
were changed. No new physics or calibrated population inference is established.

Script: `scripts/gw_population_leverage.py`.
Output: `data/derived/gw-population-leverage-v1/result.json`, including source,
script and frozen baseline hashes, top20 raw row indices and parameters.
Input and target remain those of `gw_population_control_results_20260924.md`.

## Evidence

Of 138,799 selected target-support rows, the top1/10/100/1000 contribute
1.136% / 5.943% / 16.434% / 37.475% of the importance sum respectively.

The leading row is zero-based index876702 in the verified source HDF. It has
source masses72.21996 and70.25444 solar masses, redshift0.02325147, mixture
weight5.4337267 and log(target/draw)12.8489939. It passes the O3 GstLAL, MBTA,
PyCBC BBH and PyCBC hyperbank FAR cuts. These are injection recovery labels,
not independent observations of an astrophysical source.

Mixture weight quantiles (min, median,90%,99%,max):
0.35956,0.88672,1.11192,5.43373,5.43373.
Log target/draw quantiles at the same ranks:
0.85358,5.67555,7.71411,9.60087,14.28196.
Thus the leading row combines a large density ratio and the largest mixture
weight, rather than a large mixture weight alone. These quantiles do not
decompose the proposal density into separate physical factors.

| Redshift interval | Selected count | Sum share | Squared-weight share |
| --- | ---: | ---: | ---: |
| 0.01-0.02 | 64 | 2.586% | 13.622% |
| 0.02-0.05 | 1,030 | 9.978% | 44.027% |
| 0.05-0.10 | 6,284 | 19.165% | 30.028% |
| 0.10-0.20 | 28,410 | 27.751% | 8.880% |
| 0.20-0.50 | 103,011 | 40.520% | 3.444% |

About87.68% of squared-weight concentration lies below z=0.1. This is consistent
with a low-redshift target/proposal mismatch for the artificial uniform-z
control; establishing its detailed cause requires the actual proposal law.
Squared-weight share is a concentration diagnostic, not a mixture variance.
FAR-only rows contribute85.84% of the sum and97.71% of squared weights;
SNR-only rows contribute14.16% and2.29%. No row passes both branches here.
No GPS-based observing-run mapping was invented; raw GPS and passing-search
names are retained for the20 most influential rows.

## Checks and next gate

Full source SHA256 verified again. Selection sum and maximum fraction agree
with the immutable baseline at relative tolerance1e-12. All20 leading weights
were independently recalculated from raw-row values with a scalar long-double
target formula, matching log weights within1e-12. Redshift-bin sums close.
Exact full-file replay passes:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_population_leverage.py --verify
```

Stop repeating this artificial-control audit. Next inspect the primary release's
proposal support and mixture-estimator uncertainty definitions, and establish
whether the intended scientific population has adequate coverage. Do not clip
large weights, treat row count as precision, or bootstrap stored rows as though
they were independent draws from a single proposal. A new physically motivated
population must have a separate predeclared scope, not replace this control.
Author production configuration remains unverified.

No acquisition, installs, deletion or running batch jobs. Cumulative acquisition
unchanged at3,590,815,143bytes. Prior heavy-curvature findings remain unchanged;
the standing GR/quantum research objective is still open.
