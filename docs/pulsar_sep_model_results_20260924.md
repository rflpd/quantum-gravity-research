# Timing model source qualification

Date:2026-09-24. Previous turn was progress: data and selection-mask
verification. This batch establishes a source map and names the remaining
baseline inputs. No author software executed and no physics discovery.

## Acquisition

The pinned [Zenodo release](https://zenodo.org/records/13899771) source
archive nutimo.tar.bz2 is245,918bytes with published MD5
d2b7896291f00f0a70613248af3c78fb. Verification passes. Local SHA256,84-member
inventory, retrieval URL/time and code/scope hashes are in
data/derived/pulsar-sep-model-v1/inventory.json. Total retained acquisition
for the two pulsar batches is746,294bytes. No analysis archive acquired.

## Static map

Member names below are within the immutable archive, not installed modules.
Machine-readable anchors: data/index/pulsar_sep_model_map_v1.json.

| Requirement | Source location and status |
| --- | --- |
| Gravity parameter | Parameters.cpp:1625 onward assigns symmetric pulsar-other coupling factors1+SEP_D; separate PN parameters remain. |
| Likelihood | Fittriple-compute.cpp:455 onward returns per-ToA -chi2/(2*N*EFAC^2)-log(EFAC), with upstream weighted mean removal when enabled. |
| Prior | MCMC_lnposterior_functions.h contains several wrappers, including fctFittriple_gaussprior. Actual run entry point/configuration not yet established. |
| Timing reference | Fittriple-init.cpp reads Tempo2 par/tim files, computes barycentric times, and initializes integer pulse turns. Initial solution matters. |
| Nuisance model | Fittriple-compute.cpp RN_PL branch uses explicit harmonics; special-case parameters reuse quadrupole slots. Do not substitute a generic GP model. |
| Derivatives | Compute_gradients.cpp uses centered residual differences in parameter-scale coordinates; not an analytic Delta response. |
| Dependencies | README lists Boost1.55, Minuit5.34.14 and Tempo2 from April2021 for this paper; that date is not an exact git revision. |
| Runtime resources | No resources/, ressources/ or third_party/ members in the acquired archive. |
| Published run inputs | Generic Parfile_example and TheFakePulsar examples are not the published Planet/PL3 configurations. |

This is source inspection, not proof that every branch is correct or was used
in the paper. The numerical example has an integrator setting and placeholder
parameters that must not be promoted to a production run configuration.
Likewise comments referring to posterior or marginalization do not by
themselves establish an exactly normalized marginal likelihood with EFAC
varying. Reproduce the declared statistical target before comparing evidences.

## Two cautions to carry forward

1. In Compute_gradients.cpp:121-146, the retry loop evaluates residuals at
   plus/minus dx/2, changes dx on rejection, and after five retries warns
   but still divides by dx. If the final retry fails, the denominator is
   the updated, unevaluated step: the output can differ by a factor10 or0.1
   from the last computed centered difference. This is a conditional static
   control-flow finding, not a demonstrated error in any published result.
   We did not execute that utility or establish that the authors used an
   exhausted-retry output. Future use must fail closed on this condition
   and independently verify derivative convergence. Do not modify the
   archived source or silently use an unversioned patch.
2. [Paper v2 Appendix C](https://arxiv.org/html/2411.10066v2#A3) Table3
   footnote names13534 observations. Its PL2 mean row gives chi2=15531.9,
   Npar=30 and reduced chi2=1.24814. The rounded ratio agrees with
   15531.9/(12474-30), not15531.9/(13534-30). This supports a footnote/count
   inconsistency, not use of the wrong timing data. Our file audit independently
   found12474 active selected records. Resolve against actual analysis
   products before attributing any inference consequence.

The paper's Appendix C already discusses optimizer-start sensitivity. A
fresh local optimum or repeating the planet/noise comparison is therefore
not sufficient novelty. This batch does not establish that our suggested
epoch-stability test is absent from all prior work.

## Decision

Source-access gate passes. Baseline execution remains unqualified, with
specific missing inputs rather than a generic claim that data are unavailable.
The next useful action is now to inspect the published Analysis archive:
actual Planet/PL3/SEP parfiles, likelihood outputs, start points, reference
residuals and runtime resource references. Its pinned metadata declares
247,273,012bytes and MD5 872aa3d26b06cd0d3e34cb5f954fa75b. This acquisition
is now scientifically justified by the named missing inputs, not by a desire
to collect more timing data. It was not performed under this batch's2MiB cap.

Next batch contract: one serial download,<=256MiB acquired source,100GiB
free reserve,30s per-request timeout and600s wall limit; retain partial
provenance on failure. Stream an inventory without extracting arbitrary
paths or executing pickle/notebook/code contents. Select small text model
inputs for static inspection; no dependency installation or author-code
execution yet. Locate exact runtime resources, then cost a baseline replay.
Do not infer a confirmed model or seek anomalies before this gate passes.

Broader objective remains open. This gravity-test candidate does not itself
derive quantum gravity or supersede the heavy-curvature null/control results.

## Verification

```bash
.venv/bin/python -m unittest tests.test_pulsar_sep_model tests.test_pulsar_sep_inventory
```

Eight tests passed in2.381s, four new plus four previous. New checks cover
acquisition/member/hash replay, source-map anchor locations, absent bundled
runtime directories, and table-denominator arithmetic. Anchor tests are
navigation/integrity checks, not semantic or dynamical validation. No full
suite rerun, compilation, fitting, external contact or active job.
