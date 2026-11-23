# Local LP64 OpenBLAS review, 2026-10-15

## Scope and evidence

Independent code review of only:

- `scripts/holographic_bulk_local_blas.py`
- `scripts/holographic_bulk_local_blas_qualification.py`
- `tests/test_holographic_bulk_local_blas.py`

No implementation or running input files were changed. The frozen exterior
reference was neither edited nor inspected. No production calculation, benchmark,
or qualification rerun was performed. A tiny in-memory probe extracted only the
qualification `difference` function with Python AST and exercised NumPy arrays;
it did not import the solver or load OpenBLAS. This is not external peer review.

The expected qualification report was absent when checked during this review:
`data/derived/holographic-bulk-local-blas-qualification-v1/report.json`.
Session 69852 was not polled or disturbed. No qualification outcome is asserted.

## Defects

### P2: Qualification can pass incompatible output shapes or empty outputs

Reference: `scripts/holographic_bulk_local_blas_qualification.py:18-23`,
used at lines 66 and 80.

`difference` subtracts arrays and calls `np.allclose` without checking shape or
nonemptiness. Both operations broadcast. A collapsed node axis can therefore
pass when the values repeat, despite violating the output contract. Empty arrays
also pass vacuously. A nonbroadcastable shape instead raises an exception rather
than producing a failed comparison in the evidence artifact.

Reproduced directly from the function:

| Actual | Reference | Result |
| --- | --- | --- |
| ones `(2, 3, 3)` | ones `(3, 3)` | absolute 0, relative 0, passed true |
| ones `(1, 3)` | ones `(3,)` | absolute 0, relative 0, passed true |
| empty `(0, 3)` | empty `(0, 3)` | absolute 0, relative null, passed true |

Require equal shapes and expected nonempty node/component dimensions before
numerical comparison, and record shape mismatches as failed checks. Add cheap
helper tests that do not require a BLAS binary. This is a demonstrated gate
defect, not evidence that the current jets actually return the wrong shape.

### P2: Binary provenance does not cover the actual loaded dependency set

Reference: `scripts/holographic_bulk_local_blas_qualification.py:37-40,83-91`.

`binary_sha256` hashes files matching `*.so*` beside the requested library.
The later loaded-library inventory records selected paths but does not require
those paths to belong to the hashed set or hash dependencies loaded elsewhere.
Thus a runtime dependency resolved from another directory can change without
being covered by binary hash validation. Conversely, colocated but unused
libraries can appear in the provenance set. The filename filter on mapped
libraries also does not constitute a complete dependency inventory.

Tie provenance to the resolved loaded BLAS and relevant runtime dependencies,
hash those actual files, and distinguish them from neighboring candidates.
This is a provenance defect for reproducible qualification; it does not establish
that this run loaded an incorrect library or produced incorrect numbers.

## Limitations and unverified risks, not demonstrated numerical defects

- **ABI:** In `holographic_bulk_local_blas.py:14-25,38-49`, the config rejection
  for `USE64BITINT`, 32-bit dimension ceiling, 14-argument DGEMM declaration,
  row-major no-transpose flags, and leading dimensions `k,n,n` are internally
  consistent with LP64 DGEMM. Inputs require native float64 and compatible 2-D
  shapes; noncontiguous inputs are copied and zero dimensions return before the
  native call. No signature or leading-dimension defect was identified. This
  assumes a trustworthy OpenBLAS binary whose config describes its exported ABI.
- **Loader scope:** `RTLD_LOCAL` at implementation line 13 limits export scope;
  it does not provide a separate loader namespace or prove dependency/symbol
  isolation. No process-wide backend assignment appears in the reviewed files.
  The maps inventory alone cannot prove symbol binding isolation. Treat a local
  call path and complete binary isolation as different claims.
- **Threads:** Checks at implementation lines 19 and 32 enforce the reported
  setting at those instants. They do not lock global library state against
  concurrent thread-setting changes. No such race is demonstrated here; use
  assumes stable thread settings during evaluation.
- **Normalization:** Qualification lines 55-57 and test lines 42-44 compare
  arrays and normalization against another instance of the same base class.
  Implementation lines 67-68,83-84 contain explicit density, Fourier, and radial
  prefactors. The tests assess preservation relative to the reference, not an
  independent derivation of physical normalization. No normalization error was
  established; the claimed frozen-reference copy was not independently checked
  against the out-of-scope reference file.
- **Shape and jet coverage:** Implementation lines 60-64 validate paired points
  and batch size. Tests cover rectangular products, reversed strides, a
  transpose, zero inner dimension, and three coupled depth/batch choices.
  They omit zero output dimensions, explicit LP64-overflow rejection, ABI/thread
  rejection, most invalid point/batch cases, and separate comparisons of signed
  jets at qualification-scale source settings. Contracted stress checkpoints
  cannot establish every property of signed jets. Test line 49 also lacks
  `strict=True`, so a changed stress-result iterable arity can be truncated.
- **Optional test execution:** Every test depends on the environment-gated
  `library` fixture (test lines 13-18). A successful pytest run can consist
  entirely of skips when `HOLOGRAPHIC_LOCAL_BLAS` is unset. Require actual executed
  counts for backend acceptance; make pure comparison/validation tests independent
  of the optional native library where practical.
- **Qualification coverage:** Qualification lines 44-48 select only endpoint
  rows for two sources and observers. There is no explicit endpoint-distinctness
  or expected-cardinality assertion; a singleton candidate list duplicates its
  endpoint and empty candidates fail by indexing. The stated 16 evaluations need
  not mean 16 distinct checkpoints for arbitrary reference data. Current input
  contents were not audited. Three timing pairs at one ring cannot establish
  whole-solver speed or speed on crossed geometry. The report's scope statement
  at line 92 appropriately disclaims uniform equivalence, physical convergence,
  and full metric/entropy results.

## Acceptance boundary

Read the completed report and its per-checkpoint checks before treating the
selected checkpoint comparisons as passed. Resolve the shape gate and loaded
dependency provenance for robust reusable qualification. Any crossed-geometry
preflight, convergence claim, or broader performance claim needs its own evidence;
this review supplies none of those results.
