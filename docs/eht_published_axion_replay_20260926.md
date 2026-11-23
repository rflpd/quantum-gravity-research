# Published axion calculation: conditional replay

## Outcome

Reproduced the numerical calculation in the released2017 axion-analysis
notebook for all five reconstruction methods. Independent vectorized code
agrees with the reviewed author numerical functions to relative error below
2.8e-15 across their100-point alpha grid. This is a reference-code replay,
not a new axion constraint, independent observational replication or discovery.

The missing2021 intrinsic-variability covariance is not supplied by this
repository. Do not import its zero-central-difference assumption as an empirical
drift prior. Close this reference-code audit; another replay would not improve
the physics claim without genuinely new inputs.

## Provenance

Author repository:
https://github.com/XueXiao-Physics/Axion_EHT_2021
Pinned commit6eea903c704db53110ed426be5b18c02f2e9533d.
26notebook, data and documentation files downloaded under
`data/raw/eht-published-axion-v1/`; each verified against Git blob SHA1 and
recorded local SHA256. PNG/JPG/PDF illustrations were not downloaded.
The remote recursive tree reports no truncation.

Acquisition: `scripts/eht_published_axion_fetch.py`.
Replay: `scripts/eht_published_axion_replay.py`.
Output: `data/derived/eht-published-axion-replay-v2/report.json` and five CSVs.
The full notebook was not executed. Only inspected FunctionDef nodes for
Amp_Delta_grid, waveform, gen_calc_norm_chisq, quantile95 and
calculate_ul95_with_data were compiled as the reference path. Notebook plots,
top-level execution and output-writing code were excluded. All downloaded
checksums were reverified before evaluation. Independent path uses spline.ev,
np.sinc and separately implemented vectorized phase/likelihood calculations.

Paper cross-check: pinned2105.04572v2, Statistics section, page13 Eq12-14,
visually inspected; main text explains zero-central differences and the
sqrt(2) error prescription. Code uses a finite log-uniform coupling grid,
uniform phase marginalization, diagonal Gaussian terms, and a saturated-cloud
template. The paper discusses uncertainty from intrinsic astrophysical variation;
the replay is conditional on its adopted simplifications, not a refutation.

## Numerical outcomes

Example values from the released discrete-grid convention:

| Reconstruction | Day-pair bin counts | c95 at alpha0.1 | c95 near alpha0.24848 |
| --- | --- | ---: | ---: |
| polsolve | 26+32 | 10.02215 | 0.79245 |
| DMC | 17+27 | 15.97059 | 1.25162 |
| eht-imaging | 29+27 | 11.99463 | 0.91564 |
| LPCAL | 25+28 | 13.77149 | 1.10748 |
| Themis | 21+26 | 13.71575 | 1.09084 |

These c95 values are conditional posterior quantiles from existing code, not
observational results newly derived by this project. No new units/coupling
translation, parameter search, posterior coverage or telescope-data fit added.

## Convention warnings retained

The input CSV sigma column includes signed fitted widths. The likelihood squares
them, so signs do not affect this calculation. The initial replay asserted
strict positivity and stopped. Version2 instead requires finite, nonzero widths,
retains the exact signed inputs, and reports negative counts. No file was fixed
or deleted. The failed v1 directory is not a successful result.

Notebook plotting strings produce harmless SyntaxWarnings during AST parsing;
plotting code was not executed. The template covers alpha0.10-0.44 while the
notebook evaluates0.10-0.45 (3grid points beyond the template range). These
points are kept for literal code comparison only and are not validated physical
predictions. The notebook also uses a discrete cumulative sum on its log grid,
which we preserve rather than silently replacing with a continuous integral.

The paper describes53polsolve bins in the pinned manuscript while this released
CSV pair contains58. We have not established the exact code/data revision that
generated the publication figure. Therefore matching these functions does NOT
establish exact published-figure reproduction. No manuscript-error claim made.

## Disposition and next action

The EHT2021 axion branch remains conditional and unqualified for an empirical
claim. We now have real verified data, explicit forward-model failures, nuisance
identifiability tests, quantitative prior requirements and a reference replay.
Those are useful falsifications and reproducibility artifacts, not evidence
for quantum gravity. Retain them and avoid further small benchmark loops.

Before resuming a physical axion fit, require either independently justified
time-resolved polarization nuisance inputs or a demonstrably identifiable new
observable with calibrated likelihood. If neither is available, return to the
project's broader route inventory and select a different measurable prediction;
do not redefine success as another synthetic detector or a known result.

Both acquisition and replay are terminal;26input checksums and500quantile
comparisons passed. No outstanding process, author contact or external review.
Overall goal remains active and incomplete.
