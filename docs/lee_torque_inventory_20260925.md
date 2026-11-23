# Lee Torque Data Inventory

## Result

The public John Lee 2020 dissertation contains numerical measurements, not
just an exclusion plot. Appendix A.1 (printed pages 146-150, PDF pages 158-162)
has 95 unique runs and three torque harmonics per run. All 285 signed values
and their reported errors have been extracted without exclusions. There are
10 `kun` runs (source says missing records were interpolated) and 13 negative
torques. Separations range from 46.2 to 3036.3 micrometres.

Source: https://digital.lib.washington.edu/researchworks/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download

The 17,382,930-byte PDF and extracted text match acquisition hashes in
`data/raw/short-range-author-sources-v1/receipts.json`. The same acquisition
batch recorded HTTP 403 for the accepted manuscript; no bypass or retry.
This improves the previous response gate's data-availability assessment.

## Reproducible Extraction

- Runner: `scripts/lee_torque_table.py`.
- Output: `data/derived/lee-torque-table-v1/torques.csv` and `report.json`.
- CSV SHA256: `de860c8f0cd358967b57d2bc01300f7b3bab974ff9fce68c7a547b3332136ddd`.
- Each row retains PDF page, page-text line, original text and run identifier.
- Units remain micrometres and femtonewton-metres; SI factors are recorded.
- Three unittest tests pass: signed values, malformed/error-field rejection,
  complete source scope, duplicate-run rejection and selected-value checks.
- Visually inspected PDF page 161 (printed 149), confirming e.g. run6932:
  separation 46.2 +/- 0.7, N18 -0.5496 +/- 1.4108, in table units.
  This is a spot-check, not independent visual transcription of all 95 rows.

Commands: `.venv/bin/python -m unittest tests.test_lee_torque_table` and
`.venv/bin/python scripts/lee_torque_table.py`. The extraction refuses an
existing output directory; preserve this version when making future revisions.

## What These Data Are Not

The source states that these are rotated in-phase torques with calibration
scaling and systematic subtractions already applied. They are not raw light
curves, time series or independent measurements of a quantum-gravity effect.
Uncorrected quadrature files are referenced on a private Windows share, not
acquired here. Do not attempt that private path or infer missing quadratures.

The thesis summary and main text say the separation range begins at 52 um;
A.1 includes 46.2 um. Preserve this source-level mismatch. Its origin is not
established, and matching the run count does not prove equivalence to the
published-paper likelihood. Do not discard rows or add an arbitrary offset.

## Response Gate

Chapter 11 describes separation-dependent Fourier-Bessel torque tables,
interpolation in thickness/glue-density/overcut parameters, mass scaling,
Monte Carlo radial-misalignment corrections, tilt corrections and calibration.
Equation 11.1 includes separation error multiplied by the model derivative
and measured-parameter penalties. Tables on printed pages 132-133 provide
parameter measurements and fits; Appendix A.2 provides centering data, A.3
calibration data, and Appendix B correction formulas. The simplified Newtonian
fit reports chi-square 274.99 for 285 degrees of freedom; we have NOT reproduced it.

Required next batch: inventory the concrete geometry, per-run positions and
correction coefficients needed by that equation against Chapters 2, 4, 5 and
11 and Appendices A/B. Identify which values can be extracted versus which
require unavailable response tables or logs. Then decide whether an independent
Newtonian baseline is reproducible before implementing a Gaussian torque model.
Do not start a sigma scan or inherit the Yukawa limit as a Gaussian bound.

No likelihood fit, anomaly significance, experimental bound, discovery or
external review is claimed. All acquisition and extraction processes finished.
