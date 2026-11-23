# NS5 Continuum Geometric Noise Results

September 30, 2026. The continuum calculation and its exact replay both
finished successfully. All ten frozen numerical gates pass, and all 65
selected NS5 tests pass. This replaces the provisional box estimate with a
better resolved continuum calculation for the SAME receiver. It does not
establish entanglement, new physics, or a full string-theory error bound.

## Calculation and Evidence

Protocol: [frozen continuum protocol](ns5_continuum_noise_protocol_20260930.md).
Implementation: `scripts/ns5_continuum_noise.py`.
Artifacts: `data/derived/ns5-continuum-noise-v1/report.json` and
`fine_modes.npz` in that directory. No parent artifact was changed.

Each run solved 576 radial problems in a 32-worker process pool, with
one BLAS/OpenMP thread per worker: 60,356,916 RHS evaluations per run.
The fine receiver basis has 396 channel modes: 36 subgap horizon modes,
180 above-threshold horizon modes, and 180 infinity modes. These are
continuum quadrature samples, not 396 independently selected physical
oscillators. The archive stores unweighted amplitudes, derivatives,
quadrature weights, energies, channel labels, and spatial nodes.

For the leading centered observable G associated with
`A = R + 2 box(phi) = (dq)^2/2`, coefficients below multiply epsilon^2:

| Contribution | Variance coefficient |
| --- | ---: |
| Exact-equation finite square, 0 < E,E' < 256 | 394.183021138083 |
| Leading exterior approximation through pair energy 3200 | 0.0159169167214 |
| Hybrid estimate | 394.198938054804 |
| Finite square, neither mode subgap | 390.455329788240 |
| Finite square, one mode subgap | 3.711473431108 |
| Finite square, both modes subgap | 0.0162179187345 |

The hybrid is 0.3739% below the previous finest-box coefficient 395.67846.
Pairs involving a subgap mode contribute about 0.9456% of the hybrid.
The leading exterior estimate is 0.004038% of the hybrid. The retained
leading Sobolev remainder above 3200 is at most 2.10005e-6, but this bound
does NOT control errors in replacing exact modes by traveling waves.

## Numerical Uncertainty

These are observed refinement differences, not rigorous error bars:

| Check | Relative difference or error |
| --- | ---: |
| Total variance, coarse/fine energy quadrature | 8.83858e-11 |
| Total variance, radial boundary B12/B16 | 9.22916e-14 |
| Total variance, worst spatial order 64/96 | 2.68684e-12 |
| Above-threshold flux, worst mode | 8.78090e-10 |
| Leading exterior quadrature refinement | 7.40844e-12 |
| Time correlations, difference divided by variance | 4.51908e-5 |

The last normalization matters. At time separation 0.5, the finite-square
correlation changes from about `0.636473 + 0.039516i` to
`0.650718 + 0.050213i`. Its difference is about 2.73% of the fine
correlation magnitude, despite passing the predeclared variance-normalized
gate. It cannot support a small entanglement margin without tighter,
observable-specific convergence checks. Exterior contributions to these
time correlations were not calculated in this batch.

Sharp spectral masks also converge differently from the smooth total.
For pair energy above 160 inside the square, coarse/fine values are
4.27981819 and 4.29713951. The low-energy corner with min(E,E') < 16
and pair energy above 160 changes from 2.77327e-5 to 2.81356e-5.
Neither sharp-mask diagnostic is independently certified. Do not compare
their final printed digits with the prior asymptotic estimate as if all
digits were resolved.

The ORIGINAL 0.1% negligible-tail gate remains FAILED in its original
report. Including the tail explicitly is not a retroactive pass. The new
report deliberately stores `exact_full_remainder_bound: null`.

## Reproducibility

Executed with system Python, NumPy 1.26.4, SciPy 1.11.4, SymPy 1.12:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_continuum_noise.py --workers 32
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_continuum_noise.py --workers 32 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py'
```

The replay matched the whole report and every retained array exactly,
including array key sets. All commands exited zero; the selected suite
ran 65 tests in 59.791 seconds. Its existing upstream integration warning
at `ns5_quantum_response_map.py:94` was visible, not suppressed. That
earlier response integral has a separately recorded Gauss audit; the
warning is not evidence of a new continuum failure. Six tests cover this
new continuum module.

SHA256 receipts:

| Artifact | SHA256 |
| --- | --- |
| report.json | 5f2f673b1096bc7b8610a68e096651ce30dbebf059bd060c1d0de3f22f544f95 |
| fine_modes.npz | c0e5ded7fb12ae1e55eb4774de448bce6d562bfaf0f3c7c6bdf9dc559b034dfb |
| Canonical array payload | 3a3f1d85b3e0155dea097ca1e8548f2ec8f5698444b99b6894ffaf8c864813c0 |
| Script | 3861ca9f958b1d50ce01f7055d56069d5beac9e214d469a8e68d6000f0d9c1da |
| Frozen protocol | 915bca37de2d825647ffeb02a099a7bbd64beb0a52650878b8563c2dc54c682c |

Report size 197,620 bytes; compressed mode archive 1,941,289 bytes. The
compressed-file hash documents this artifact; replay compares array
payloads rather than relying on compressed-file byte identity.

## Scientific Decision

The zero-gap variance is now useful as a normalization benchmark, but
another variance scan would not by itself advance the information goal.
Proceed to the [spacelike two-probe contract](ns5_spacelike_harvest_protocol_20260930.md),
including an explicit spectral-cutoff causality check and unequal-noise
partial-transpose criterion. The full spectral remainder, interacting
state, operational detector interpretation, finite-k control and novelty
assessment remain open. Keep the active goal unchanged. All numerical
processes from this batch are terminal.
