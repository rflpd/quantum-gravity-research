# Cavity complete-window coverage audit

Previous batch verified the discrete estimator against AllanTools. This batch
uses only the source validity mask to measure selection; no frequency fit,
noise model, normalization change or new acquisition was performed.

For averaging factor m, the existing diagnostic requires 3m-1 consecutive
valid samples. A valid run of length L contributes max(0,L-3m+2) overlapping
windows. We preserve the original 41001-point grid and zero-invalid convention.
All 67 run boundaries and eligible per-run contribution counts are saved in
`data/derived/cavity-coverage-audit-v1/checks.json` (eligible runs per tau).
The receipt pins the original data and audit script. Counts exactly match the
original stability receipt, including single-contribution runs.

| tau (s) | eligible runs | valid samples covered | nominal windows retained | largest run share of contributions |
| --- | --- | --- | --- | --- |
| 30 | 48 | 97.44% | 58.28% | 16.72% |
| 50 | 43 | 95.35% | 51.65% | 18.61% |
| 100 | 24 | 81.20% | 39.89% | 23.26% |
| 200 | 14 | 65.95% | 26.29% | 32.72% |
| 1000 | 1 | 14.14% | 2.83% | 100% |

Valid-sample coverage is the union of complete windows divided by 28804 valid
samples. Nominal windows include all starts on the original grid, even those
crossing invalid data. Contribution share is not statistical leverage or an
independent-sample count. At 1000 s, all 1076 overlapping contributions come
from a single 4074-sample uninterrupted run. The value cannot be described as
an equally representative stability estimate of the entire observation.

Three new tests compare run arithmetic with brute-force windows and their
union, retain an exactly one-window run, and check the empty mask. All eight
local cavity unittest methods pass. Reference-library comparison remains a
separate previously executed check, not part of this eight-test count.

## Decision and stopping rule

The coverage audit is complete. It establishes scale-dependent selection,
not noise nonstationarity, statistical bias magnitude, or the cause of the
published-value difference. Do not claim a physical excess from that difference.
Do not keep changing gap rules or adding stability implementations. Retain
the current diagnostic as a check, not an exact publication reproduction.

Before any physical search, a separately frozen forward-response calculation
must specify the Lambda-counter averaging kernel, timestamp convention,
link-cancellation response, drift handling and actual masked time grid.
Injection recovery on that specified model must include an offset/drift null
space check and must not be advertised as full instrument validation. Without
that response and a defensible noise/coverage prescription, no discovery
periodogram is qualified. Independent data or an identifiable extension beyond
the published scalar search is still required for a novel research claim.

Scripts/tests: `scripts/cavity_coverage_audit.py`,
`tests/test_cavity_coverage_audit.py`. Runner refuses overwrite. No jobs remain;
the overall research goal is active, with no new physics established.
