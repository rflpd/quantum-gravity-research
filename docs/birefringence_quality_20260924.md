# Birefringence sample integrity

Date: 2026-09-24. Previous turn classified as progress: schema and physical
scope qualified. This batch reads sample values for frozen descriptive checks.

## Results

All 40 events, containing 1,097,803 samples, pass finite-column checks, sky
coordinate ranges in radians, positive distances, and nonnegative correction
weights with positive totals. No negative ssb_coeff or kv5_eff values occur.
Their extrema are recorded only as observed support, not as inferred priors.

Correction-weight ESS divided by sample count ranges from 0.22487807404621396
to 0.9974930796071364. ESS = (sum w)^2 / sum(w^2), evaluated after scaling
to avoid overflow. This measures weight concentration, not independent chain
sample count, mixing, likelihood accuracy or physical significance. No events
were removed based on these diagnostics. No anomaly statistic computed.

Four focused unit tests passed: uniform weights, concentration in one entry,
independent analytic formula with extreme rescalings, and invalid inputs.
Exact result replay passed. Full project suite not rerun; no shared analysis
code modified. Artifact: `data/derived/gw-birefringence-v1/quality.json`.

```bash
env OPENBLAS_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_birefringence_quality -v
env OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/birefringence_quality.py
```

## Remaining inference requirement

The curated archive does not establish full prior support or the exact
ssb_coeff-to-kv5_eff transform. No cosmological conversion was guessed or fit
from the samples. Searching installed local Python/config sources and two
targeted web queries for these field names returned no matching implementation.
That does not prove metadata are unavailable.

The official companion [Zenodo record 21403342](https://zenodo.org/records/21403342)
lists a 1.2 GB SSB.zip with publisher MD5
`48ce76c91463bf7ed650961101b8b3e5`. It describes fuller HDF5/PESummary products.
No bytes from that ZIP downloaded and no assertion that it contains usable
priors has yet been verified. DOI redirect failed in the browser tool; the
direct record URL worked. This is not an archive-download failure.

Next single bounded metadata acquisition: inspect the ZIP directory remotely
or its preview, select one event product by fixed name order, and retrieve
only that member if range access allows (cap 128 MiB transferred/retained).
Require HTTP range and ZIP CRC checks; do not claim full-archive MD5 validation
from a partial member. Inspect its priors/configuration before any inference.
If selective retrieval is unsupported or lacks the required metadata, report
the exact remaining input and stop this preparation branch; no blind 1.2 GB
download or likelihood fit. Preserve the 100 GiB free-space floor.

No new scientific-source file acquired; cumulative ledger 4,347,808,101 bytes.
No background job remains. Integrity passes are not evidence of new physics.
The overall research objective remains active and unresolved.
