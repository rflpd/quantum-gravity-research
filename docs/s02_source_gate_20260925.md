# S0-2 Source And Reproduction Gate

## Selection

Previous turn closed the nonlinear-bath enhancement lead. Reviewed the route
inventory and searched local docs/scripts for S0-2 and 1907.10731; no prior
analysis of this release was found. Existing pulsar, ringdown, clock and
cosmological closures are not reopened. S0-2/S2 orbital observations offer a
specific black-hole observable, not a direct measurement of quantum gravity.
This is a locally untested release, not newly discovered astronomical data.

## Primary Release

[Do et al. Caltech record](https://authors.library.caltech.edu/records/sgk8r-c8d85)
lists reduced measurement tables S1/S2, supplementary documentation,
and describes a published relativistic-redshift result consistent with GR.
It references sampling chains S3, but S3 is absent from the displayed attachment
list. The published result is not our reproduction or discovery.

Correction after full-paper inspection: Data S1 is RV, Data S2 is astrometry
(supplement Tables S2 and S5 respectively). The initial note reversed them.
See `s02_release_closure_20260925.md` for the completed access/likelihood gate.

The three attempted table/supplement downloads returned HTTP403 locally.
Browser retrieval also failed, displaying dated signed-storage redirects.
That suggests a delivery issue but does not establish its cause. Do not claim
authentication is required, modify signatures, or retry indefinitely.
`scripts/s02_source_gate.py` records URLs, expected archive checksums, times and
errors in `data/raw/s02-source-gate-v1/receipts.json`. No observation rows or
supplement PDF were acquired by that script.

## Available Software

[Official software record](https://zenodo.org/records/3305315) supplied
`orbitfit.zip` and `cadence_tool-f38ceb803732.zip`, total 2,377,358 bytes.
Both matched repository MD5; SHA256 and restore URLs are recorded in
`data/raw/s02-source-gate-v1/software_receipts.json`.

ZIP listings inspected without extraction or execution. The orbitfit archive
contains Fortran source and a makefile, not the published measurement tables.
Reading `starsMod.f90` shows external astrometric/RV file inputs, MJD conversion,
instrument labels and separate instrument masks. The scheduling archive contains
source, configurations and notebooks; its `inputTest.txt` is configuration,
not observations. Notebook-embedded outputs have not been audited and must not
be substituted for the released data. No fit, installation or compilation ran.

## Qualification Requirements

Retrieve the exact S1/S2 measurements and units, inspect the supplement for
selection masks, astrometric correlations, reference-frame nuisances, instrument
offsets, time/light-travel conventions, prior ranges and the published fit
configuration. Match the public code's inputs to those conventions. A checksum
match proves payload identity, not that the configuration reproduces the paper.

The first numerical task, if inputs qualify, is a fixed published baseline
replay. No alternative potential, redshift coefficient scan or claimed residual
until that replay passes predeclared checks. More compute cannot replace missing
data or nuisance definitions.

Independent validation is not yet secured. Another collaboration's S2 analysis
is a possible cross-check, but numerical release availability, shared epochs and
instrument/systematic independence must be established before pooling results.
Published summary agreement alone is not independent validation of our pipeline.

## Next Bounded Action

Read the accepted paper through its arXiv release, including any incorporated
supplement, and inspect one directly linked public publisher/repository route
for S1/S2 and S3. If exact numerical inputs and model configuration cannot be
qualified, close the empirical lane instead of recreating observations from plots
or building an uncalibrated orbit fit. The retained software can remain a small
reference artifact. No astronomical discovery or GR departure in this batch.
