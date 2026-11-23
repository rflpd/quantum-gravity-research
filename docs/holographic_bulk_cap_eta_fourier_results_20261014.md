# High-Frequency Perturbation Transform

The old fixed192-point quadrature aliases at large momentum difference.
The replacement scales its order with max|q-q'|, uses scipy Legendre
roots and bounded-size cosine chunks, and keeps the full coupling matrix.

Across4097 sampled differences from0 to2048, doubling quadrature order
changes A(d) by at most2.22378e-13 absolute. Selected adaptive weighted
cosine references differ by at most1.011e-14. The Q48 response remains
3.54339241670469e-5, agreeing with the frozen pilot within1.732e-14
relative. Doubling eta order changes it by5.552e-16 relative.
All five gates pass, including reproduction of the old aliasing failure.

These tests use absolute tolerances because the true high-frequency
transform is tiny. They are sample/refinement evidence, not a uniform
interval error certificate. The full-grid audit uses its largest
frequency to choose order for every sample; separate per-band calls
need their own validation. No matrix band or off-diagonal term is dropped.

## Verification

Three focused tests pass. Independent Arendt review confirmed scaling,
Jacobian, shapes/chunks and state restoration, and checked scalar
adaptive-order samples. Temporary module replacement is suitable for
these sequential/process-isolated audits, not concurrent shared threads.
Production and full replay exit0, matching27 provenance entries.

The first production attempt failed JSON serialization on a NumPy bool.
Serialization preceded opening the file, so no report was created or
overwritten. The explicit native-bool fix was rerun successfully; the
failed attempt is retained here as provenance, not a physics failure.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_eta_fourier.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_eta_fourier.py
```

Report: data/derived/holographic-bulk-cap-eta-fourier-v1/report.json
SHA256: 8441914c9bc8c912d3b136c4b420181b9c05a38ce32daa3590854aade9137341

The next banded-momentum pilot combines this helper with stable source
and radial moments. This individual audit alone validates neither that
combined calculation nor total error, state matching or quantum entropy.
