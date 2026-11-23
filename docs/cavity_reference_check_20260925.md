# Independent estimator implementation check

Previous batch acquired and inspected the supplement. This batch compares
our discrete estimator with AllanTools, not merely another hand-coded formula.

Installed PyPI allantools==2024.6 with --no-deps into the isolated directory
`.tools/allantools-2024.6`; no main environment package replaced. Runtime
version string is 2024.06. The [official API documentation](https://allantools.readthedocs.io/en/stable/functions.html)
specifies frequency input and the modified Allan deviation routine used here.

Script: `scripts/cavity_reference_check.py`.
Receipt: `data/derived/cavity-reference-check-v2/checks.json`.
The receipt pins input, driver, local estimator and reference implementation
SHA256 hashes. Tolerance was fixed before execution at relative 1e-10, with
exact contribution-count agreement also required.

## Results and limits

All 36 contiguous controls passed: seeded white noise, random walk, sine and
linear ramp, each at nine predefined averaging times. Real measurements were
split at invalid zeros; no gaps were concatenated. Reference and local
estimates were compared per usable contiguous run and pooled by contribution
counts in variance space. All nine real-data times passed. Largest per-run
relative discrepancy was about 1.6e-14. This is numerical agreement, not
experimental replication or independent scientific review.

AllanTools discards outputs with fewer than two contributions. We therefore
excluded exactly one one-contribution run at each of 1, 3 and 10 seconds from
both comparison paths. The original diagnostic remains unchanged. No such
exclusions occur at 30-200 seconds: both codes yield the previously recorded
8.2-8.6e-17 plateau. Thus the library's small-count rule does not explain the
plateau comparison with the published approximate 7e-17.

First execution failed while JSON-serializing a NumPy int64 exclusion count.
It created an empty v1 directory and no result receipt. Cast that count to
Python int and reran into v2; numerical method/tolerance unchanged. v2 exited0.
No partial v1 result is evidence. No physical fit or spectrum was run.

## Decision

Treat the discrete estimator implementation check as complete for these
controls, not as proof of the instrument transfer or publication reproduction.
Do not rerun reference checks or tweak normalization to match the paper.
Next bound how complete-window selection changes the sampled time coverage
at the fixed averaging times; this can expose selection limitations without
assuming a noise model. A causal explanation of the published difference
still requires the authors' exact preprocessing/estimator convention.
No physical anomaly, dark-matter constraint or new physics established.
