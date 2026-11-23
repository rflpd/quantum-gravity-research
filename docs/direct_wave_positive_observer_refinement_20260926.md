# Positive Observer Band Refinement

## Executed Check

Previous turn made progress by exposing accumulated full-spectrum numerical
error after observer reconstruction. This batch isolates the main positive
frequency band [.1,.9] using Gauss96 on [.1,.5] and [.5,.9]. The physical
implementation, normalization, startup ramps and observer definitions are fixed.

192 jobs completed with 16 workers; 384 source arrays and 192 angular inputs
hash-verified. No strict 1e-8 source-sampling failures; maximum 6.061e-12.
Two observer-inverse unit tests pass. No new observations or source model.

Compared the new split grid with saved global Gauss128 and the independently
placed 129-node uniform Simpson grid. All share the physical source solver;
the comparisons are independent frequency grids, not independent physics.

## Result

For 320..400M, the largest split96-to-global128 difference among startup ramps,
divided by the complete observer response's interval L2 norm, is:

| Variant | Fine-grid difference | 30M split96-to-uniform difference |
| --- | --- | --- |
| Raw | 3.217e-12 | 5.925e-4 |
| Equatorial | 3.305e-12 | 6.802e-4 |
| Equatorial + Gaussian | 3.366e-12 | 7.242e-4 |

Two finer, differently placed frequency grids corroborate the main-band
estimate. The persistent uniform-grid discrepancy supports under-resolution
of that comparator; it is not evidence for a physical deviation. It is still
recorded, not erased or reclassified as a pass. Further refinement of this
main band is not currently justified by its impact.

## Whole-Band Gate Remains Failed

Replaced the main-band contribution by the new estimate and recomputed the
denominator for each interval. For all other bands, rescaled their saved
absolute resolution-change budgets by the new total norm. Two explicit
budgets are retained: using the split96/global128 comparison for this band,
and retaining the larger discrepancy with the uniform grid as well.

Late 30M summed budgets, as percentages:

| Variant | Updated fine-grid comparison | Retaining uniform comparison |
| --- | --- | --- |
| Raw | 0.15039% | 0.20964% |
| Equatorial | 0.18407% | 0.25208% |
| Equatorial + Gaussian | 0.11825% | 0.19067% |

Both accounting choices FAIL the unchanged 0.1% joint target. The 60M and
90M late cases and the other tested intervals pass. These are resolution
change indicators, not rigorous true-error bounds. All prior strict failures
outside this main band remain applicable.

## Next Bounded Batch

Compute Gauss96 on [.9,1.3], [-2,-1.65], [-1.65,-1.3], then compare with
their saved Gauss64 results after the same observer weighting. These are the
remaining dominant contributors, whose current comparisons use coarse32.
Recompute the complete accumulated budget, retaining failed coarse comparisons
separately. Do not lower the accuracy target, discard the 30M startup or refit
physical parameters. Then move toward a like-for-like independent physical
benchmark rather than treating convergence work as a quantum-gravity discovery.

## Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_positive_observer_refinement.py
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_observer_reconstruction.py
```

Immutable output `data/derived/direct-wave-positive-observer-refinement-v1`
contains new spectra, weighted transforms, all comparisons, per-interval
budgets, node records and dependency hashes. Existing output refuses overwrite;
a fresh reproduction needs a versioned output path. All jobs terminal.
No new physics, independent physical validation, or broader goal completion.
