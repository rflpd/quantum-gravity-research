# Physical-Angle Cross-Audit

## Result

All132 previously qualified galaxy integrals pass the independent inclination
formulation check. No earlier pass was overturned in this audit. The largest
cross-formulation log-integral change is0.00871063 (NGC0055), below the frozen0.01
tolerance. The largest physical-angle256-to512 refinement change is1.71e-12.
Small changes within this calculation do not certify untested error sources.

Stellar order128 and amplitude order64 were held fixed; physical-angle orders
256/512 replace the earlier prior-CDF integration. Thus this checks the specific
inclination-tail failure mode, not a fully independent implementation of the
physical model, outer stellar integration or observational likelihood.

Exactly32 worker PIDs participated; total wall time171.02s. Per-galaxy outputs
were saved as completed. All sessions finished, no exceptions. Original result
hashes were rechecked after completion and all records remain unchanged.

## Consolidated Inventory

New ledger: data/derived/sparc-status-ledger-v1/ledger.json. All153 eligible
galaxy records and2696 points are accounted for, including unavailable cases:

| Current numerical category | Galaxies | Points |
| --- | ---: | ---: |
| Earlier passes, cross-confirmed | 132 | 2019 |
| Separately repaired later | 4 | 107 |
| High-resolution stable, revised policy pending | 8 | 318 |
| Unresolved two-stellar-component integration | 3 | 252 |
| No surviving point-cut data | 6 | 0 |

The four later repairs are CamB, UGC08837, NGC2403 and NGC5055, with their
different supporting diagnostics retained. The ledger does not falsely imply
that all136 passed exactly the same historical gate. Original failure status
remains alongside the current category. No failed or empty record was discarded.
All300 referenced ledger source hashes were independently rechecked.

## Reproducibility

- Audit script: scripts/sparc_angle_crossaudit.py.
- Audit output: data/derived/sparc-angle-crossaudit-v1/, with132 per-galaxy
  records, original/result/implementation hashes and final summary.
- Ledger script: scripts/sparc_status_ledger.py; refuses existing output folder.
- Raw inputs/sample hashes verified; numerical-library threads1 per worker.
- All38 SPARC tests pass. New runner tests ensure an internally stable but
  cross-formulation-biased result fails, and exceptions remain explicit.
- Commands: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_angle_crossaudit`;
  `.venv/bin/python -m scripts.sparc_status_ledger`.

## Next Scientific Check

Implement the already frozen shape discrepancy's posterior expectation using
the validated amplitude-marginal stellar weights, initially on the saved
synthetic cases. Check numerator AND denominator refinement, then simulation
calibration; no real-data ranking yet. Agreement of normalizers alone cannot
validate a new posterior expectation or a rare-event tail.

Keep the unresolved252-point bulge subset visible. The eight revised-policy
cases and six empty curves are separate inventory categories, not convenient
exclusions from a claimed all-sample result. Conditional posterior predictive
probabilities are not uniform p-values; no sigma conversion, look-elsewhere-free
significance claim or discovery leaderboard is justified.

Physical systematics (radial covariance, gas calibration, geometric errors and
selection) remain unqualified. This work validates numerical infrastructure for
a known empirical weak-field relation, not a quantum-gravity theory or an
independently checked new physical finding.
