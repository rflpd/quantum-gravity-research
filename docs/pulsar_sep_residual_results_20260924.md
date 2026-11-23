# Saved pulsar residual statistics reproduced

2026-09-24. Previous batch made progress acquiring the analysis products.
This batch independently reproduces selected published statistics from those
products, without author code, a timing-model integration or a new fit.
No new physics or independently confirmed gravity limit is claimed.

## Calculation

Selected exact NPZ member copies and hash-pinned results are in
data/derived/pulsar-sep-residual-v1/. The frozen runner verifies the source
archive hash and inspects ZIP/NPY headers before allow_pickle=False loading.
Each product has numeric res,errs,toas vectors of12474 entries and integer
npar. No object array was loaded. Acquisition bytes added:0.

| Released product | k | chi2 | chi2/(N-k) | Table AIC | Table BIC |
| --- | ---: | ---: | ---: | ---: | ---: |
| PL2GR mean | 30 | 15531.8636962 | 1.2481407663 | 15591.8636962 | 15814.8057489 |
| PL3GR max-bestfit | 31 | 15511.8862580 | 1.2466355588 | 15573.8862580 | 15804.2597125 |
| PlanetGR max-bestfit | 32 | 15514.3223059 | 1.2469315469 | 15578.3223059 | 15816.1271622 |

Formulas: chi2=sum((res/errs)^2), AIC=chi2+2*k, BIC=chi2+k*log(N).
Independent Python math.fsum and NumPy reduction agree within the frozen
relative1e-12 tolerance. Planet minus PL3 is2.43604793 in chi2,
4.43604793 in AIC and11.86744969 in BIC.

All9 predeclared rounded checks against
[2411.10066v2 Tables2/3](https://arxiv.org/html/2411.10066v2) pass.
The Table3 count footnote is inconsistent with these12474-entry products,
while its selected numerical row agrees. This is not evidence of an incorrect
fit. Table2 already states12474 in its own note. Neither the small model
difference nor this documentation issue is a new result about gravity.

## Normalization and alignment

Static interface inspection documents timing residuals and errors in
microseconds (python_Fittriple_interface.pyx:276-295); stored ToAs use a
different representation from the original decimal topocentric arrival
times. A full independent conversion has NOT been performed.

Across all3 products the stored ToA vectors and error vectors are exactly
equal. For every record in order, stored errors equal the original timing
file errors converted to float32 then back to float64. Maximum difference
from original decimal-to-double errors is4.65393e-7 microseconds, relative
5.76575e-8. This validates the numerical roundtrip explanation, not the
precise historical code path that caused it. It also excludes an extra
approximately1.12 EFAC factor in these particular stored error arrays.

These checks support consistent record order, but do not prove complete
record identity: no frequency/filename identity fields are present in the
selected NPZs and the independent barycentric transformation remains open.
The companion alignment.json explicitly retains that limitation.

Weighted residual means are about-2e-6 microseconds. Subtracting them alters
chi2 by less than2.6e-8, far below table rounding. Centered values are saved
as diagnostics, not substituted after seeing the table. The table convention
uses the unscaled uncertainties and stated k; optimizing EFAC or integrating
over an offset would require an explicit statistical target and normalization.
No Bayesian evidence, null significance or model probability was computed.

## Decision and next work

Close the selected table-arithmetic concern: the missing author helper does
not prevent this independent numerical reproduction. Do not repeat this table
or expand to all model rows merely to accumulate passing tests. The original
source-code API gap remains documented and unmodified.

Next qualify a costed timing-runtime baseline: inventory available local
Tempo2/build resources; locate exact clock, ephemeris, observatory and time
scale inputs; trace how the saved ToA representation is formed. Freeze a
single PL3 reference replay with a required residual tolerance BEFORE any
installation or fit. If historical input versions are unavailable, quantify
what can be compared instead of declaring equivalence to the original run.
The proposed new test remains an epoch-stability/physical-discriminator
question and needs a prior-art and information-content check, not a claim
that another reproduction itself advances the fundamental theory.

Before production, establish a distinct prediction and a feasible nuisance-
aware test. The current dataset supports an empirical gravity candidate,
not a unique quantum-gravity interpretation. Heavy-curvature results and
the fixed allfield benchmark's observational no-go remain unchanged.

## Verification and provenance

Frozen scripts: pulsar_sep_residuals.py and pulsar_sep_residual_alignment.py.
Contract: pulsar_sep_residual_scope_20260924.md. Original archive and data
unchanged; checks.json and alignment.json pin their respective inputs.
Session25693 completed successfully; no active computation remains.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_pulsar_sep_residuals tests.test_pulsar_sep_analysis tests.test_pulsar_sep_model tests.test_pulsar_sep_inventory
```

17 tests pass in4.401s, including5 new tests. Coverage: exact product hashes,
statistic replay, synthetic arithmetic/error rejection, object/string-array
rejection, exact float32 uncertainty correspondence and alignment provenance.
Earlier author-source AST parsing still emits its documented invalid-escape
SyntaxWarning; no execution is involved. No new raw downloads, installations,
author execution, fits, external outreach, deletion or full-suite run.
