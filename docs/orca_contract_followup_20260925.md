# ORCA Release Contract Follow-Up

Previous turn made progress by establishing the response/weight distinction.
This bounded follow-up checks current public reader contents and pins the
actual ORCA decoherence analysis before any new-model work.

## Public Reader Inventory

`scripts/orca_contract_followup.py` acquired current reader tree
`461bd1d2655443caf29264646fc0a4a36c24b82e` and its README/calculation source.
Artifacts and SHA256/Git-blob receipts:
`data/raw/orca-contract-followup-v1/`.

Current `src/root/osc_opendata.jl` SHA256
`55b7694867a0322323cc1fa3888ed1f3593a3e153f8afc7017b66b1274315b9c`;
`diff -u` against the archived Zenodo reader returned0 with no differences.
The enumerated repository remains the reader, tests and example notebook,
not an identified release-construction/full nuisance-fit implementation.
This inventory covers this repository, not all collaboration code worldwide.

CERN release-review PDF request returned403 in the web tool; not retried or
bypassed. Public searches did not establish another accessible construction
code or detector nuisance template. Stop repeating this narrow search unless
a new concrete source is identified. This is a local input gap, not a global
statement that the information does not exist.

## Actual Decoherence Analysis

Pinned https://arxiv.org/pdf/2410.01388v2 ,733552bytes, SHA256
`ec606ea095b7e299295ca2009bf024208b42504e3a4e05b6a55e7ceef5d1c7b0`.
PDF and text retained. Primary-paper findings:

- January2020-November2021,510days,433kt-y,5828events. This matches the
  released sample's reported exposure/count, not proof of bin-for-bin identity.
- Phenomenological pure decoherence in the effective matter eigenbasis,
  conserving subsystem energy; relaxation omitted.
- Two fitted nonnegative strengths, with restricted relation
  Gamma32=(sqrt(Gamma31)-sqrt(Gamma21))^2. Do not independently vary all three
  rates or replace the generator with a generic arbitrary damping matrix.
- Energy law Gamma(E)=Gamma(E0)*(E/E0)^n, E0=1GeV, n=-2 or-1.
- OscProb used with15constant-density PREM layers. Our Neurthino/Ye0.5/depth2km
  implementation is a separate nominal baseline, not that exact solver setup.
- Spectral-index nuisance uncertainty10% in table2, whereas the standard
  oscillation paper's table5 reports0.3. Shared data do NOT imply shared priors.
- Fits profile both decoherence strengths, oscillation parameters, mass
  ordering/octants and nuisance parameters. Not a one-parameter fixed-baseline
  residual calculation.
- No significant departure from standard oscillations reported. Abstract
  90% limits at1GeV: n=-2 Gamma21<4.6e-21GeV,Gamma31<8.4e-21GeV;
  n=-1 Gamma21<1.9e-22GeV,Gamma31<2.7e-22GeV. These are published limits,
  NOT locally reproduced bounds or evidence of a quantum-gravity origin.

## Decision and Next Work

Do not claim a new search or discovery by implementing these already-published
models. Current public inputs support nominal response-folded predictions;
our faithful full nuisance replay and new empirical decoherence bounds remain
unqualified. Do not scan additional parameters around the8-11%unfinished
normalization-only mismatch.

Next useful work is a bounded model/identifiability assessment: identify what
physical assumption beyond this restricted pure-dephasing model would produce
a distinguishable, mathematically admissible signal, and which additional
calibration information is necessary to test it. Before allocating a scan,
require an explicit novelty/prior-art check, a null-limit control, and a
detector-uncertainty treatment. An idealized sensitivity study must remain
labeled conditional and cannot substitute for a measured result. Exact
response replay can reopen with a concrete missing-input source.

No further source-only loops or counterexample grids for the closed questions.
All jobs terminal; goal active and unresolved; no external review or discovery.
