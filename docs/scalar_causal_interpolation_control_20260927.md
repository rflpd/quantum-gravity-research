# Interior Causal Kernel Interpolation

## Result

Computed 4368 characteristic endpoint values on eight processes to build
tensor-product Chebyshev tables for ell=1,2,3. All value, derivative,
interpolation-order and causal-grid controls pass. Three focused tests pass.

The first execution finished sampling but crashed during analytic validation:
a point-check loop overwrote the analytic coordinate arrays, producing
IndexError at values.shape[0] on the second mass fixture. Grid variables
were separated from point variables and the entire batch rerun successfully.
No successful scientific result was claimed from that aborted run; it
produced no report. This is a coding failure, not a physical falsification.

## Frozen Domain And Method

Coordinates (tau,x,x') have center (3,rstar(3),rstar(4)) and half-widths
(.2,.02,.02), exactly enclosing the declared smearing supports. Tables
use 6 or 8 Gauss-Chebyshev nodes per axis, at causal diamond resolutions
256 and 512. No extrapolation is allowed.

The original diamond row recurrence is affine:

```
current_(j+1) = c_j*current_j + d_j
c_j = 1-du*dv*V_j/8
d_j = c_j*previous_(j+1)-previous_j.
```

Cumulative products and sums evaluate this recurrence without the inner
Python loop. At three mode controls it agrees with the original scalar
implementation within 8.938e-15. It is the SAME discretization, not an
independent solver. Product underflow/overflow is not certified outside
this short-time, weak-cell-potential domain.

Invert the one-dimensional Chebyshev Vandermonde matrix along each axis
to obtain coefficients. Differentiate coefficients in the time axis and
apply the physical half-width factors. This avoids independently finite-
differencing noisy interpolated point values.

## Controls

Five fixed off-node points per angular mode include the center and four
asymmetric positions spanning the box. Direct causal solves at those
points and fourth-order time stencils provide checks not used in the fit.
Constant-potential Bessel data provide a second analytic interpolation
test at masses .4 and 1, including exact first/second time derivatives.

| Check | Largest difference |
| --- | --- |
| Interpolant versus direct value/time-derivative checks | 1.154e-9 |
| 6-to-8 node interpolation change, values and derivatives | 1.114e-7 |
| 256-to-512 causal-grid change, values and derivatives | 1.187e-6 |
| Exact Bessel interpolation/derivative error | 1.953e-10 |

Pre-run thresholds were 1e-11 for recurrence agreement, 1e-7 for analytic
interpolation, 1e-8 for direct value agreement, and 1e-5 for derivative,
order and causal-grid differences. No thresholds were relaxed.
Five check points do not provide a uniform certified error bound.

Tests cover polynomial value/derivative reconstruction including physical
coordinate scaling, extrapolation rejection and vectorized recurrence
agreement. All sampled values and coefficient arrays are retained, so the
next calculation can use both interpolation orders and both causal grids.

## Next Calculation: The Actual Frozen Smearing

Proceed to the previously defined source/readout susceptibility. Use the
coefficient tables, not thousands of repeated causal solves. The harmonic
formula permits a separable implementation: precompute, for each occupied
frequency and temporal Chebyshev basis polynomial T_q,

```
integral dt dt' a(t)b(t') exp[-i*w*(t-t')]
    *[T_q'' + 2*i*w*T_q' - w^2*T_q].
```

Primes denote physical time derivatives. The two spatial factors are
window integrals of R_lw(r)*T_b(x)/r and conj(R_lw(r'))*T_c(x')/r'.
Their contraction with the causal coefficient tensor and H_lk, followed
by twice the real part and the occupation-frequency integral, gives the
imaginary commutator difference. This is the same four-window observable,
not a pointwise surrogate.

Obtain R across the narrow spatial windows by local dense ODE continuation
of the pinned unit-incident modes. Compare both existing radial boundary
variants, frequency orders 8/12, temporal window quadrature 64/96, spatial
quadrature 48/64, interpolation orders 6/8 and causal grids 256/512.
Freeze acceptance at absolute 1e-14 plus relative 2e-4 for the integrated
response, and inspect individual partner contributions. Validate the
separable contraction against direct small-grid summation before trusting
the larger run. Retain failures; do not change the window to enlarge a
result. No full-state, metric-response or discovery inference is warranted.

## Reproduction

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/scalar_causal_interpolation_control.py
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_scalar_causal_interpolation_control.py -v
```

Report: `data/derived/scalar-causal-interpolation-v1/report.json`.
It retains source implementation hashes, all tables and sampled values,
check-point results and analytic comparisons. No new package installation,
source download, observational result or gravitational pole calculation.
