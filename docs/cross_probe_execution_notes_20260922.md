# Cross-probe execution deviations and open gate

Frozen contract remains unchanged and source receipts retain its hash.

## Source verification before fits

All seven specified files were acquired, Git-blob verified and SHA256 receipted.
On the fixed1590-row subset, the separate CALIB file has positive minimum
eigenvalue0.00072797 but CALIB-STATONLY has minimum eigenvalue-0.09397599
mag^2. This is not roundoff. These files cannot be assumed to provide compatible
additive covariance components. No eigenvalue clipping, covariance invention,
reordering or calibration-scale fitting was performed. The published full
STAT+SYS matrix is positive definite and is used unchanged in the primary test.
This does NOT establish that the collaboration's likelihood is invalid.

The calibration-only comparison is incomplete. Need a documented calibration
response covariance and matching statistical baseline/order for this exact
release, or original systematic-response vectors. README and inspected original
CosmoSIS likelihood do not resolve the grouping file compatibility. Existing
full covariance already includes calibration; it is not a statistical-only fit.

## Attempt1 and numerical repair

`data/derived/cross-probe-v1/` is retained unchanged, including executed code
snapshot. 1024 predefined simulations were attempted; one null_028 case had
all three L-BFGS-B starts report failure. No valid full calibration summary
exists for attempt1. Its automatic NO_SURVIVING_CANDIDATE status was too coarse:
read it as INCOMPLETE_SIMULATION_VALIDATION, not a scientific rejection.

Implementation repair after observing this failure: when ALL three extended
starts fail, run bounded Powell from the lowest-valued failed start; retain
failed starts and fallback status. No parameter bounds, statistic, data cuts,
model, truth, seed or acceptance threshold changed. Rerun exactly the same1024
tasks in `data/derived/cross-probe-v1-repaired/`. This is a documented numerical
retry, not1024 additional independent scientific trials. Executed source
snapshots are now saved automatically and incomplete simulations get a distinct
status. Never silently discard failed cases when calculating a p-value.

The observed SN-only LambdaCDM profile optimum is0.331576, compared with the
paper's0.334 posterior summary. This passes the prespecified0.003 tolerance,
but is not a bitwise reproduction of the collaboration's full inference chain.
DESI-only Omega_m and hr_d reproduce the published Eq17 central values closely.
No tolerance was changed after inspection.

## Reporting-rule correction and final replay

The repaired1024-case run completed. Review then found that its injection-power
summary used a99th percentile approximation, not the exact frozen finite-sample
plus-one p<0.01 rule. Corrected power counting to apply the SAME empirical p rule
to every injection. Added a regression test where two exceedances must fail and
one must pass. Observed T, null scores, observed p and decision are unaffected.
The repaired run's power summary is superseded. Final canonical execution is
`data/derived/cross-probe-v1-final/`, rerunning the identical tasks with this
reporting fix. No new independent scientific trials or new selection threshold.
The final result is subject to an additional offline replay, not another model
search. Both earlier attempt directories remain intact.
