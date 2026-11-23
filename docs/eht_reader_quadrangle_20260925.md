# EHT reader and simultaneous-baseline qualification

## Result

Previous goal batch made progress by acquiring publisher-verified files. This
batch read all eight with eht-imaging 1.3.2 and a direct Astropy path, checked
polarization ordering, and counted simultaneous four-edge telescope cycles.
There is sufficient topology to attempt a closure-trace sensitivity test;
there is not yet a validated likelihood, axion fit or discovery.

Authoritative output: `data/derived/eht-reader-quadrangle-v2/report.json`.
Runner: `scripts/eht_reader_quadrangle_gate.py`.
Tests: `tests/test_eht_reader_quadrangle_gate.py`, four passing unittest tests.
Package installation completed; `pip check` found no broken requirements.
Versions and installed loader source hash are recorded in the report.

Primary software: https://github.com/achael/eht-imaging
Reader reference: https://achael.github.io/eht-imaging/_modules/ehtim/io/load.html

## Reader comparison

All valid four-correlation raw records match eht-imaging records by station
pair and time rounded to 0.01 seconds. Reverse baselines require complex
conjugation and RL/LR swapping. Maximum visibility discrepancy across files
is 1.333e-7 Jy; inverse-square-root weight sigmas match exactly.
Both implementations use Astropy: this checks higher-level conventions,
not a fully independent FITS parser. No significance follows from agreement.

eht-imaging loads the legacy A3DTABLE extensions without a raw-file repair.
The strict XTENSION failures remain recorded. Its default DATE handling avoids
reapplying PZERO already handled by Astropy; timestamps agree. Runtime warnings
from masked zero-weight entries are retained in per-file logs, and comparison
uses only finite, positive-sigma records in all four correlations.

SZ appears in both April 13 station tables but has zero measurement baselines.
It therefore need not block this subset's analysis; no identity inference is
needed. Every actual baseline station resolves through NOSTA, not table order.
The zero 2021 INTTIM entries remain unresolved: timestamp coincidence is not
independent proof of overlapping integration windows.

## Candidate topology

Counts below are four-edge cycles, not independent observations or detections.
Shared baselines produce correlations. Alternative calibration files are not
pooled with network-calibrated counterparts.

| Session/band | Local file | Cycles | Time groups with cycles | Median cross-hand amplitude/sigma |
| --- | --- | ---: | ---: | ---: |
| 2018 b3 | 00 | 5347 | 667 | 1.53 |
| 2018 b4 | 01 | 6161 | 752 | 1.52 |
| Apr 13 2021 b3 | 02 | 34578 | 938 | 1.39 |
| Apr 13 2021 b4 | 03 | 41469 | 1011 | 1.40 |
| Apr 18 2021 b3 network calibrated | 05 | 106671 | 1410 | 1.84 |
| Apr 18 2021 b4 network calibrated | 07 | 118698 | 1499 | 1.72 |

Counts are unchanged for 0.01, 0.1 and 1-second rounding. Within these groups,
the selected raw timestamps coincide exactly. Low amplitude/sigma values are
noise-biased and should not be interpreted as individual polarization detections.
Cycle availability does not establish invertibility or stable inverse-matrix
statistics. Do not assume Gaussian closure-trace errors at these noise levels.

## Corrected local diagnostic

The v1 report is superseded. The original cycles function reused input argument
names as loop variables, making later timing-tolerance iterations invalid.
Version 2 fixes that shadowing, with tests for complete graphs, four-edge-only
cycles, disconnected time groups, and polarization baseline reversal. The v1
zero counts at wider tolerances were a programming error, not an observation.

## Frequency limitation

Both readers report reference frequencies 226.1917890625/228.1917890625 GHz for
2021, versus rounded 227.1/229.1 GHz bands in the README. The FQ table gives
zero IF offset and 1.856 GHz channel width. Neither reader establishes the
physical effective frequency after original spectral averaging. Therefore do
not yet use these numbers for a physical Faraday correction or inter-band
axion comparison. A single-band geometry/noise injection test can proceed
without pretending that this discrepancy is resolved.

## Next substantive test

Use the April 18 band-3 network-calibrated file as a first noise/conditioning
benchmark; band 4 and other sessions remain robustness checks. Build coherency
matrices in the verified circular convention and evaluate closure-trace inverse
conditioning. Compare raw and scan-averaged behavior with explicit averaging
assumptions. Inject a specified spatial polarization perturbation into a forward
source model, retain ordinary plasma alternatives, and propagate shared-baseline
noise. First demonstrate recovery and null false-positive calibration; only
then consider an axion mass/coupling scan. This is a sensitivity experiment, not
an assumption that the source contains axions.

All processes terminal. Goal active; no new physics, external review or claim.
