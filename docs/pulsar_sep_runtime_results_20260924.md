# Timing runtime gate: resolve clock coverage before building

2026-09-24. Previous batch made progress on table reproduction. This batch
traces coordinate conventions, inventories local build tools, identifies a
historical source candidate and changes the next action because its clock
coverage is inadequate for an authenticated replay. No physics discovery.

## Source trace and diagnostic

Nutimo Constants.h defines errortype=float and value_type=long double.
Fittriple-init.cpp assigns Tempo2 toaErr into that float buffer; the getter
returns double. This supplies a source path consistent with the exact
float32 roundtrip found in the saved errors. It does not authenticate the
original compiled binary.

Parameters.cpp sets timeshift=treference. Fittriple-init.cpp forms
toas=Tempo2 bat-timeshift, including after astrometric/dispersion updates.
The PL3 reference epoch is56492.297192640595000 MJD. Adding it to the saved
time coordinate and comparing by index with site arrival times gives implied
corrections from-417.802744878 to585.207433415seconds. These are a coordinate
diagnostic, NOT a new delay measurement or independent barycentric validation.
Record identity remains unproven without the full conversion/provenance.

Receipt: data/derived/pulsar-sep-runtime-v1/checks.json. It pins source,
parameters, data, script and pre-calculation scope.

## Local environment

Tempo2 was not found on PATH. C++, Fortran, make, pkg-config and MPI compiler
wrappers are present. dpkg reports Boost1.83, LAPACK3.12 and GCC meta-package
13.2, plus autotools. libgsl-dev and libcfitsio-dev are not registered by that
query; this is not a proof no equivalent library exists in other environments.
The author's older versions remain different. No package was installed.

A targeted rg search in /usr/local,/opt and the local .tools tree found a
Tudat DE430-related SPICE kernel but no identified matching Tempo2 runtime.
Do not substitute that kernel on the basis of its name: format, contents and
timing conventions would require qualification. No exhaustive disk search or
claim of universal absence is made.

## Historical source candidate and clock gap

The [IPTA Tempo2 repository](https://github.com/ipta/tempo2) GitHub API query
for the latest reachable commit before2021-04-30 returned
f9fd985de1bf923afe2f98fd9207a291abf4f5e2, dated2021-03-29.
This is a reconstruction candidate consistent with the month described in
the author's README, NOT proof it is their exact source. The tree query was
not truncated. Candidate paths, git blob hashes and sizes are recorded in
data/index/pulsar_sep_runtime_candidates_v1.json.

The tree contains DE430.1950.2050, observatories.dat, tai2tt_bipm2019.clk and
ncyobs2obspm.clk. Inspection of the [candidate Nancay clock tail](https://raw.githubusercontent.com/ipta/tempo2/f9fd985de1bf923afe2f98fd9207a291abf4f5e2/T2runtime/clock/ncyobs2obspm.clk)
shows a last pre-sentinel entry at59283.583333, followed by99999.999999 with
the same correction. Our data extend to59480.159759980791637. Thus the
large terminal date must not be counted as independently measured coverage.
We have not established whether the authors used a later clock file, nor
computed the resulting timing bias. No clock-file defect or paper error is
claimed.

The [IPTA BIPM2019 clock page](https://ipta.github.io/pulsar-clock-corrections/T2runtime/clock/tai2tt_bipm2019.clk.html)
also explicitly marks a bogus last correction and describes extrapolation.
It covers a different link in the clock chain, not the missing Nancay segment.
The2020 author-release landing page was inspected; its listing alone does
not establish a2021 clock solution. No old-release downloads were made.

These were live metadata/text reads. No additional raw source files were
retained; the candidate ledger is a manually recorded derived index. Existing
acquisition byte totals remain unchanged.

## Frozen replay target

For a later fixed-parameter PL3GR-max-bestfit replay, choose absolute chi2
drift<=0.02. With identical uncertainties, a sufficient condition on the
whitened residual difference is

    ||delta r|| <= 0.02/(sqrt(chi2_ref+0.02)+sqrt(chi2_ref))
                = 8.02911270593e-5.

Cauchy-Schwarz bounds the drift by2*sqrt(chi2_ref)*||delta r||+||delta r||^2.
Tests verify the bound and a failing doubled-norm control. This is a chosen
numerical acceptance gate, not achieved precision, a physical sensitivity
forecast, or proof of independent correctness. A fitted offset diagnostic
cannot replace the unaligned comparison without being reported separately.

## Next bounded action

Resolve the Nancay->Observatoire de Paris->UTC/TAI clock chain through the
last data epoch. Inspect pinned clock-maintainer history and headers to find
a measured-coverage candidate and record all dependencies. Keep BIPM2019
matching explicit. Proposed cap:5MiB source/metadata, serial access, no
install/build or fit until clock lineage is sufficiently specified. Newer
runtime files may support a reproducible reconstruction but cannot be called
the original runtime without provenance. Do not infer coverage from a huge
sentinel date, replace clocks with zeros or trim late observations silently.

Once inputs are pinned, budget an isolated one-baseline build separately;
exclude optimizer/MCMC paths and preserve all original archives. The broad
goal remains active. This is a dependency/provenance issue with available
next actions, not a reason to mark all research blocked.

## Verification

Seven focused tests pass in1.087s:2 new runtime/bound checks and5 residual
checks. No full suite rerun. Runner completed; no running process, installation,
author-code execution, fit, deletion or outreach. Reproduce offline with:

```bash
.venv/bin/python -m unittest tests.test_pulsar_sep_runtime_gate tests.test_pulsar_sep_residuals
```
