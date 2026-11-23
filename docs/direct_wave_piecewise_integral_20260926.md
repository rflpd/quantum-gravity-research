# Joined radial source integration

Date: 2026-09-26. Previous continuation batch was progress. This batch reruns
the rejected source frequencies and a regression control. No waveform or discovery.

## Implementation and checks

`scripts/direct_wave_piecewise_integral.py` supplies MST In below r=1.9 and
DOP853 outward continuation above it, seeded at r=1.8. It compares values and
derivatives over r=1.82,1.86,1.9,2 before integrating. Negative-frequency MST
uses simultaneous m/omega reversal plus conjugation ONLY for the auxiliary
radial solution; physical source m=2 and phase omega*t-2*phi are unchanged.
No fitted normalization or blending of physically different solutions.

Three frequencies(-.5,.5,.7), two endpoints(-40,-50), two sample counts
(2049,4097). All12 cases completed under30second subprocess caps, exit0.
All array hashes verified. Immutable outputs:
`data/derived/direct-wave-piecewise-integral-v1/`.

Join comparisons are below2.4e-13; overlap W variation below7.2e-15.
Two new unit tests pass: moving the join from1.9 to2.0 leaves radial values
and derivatives consistent at the tested points/frequencies, and unsupported
radii are rejected. This is a limited-domain evaluator, not a universal solver.

## Source convergence

| omega | Sampling change at-40 | Sampling change at-50 | Fine endpoint change |
| --- | --- | --- | --- |
| -.5 | 1.03e-3 | 2.11e-3 | 7.81e-4 |
| .5 | 9.70e-10 | 6.44e-9 | 5.23e-9 |
| .7 | 5.17e-9 | 2.30e-8 | 9.51e-8 |

These are relative changes, not statistical uncertainties or rigorous bounds.
The .5 regression agrees with the previous same-grid overlap result to4.08e-12.
The negative coefficient is approximately9.65e-7-9.91e-7i, much smaller than
the positive-frequency controls, but its sampling changes do NOT meet1e-8.
The .7 endpoint change also exceeds that target. Neither is promoted to a
precision-validated spectral point merely because the radial checks passed.

This separates successful radial continuation from unresolved source quadrature
and cutoff accuracy. It does not prove the cause of the negative coefficient's
remaining error. Cancellation is a plausible numerical concern, not an
established physical explanation or new effect.

## Next action

Measure absolute as well as relative error for the weak negative-frequency
integral. Compare higher-resolution quadrature and independently partitioned
integration, including the source-window transitions, while keeping physical
parameters fixed. Extend the .7 endpoint sufficiently to test its tail. Use
explicit acceptance criteria; avoid silently loosening them to obtain a plot.
No broad spectral production or inverse transform until these checks pass.

Executed the12-case script and
`.tools/pybhpt/bin/python -m unittest discover -s tests -p test_direct_wave_piecewise_integral.py`.
All sessions terminal. Broad goal incomplete; no new physics.
