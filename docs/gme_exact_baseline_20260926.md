# Exact channel baseline and interferometer branch decision

**Correction after full-history review:** This baseline repeats the completed
20260925 calculation in `gme_channel_baseline_results_20260925.md`. The suggested
uniqueness, finite-error and leakage steps were already completed; the empirical
application was subsequently closed in `gme_observable_audit_20260925.md`.
The earlier inventory was stale. Retain this rerun as a duplicate control, not
new research progress. The "Next mathematical task" below is superseded.

## Completed calculation

Ran `scripts/gme_exact_channel_baseline.py` with one BLAS thread; output:
`data/derived/gme-exact-channel-baseline-v1/report.json`.
Source is the previously pinned author notebook at commit
`c2ef26de71e28838f26387174a57330fb90795a6`:
https://github.com/mplavala/GME-from-Schroedinger
See `goal_aligned_route_audit_20260925.md` for paper/source provenance.
Notebook bytes SHA256 ec46a70cc61413b33a5100b28db3f2c9f172ddce99a40a29a50efec65387b804.

Independent NumPy implementation uses the notebook's fixed parameters and
constructs the unitary Choi matrix with output-input ordering. No notebook
execution, optimizer, new dependency, or experimental data used.

- All 12 classical/single-arm equality constraints pass, max residual 1.15e-16.
- Channel action checked on all 16 matrix units against U E_ij U-dagger.
- Trace preservation residual 2.28e-17; Choi rank one with eigenvalue 4.
  Tiny negative eigenvalues at 3.1e-16 are roundoff, not nonpositivity.
- Final-state partial-transpose eigenvalues approximately
  [-0.0781268, 0.00614151, 0.0781268, 0.99385849].
- Independent Schmidt-decomposition prediction agrees within 3.34e-16.
- Analytic pure-state negativity from the nonlocal phase combination
  abs(sin((phi00+phi11-phi01-phi10)/2))/2 agrees as well.

This establishes an entangling FEASIBLE ideal channel, not SDP optimality,
uniqueness, robust entanglement certification, or quantized-gravity evidence.
The notebook maximizes a minimum partial-transpose eigenvalue: proving that
its maximum is negative requires excluding ALL compatible separable outputs.
One feasible negative value is not such a proof. No inference from hypothetical
parameters to measured laboratory entanglement is justified.

## Next mathematical task

Determine whether exact basis preservation and the eight saturated single-arm
coherences uniquely fix the channel under complete positivity; if so, establish
that with an explicit algebraic argument before any numerical optimization.
Then identify how experimental coherence intervals relax that argument.
Do not call the exact example a new theorem or fit a noise curve without data.
This is the unfinished method qualification from the existing route inventory,
not a restart of a closed empirical campaign.

## Interferometer branch closed pending new data access

The targeted QUEST check found a university record containing only one paper
PDF, not a measurement release:
https://knowledge.uchicago.edu/records/8dwsk-1t265
Its download-traffic volume is not the size of a scientific dataset.
Record HTML and historical paper version
https://arxiv.org/html/2410.09175v3 are pinned in
`data/raw/quest-release-gate-v1/receipts.json`.
Historical v3 is not assumed identical to the published September2025 paper.
The recent theory article explicitly says its QUEST data access was restricted;
Holometer's advertised CSV remains HTTP403 locally. No raw data acquired.

Stop this empirical branch until an accessible numerical release or authorized
data provision changes the evidence. No repeated endpoint checks, plot
digitization, or synthetic replacements. This is not a global blocker: the
exact-channel baseline above was completed as a separate available task.

Previous goal batch was progress (resolved the apparent spectral mismatch).
This batch closes an unproductive acquisition branch and completes an existing
algebraic control. All processes terminal; goal incomplete; no discovery.
