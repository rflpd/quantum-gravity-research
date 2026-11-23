# Equivalent Trace-Only Evaluation

The full preparation-tensor routine computes Tzi components that the scalar
trace convolution does not use. A separate implementation omits those
components and forms the heat/cap source from separable one-dimensional
Fourier factors. It preserves the same radial moment integrals, spectrum,
normalization, scalar-source correction and de-aliased product derivatives.
It does not change the state or use a lower-rank approximation.

For one source b on an odd grid with spacing d,

    fhat_b(kx,ky)=[exp(-a kx^2-i kx(bx+L/2))/d]
                  *FFT_y[chi IFFT_y(exp(-a ky^2-i ky(by+L/2))/d)].

Both reflected caps are included. Exact separability also supplies f and
its spatial derivatives using one-dimensional FFTs. Only the necessary
two-dimensional multiplier applications U,W,P remain. The full tensor
implementation is preserved as a comparison, not overwritten.

Unit test: source3/grid33 at z=.03,.16,.28, compare complete scalar and
preparation trace fields to the original full tensor, all passing.
Larger check: source8/grid129 at z=.16 gives maximum relative field
differences7.464e-16 and8.371e-16. The1e-10 equivalence gate passes.

One sequential timing under other CPU load was6.629s for full tensor and
2.849s for trace-only, about2.3 times faster. This is not a controlled
benchmark or a guarantee at other sizes. No current production batch was
silently changed to use this path. Future use must preserve configuration
and provenance and retain the original physical accuracy gates.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_trace_source_fast_verify.py

Report data/derived/holographic-bulk-trace-source-fast-v1/report.json includes
configuration, timings, errors and four input hashes. Exclusive output
creation prevents overwriting. This is computational acceleration, not
new scientific evidence about the physical theory or its entropy.
