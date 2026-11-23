# Revision 3: Published Table Audit

2026-09-15. User requested continued work, then asked whether we were stuck.
The observational sampler is blocked by its recorded cost/reliability gates;
the programme is not out of possible work. No new physics has been established.

## Scope Before Execution

Acquire only the parity-even cubic-curvature 220/221 polynomial and numerical
tables, both polarizations, and their license/readmes. Pin commit
`0afe6281bec6a6224bfd55fe4600d5966c6a7135`, its tree, individual Git blob hashes
and sizes in `config/beyond_kerr_subset_v1.json`. Retain receipt SHA256 values.
Do not execute repository notebooks or obtain the high-rotation material.
This is published theory support, not new observations or independent validation.

Use NumPy's numeric parser and polynomial evaluator; independently sum powers
as a software check. Retain every numerical row and signed spin-order difference.
Report absolute and relative complex residuals over the fixed spin bins in the
configuration, including poorly behaved bins. Do not refit, infer a global
validity cutoff or interpret those errors as measured Gaussian uncertainty.
Keep dimensionless source conventions; physical frequency/damping conversion
and the complete theory-error map remain separate unfinished tasks.

One HTTP worker, at most 2 MB retained remote content including commit/tree
metadata, existing 100 GiB disk reserve and cumulative 10 GiB ceiling. The config
adds a conservative 10 MB metadata allowance to the prior counted acquisitions,
not a claim of exact historic network traffic. Exploratory terminal requests
read commit/tree/readmes and a sample table before freezing this descriptive
audit. One piped preview ended with curl code 23 after head closed the pipe;
it was not a retained download. The verified downloader does not use that preview.

The original repair config, locks, sampler limits, validation register and
acceptance criteria remain unchanged. No new MCMC is authorized by this audit.
A matched scheduling/warmup comparison is a possible separate next experiment,
not an experiment already performed or proven to solve mixing.

Sources: [pinned repository](https://github.com/pacmn91/BeyondKerrQNM/tree/0afe6281bec6a6224bfd55fe4600d5966c6a7135)
and [Cano et al., Eqs. 47-51](https://arxiv.org/html/2409.04517v2).
The source readmes define the polynomial's ascending powers and the signed
consecutive-spin-order differences. The tabulated span is not an accuracy bound.

## Execution

Completed artifact:
`data/derived/physics-bridge-v3/theory_tables_20260915T093648678878Z/`.
Four tables of 96 rows each cover spins 0 through 0.95. The 12 selected source
files total 71,594 bytes; including retained commit/tree metadata the acquisition
is 370,805 bytes. This is additive to earlier acquisitions, not zero-byte work.
Every selected file passes its pinned Git blob hash and size; SHA256 receipts
also cover the saved metadata. The unsigned GitHub commit is a reproducibility
pin, not a cryptographic attestation of authorship. No source code was executed.

Configuration SHA256:
`76753fc29e6255da9503f4684d011c20aea958c9870cfc2e3847c32ce1391270`.
Runner SHA256:
`81e2b62f3daf115defa9b045aec66f01617b91633cad85bbc9d1a14ae34956ec`.
The original protocol and repair configuration hashes remain unchanged.

The independent direct-power evaluation and NumPy's Horner evaluation agree
to at most 3.34e-15 in dimensionless complex shift. This verifies polynomial
evaluation, not the underlying differential-equation calculation. The table
and fit originate from the same published calculation, not independent evidence.

The following are maxima over ALL tabulated rows from zero to each stated
ceiling of `abs(fit - table) / abs(table)`, not pointwise errors at the ceiling.
They are percentages of the proposed *linear correction coefficient*, not
percentages of the total Kerr frequency or observational residuals.

| Mode/polarization | Through spin 0.5 | Through spin 0.7 | Through spin 0.8 |
| --- | ---: | ---: | ---: |
| 220 plus | 0.0222% | 4.513% | 86.76% |
| 221 plus | 0.0187% | 3.237% | 66.26% |
| 220 minus | 0.0311% | 3.450% | 60.27% |
| 221 minus | 0.0180% | 5.290% | 38.37% |

The relative complex consecutive-spin-order indicators likewise reach
3.18-8.12% through spin 0.7 and 21.98-80.71% through spin 0.8 across these
four cases. Their signs are retained in the CSVs. They are neither calibrated
probability distributions nor rigorous error bounds. Agreement at the lower
spins does not prove accuracy between grid points or outside the tested range.

Interpretation: these files cannot be treated as uniformly precise ground
truth to spin 0.95. Divergence from poorly converged high-spin table points does
not establish a failure of the polynomial, the paper or GR. A future application
needs independent high-spin verification and a mode-specific uncertainty model;
this audit does not create an arbitrary new spin cutoff. Truncation in the EFT
coupling, frame/units mapping and polarization-to-waveform mapping remain open.

Run offline after acquisition:

```bash
.venv/bin/python scripts/audit_beyond_kerr_tables.py
.venv/bin/python -m unittest discover -s tests -p test_beyond_kerr_tables.py -v
```

Seven focused tests passed. The full main-environment suite also passed all
65 tests, logged in `data/verification/research_tests_v3_main_tables_20260915.log`.
The prior 19 ringdown and 6 native tests were not rerun in this table-only change.
No MCMC run, new observation, injection, held-out inspection, gravity fit or
quantum-gravity detection in this continuation. No sampling gate has been repaired.

## What To Do Next

The sampler remains the immediate measurement bottleneck. Before new draws,
freeze a finite matched comparison of four-device versus independent-process
chains, including PRNG/initial-state equivalence, unchanged physical priors,
diagnostics and total resource accounting. Measure cost per effective sample;
do not assume fuller CPU use fixes statistical mixing. The proposed comparison
has not been frozen or run, and the old cost-gated runs remain unlaunched.

Continue the prediction-domain/error work separately. Passing it cannot
substitute for a reliable independent-mode measurement, nuisance controls and
injection calibration. The wider ten-step research plan remains incomplete.
