# Area covariance launch record

2026-10-24. Scientific inputs and all numerical gates were frozen before
the first launch. No implementation or protocol correction was required.

The first launch used `.venv/bin/python` and exited1 at import time:
`ModuleNotFoundError: No module named 'sympy'`. The import chain was
area_covariance -> mixed_metric -> mixed_null_force -> bulk_fock_constraints
-> bulk_constraints. This happened before `run`, before creating the
output directory, and before any coefficient or gate evaluation. Tool
output chunk0fcb07 retains the original traceback. This is an environment
failure, not a failed numerical result or an unfinished live process.

The existing system interpreter `/usr/bin/python3` imports all dependencies:
NumPy1.26.4, SciPy1.11.4, SymPy1.12. It was also the documented interpreter
for the preceding null-force calculation. No packages were installed.
The unchanged script was run with:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_area_covariance.py --workers 32
```

Session29298 completed exit0, all13gates passed,25case jobs using25workers
from the permitted32. The timed numerical run took1.817856812seconds.
Output: data/derived/holographic-mixed-area-covariance-v1/report.json.
The earlier launch did not leave a partial output directory to overwrite.

The independent symbolic primary review finished before this successful
run, but its closed integrated answer was not an implementation input or
fit target. Its subsequent numerical comparison has its own script and
receipt. The reviewer did not execute the parent implementation and is
closed. The parent does the saved-array replay and high-precision
comparison. Neither is external human peer review.
