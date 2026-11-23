# Compact-Dimension Results

2026-09-22. Approved steps1-5 executed. Classification:
**KNOWN RESPONSE + RESTRICTED DISCRIMINATION; NO NEW PHYSICS.**
Steps1-4 produced a worked calculation; step5 produced an experiment/likelihood
map, not an empirical fit. Broad quantum-gravity objective remains unfinished.

## Concrete Result

A massless scalar on a circle with source and detector localized at the same
extra-coordinate has normalized static potential F(r/R)=coth(r/(2R)). A uniform
source profile sees only the zero mode. This known result follows both from
the4D mode sum and the extra-dimensional image Green function. The fixed
equations, units, source assumptions and error bounds are in
`extra_dimension_contract_20260922.md`.

Fit an ordinary4D single-mediator alternative exactly at r=R and2R. At3R:

| Quantity | Circle | Matched one-mediator model |
| --- | --- | --- |
| Excess above the zero-mode response | 0.1047913930 | 0.0841881546 |
| Total normalized scalar response | 1.1047913930 | 1.0841881546 |

The held-out excess differs by19.6612%, or1.86490% of the total scalar response.
These are synthetic predictions, not measured differences. The matched rival
has amplitude4.3279068275 and range0.7614628596*R. No third-point refit.

## Sensitivity And Degeneracy

At separations r0,2r0,3r0, the fixed-center error interval refers to each EXCESS,
not the total potential or apparatus sensitivity. It omits separation and
zero-mode-calibration uncertainty. Errors are bounded intervals, not sigmas.

| r0/R | Held-out gap / circle excess | Critical relative error per excess | Single mode excluded for1% intervals? |
| --- | --- | --- | --- |
| 0.5 | 23.5004% | 6.6871% | yes |
| 1 | 19.6612% | 5.4675% | yes |
| 2 | 10.4994% | 2.7724% | yes |
| 4 | 1.7663% | 0.4455% | no |

The log-convexity statistic tests one exponential against a mixture. It does
NOT uniquely diagnose a circle, another dimension, or string theory. The complete
ordinary4D tower is equivalent. A finite tower approaches it with exact tail
2*exp(-(N+1)*r/R)/(1-exp(-r/R)); the selected N bounds potential error by1e-12
for every separation at least r0. This numerical tolerance says nothing about
unmodeled physics. At long distances, even a single mode becomes hard to distinguish.

## Step5: Actual Evidence

See `extra_dimension_evidence_20260922.md` for the physical map and provenance.
A conditional stabilized-circle gravitational sector has a tensor normalization
different from the scalar proxy. Its mode sum can be composed from actual
unit-Yukawa FORCE/TORQUE templates after integrating over apparatus geometry.
The code did not treat potential values as directly observed torques.

The inspected2020 Eot-Wash experiment reports a gravitational-strength Yukawa
range limit38.6um and a model-dependent extra-dimension limit30um. These are
published author results, not ours. A relevant2026 Stanford force experiment
publishes its likelihood but supplies the science datasets on request. Its
public code snapshot lacks required model arrays and an identified full science
release. Its quoted sensitivity around5-10um is many orders above unit-strength
gravity. No local observational refit, detection or new radius bound was produced.

We derived the missing joint-input requirement: a tower fit needs cross-template
overlaps, not merely one-mode likelihoods or exclusion curves. The evidence map
records the exact sufficient-statistic equations and channel-selection caveat.

## Verification And Artifacts

-24 primary responses: four separation scales x three separations x two profiles.
-9 focused unittest methods pass. Closed form versus KK sums, independent
  image sum with its own tail bound, force derivative/tail, fitted first two
  points, held-out result, radius recovery, exact error-box corners and invalid
  inputs checked. Tests are numerical verification, not independent peer review.
-Identical offline replay verified for calculation and source manifest. Runner
  refuses to overwrite a changed result. Contract, plan, script, tests, source
  manifest hashes and inputs are embedded in `result.json`.
-One worker/native thread; tests and numerical CLI each finish in under a second.
  No installs or author-code execution. No earlier science benchmarks rerun.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests -p test_extra_dimension_response.py -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/extra_dimension_response.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/extra_dimension_sources.py
```

Calculation: `data/derived/extra-dimension-v1/result.json`
SHA256 `4c978be171610d1f963c6a6f4cc2a0b7b2f893184916aeda40e63fa60013be37`.
Reading receipts: `data/derived/extra-dimension-v1/sources.json`.
Three full texts retained; all PDF extractions completed without warnings.
Original URLs, resolved URLs, versions, byte counts, retrieval times and local
SHA256 identities are retained. Hashes prove local integrity, not publisher
attestation. No fourth full text fetched. The failed supplement request returned
401; Nature's article page redirected unsuccessfully, so its published PDF was
read from the author's institutional mirror instead.

New retained source acquisition including receipts:3,623,321bytes.
Cumulative counted acquisition:2,217,602,848bytes. New derived files remain
well below the50MiB batch cap. Free disk was132,388,810,752bytes at the final
pre-documentation check, above100GiB. Everything stays local; no git commit,
publication, paid service, author contact or background job.

## Decision

We now have a quantitative restricted-model test and know precisely why it is
not evidence for an extra dimension. Do not spend more compute reproducing the
same equivalence or fit published limit curves as if they were raw likelihoods.
A future empirical batch requires the joint experimental inputs and an explicit
apparatus/selection treatment. That is a specific prerequisite, not permission
for an automatic open-ended download or literature loop.
