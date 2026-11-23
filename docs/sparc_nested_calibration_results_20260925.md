# Fixed-Seed Analytic Calibration Results

All32predeclared runs completed on32workers, without caps, warnings or numerical
failures. No astronomical data were fitted. The known two-mode likelihood and
prior were unchanged. Every run passes the historical.3absolute logZ-error and
.08left-mode-mass tolerances. This does not erase the earlier seed10021failure.

| Method / live points | Mean logZ error (SE) | RMS error | Mean reported error | Within1reported error | Within2 |
|---|---|---:|---:|---:|---:|
| rslice / 200 | -.01365 (.02446) | .06614 | .09626 | 7/8 | 8/8 |
| unif / 200 | -.01337 (.02450) | .06619 | .09626 | 7/8 | 8/8 |
| rslice / 800 | -.01619 (.02181) | .05992 | .04777 | 3/8 | 7/8 |
| unif / 800 | -.01621 (.02178) | .05987 | .04777 | 3/8 | 7/8 |

At800live points, standardized-error RMS is about1.24 for both methods. The
95%Wilson interval for7/8coverage is[.529,.978]; for3/8 it is[.137,.694].
These wide intervals do not establish that the reported errors have correct
coverage or that they are systematically wrong. Mean errors are smaller than
their measured standard errors. There is no demonstrated systematic bias in
this small grid; a stochastic near-threshold failure remains plausible.

The methods share seeds within live-point settings, and their estimates are
very similar. They must NOT be counted as32independent confirmations of evidence
accuracy. There are only eight realizations per configuration. The RMS error
did not fall by the asymptotic factor of two on this small seed grid; do not
infer a reliable convergence rate from these counts.

## Cost and verification

Reported likelihood calls total1021047: rslice200142990,unif20062791,
rslice800565981,unif800249285. Uniform proposals were cheaper in this1Dcontrol;
that does not predict their efficiency or mode coverage for5Dgalaxy likelihoods.
Maximum run time about50seconds. All62SPARC tests pass in the isolated environment.

Initialization warning handling was fixed without changing the target: each
proposal receives only its applicable keyword arguments, and construction now
falls inside warning capture. Previous source saved before editing in
`sparc-ddo154-nested-refinement-v1/runner_before_calibration.py`; its hash matches
the earlier design. Earlier failure records and manifests were not rewritten.

Artifacts in `data/derived/sparc-nested-calibration-v1/`: pre-run protocol/source
hashes,32raw weighted archives and result files in four configuration folders,
full environment inventory, and aggregate summaries with coverage intervals.
All input and raw sample hashes verified; all32unique configuration/seed pairs
accounted for. The protocol is `sparc_nested_calibration_protocol_20260925.md`.
All jobs finished. No independent external validation or new physics.

## Decision

Do not continue an open-ended calibration loop or choose seeds by their results.
The small grid supplies no repeatable control failure requiring a code repair.
It supports a NEW bounded galaxy-refinement design while retaining the failed
previous attempt. It does not retroactively satisfy that attempt's control gate.

Next freeze both pISO GP models at800live points with rslice and uniform
constrained proposals, two fresh seeds per method, explicit call caps, unchanged
priors and likelihood. Compare full16/50/84quantiles and tail weights across
seeds AND methods, separately from the old400live-point pilot. Report cap or
comparison failures without increasing budgets by default. Rare tails below
the absolute comparison floor must remain unqualified. No automatic expansion
to other galaxies, model-odds claim, or alteration of the local review packet's
scientific limitations is warranted.
