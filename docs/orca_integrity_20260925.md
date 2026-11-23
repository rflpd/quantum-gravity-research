# ORCA Table Integrity

The preceding release-acquisition turn made progress. This batch independently
read the acquired ROOT file and passed bounded structural checks; no physics
fit or decoherence constraint was performed.

## Execution

- Installed `uproot==5.6.8` in the existing local virtual environment.
- Ran `.venv/bin/python -W error scripts/orca_integrity.py`; exit zero.
- Report: `data/derived/orca-integrity-v1/report.json`.
- Report records input receipt hash, runner hash, Python and dependency versions.
- Revalidated SHA256 of all five release files before reading.

## Results

Observed events: 5828 total, comprising 1868 high-purity tracks, 1958 showers,
and 2002 low-purity tracks. The total agrees with the primary publication
abstract: https://arxiv.org/abs/2408.07015 . This is a sample-count cross-check,
not an independent reproduction of the published likelihood.

900 data rows, 900 atmospheric-muon rows, 592099 neutrino response rows,
matching the release documentation. There are 427 positive-count observed
bins. Response has 189 zero-weight rows; the README's description of only
filled entries should not be interpreted as strictly positive weights.

Muon template weight totals by the same class order are 12.589804982597164,
39.13661905089106, 154.61649788043192. These are supplied template values, NOT
newly fitted background estimates. Neutrino raw W sums are not event counts:
they still require flux and transition-probability weighting.

All reconstructed downward-going bins have zero data and muon weight; the
response contains only reconstructed upward-going rows. All three classes
are present. Response includes neutrinos and antineutrinos of all three
flavors. True zenith coverage remains full-sky; do not discard true downward
entries solely because reconstructed directions are selected upward-going.

Checks passed: expected entry counts; finite values; nonnegative W and WE;
zero W implies zero WE; integer nonnegative observations; unique joint table
keys; integer one-based bin indices in range; monotonic axes. ROOT and JSON
edges agree within rtol1e-5 (JSON reconstructed energies are rounded). ROOT
centers match geometric energy centers and arithmetic cosine centers within
rtol1e-12/atol1e-14. Exact numerical axis differences are retained in the report.

## Next

Pin the collaboration's released code and flux, then resolve the exposure
normalization and nuisance-response inputs identified in the release gate.
Use the ROOT axes for calculations to avoid mixing rounded JSON edges with
stored centers. Establish baseline spectra with Earth matter propagation
before any modified-model fit. No reason to start a broad parameter scan yet.
All jobs finished; overall research goal unresolved; no discovery.
