# Released Evaluation-State Provenance

## Evidence

All seven Python source files in the checksum-pinned Analysis archive were
extracted as text and hashed. No author Python, optimizer or pickle was run.
An AST scan records the three explicit numpy savez calls in these files;
they write noise-periodogram products, not the reference residual array.
This static scan alone cannot exclude arbitrary dynamic or external writers.

Analysis/Synthesis/Readme.md explicitly declares that the residuals correspond
to the released parfiles. The legacy collector supplies more specific lineage:

- PL3GR directory: `../MCMC-PL3GR/run.8708-FINAL/`.
- Parameter source: `parfile-max-postfit2`.
- Residual source: `residuals-max_PL3GR.npz`.
- Destinations: `parfile-PL3GR-max-bestfit` and
  `residuals-PL3GR-max-bestfit.npz`.

The collector independently copies existing files. It does not recompute the
residuals after reloading the exported parfile or record a binding state hash.
The input run directory is not part of this Analysis archive inventory.

The selected residual NPZ contains only res, errs and toas (12474 float64
values each), plus npar (one int64). It does not contain the model parameter
vector, serialized runtime state, timing-file hash or calibration identities.
Source definitions for parameter export use %.19Le and unit conversions;
this is not a claim that export rounding causes the discrepancy.

## Conclusion

The pairing is declared by the authors and consistent with the collection
script. Exact evaluation-state identity cannot be independently established
from these artifacts alone. Equally, this audit does NOT establish an author
error, incorrect pairing or mismatched model state. The local reproduction
remains failed, not reclassified as passing because provenance is incomplete.
No inference about new physics follows from the residual difference.

## Bounded Next Test

Perform one local save/reload roundtrip using the released parameter-export
routine, on the already frozen model and inputs. Record native parameter
values before/after, changed text fields and complete residual differences.
Use no fit, parameter adjustment or repeated export cycles. This tests a
specific locally accessible serialization hypothesis; it cannot reconstruct
the authors' missing runtime state or establish historical file pairing.
If stable, close this hypothesis and record remaining provenance limits
before investing in more numerical-environment comparisons.

Artifacts: `data/derived/pulsar-sep-release-state-v1/` holds exact source
copies, archive/member hashes and `audit.json`. See source-04.txt lines10-18,
51-56 and79-84 for collector mapping. Scripts:
`scripts/pulsar_sep_release_state_capture.py` and
`scripts/pulsar_sep_release_state_audit.py`.
Session51711 completed; no active jobs. Full research objective active.

Verification:59pulsar tests passed in17.989s (23263terminal0), including
exact replay of the static audit. These tests do not prove evaluation-state
identity or change the failed scientific reproduction result.
