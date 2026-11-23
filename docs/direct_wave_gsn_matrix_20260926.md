# Independent radial matrix

## Research purpose

Check the two homogeneous radial solutions and their Wronskian normalization
used in the existing GR plunge source integral. This follows the completed
positive-frequency IN control; it is not a new-physics search by itself and
cannot independently validate the entire waveform.

The preceding goal turn made progress: the two-level independent IN control
completed and passed its fixed gates. No discovery was established. Heavy-field
correction tests remain closed; frequency-resolution work remains complete.

## Fixed experiment

- M=1, a=0.7, s=-2, l=m=2, omega=+0.5 and -0.5.
- IN and UP solutions, with unit Teukolsky transmission normalization.
- Six exterior radii: 1.8, 2.0, 2.2, 2.5, 3.0, 3.5.
- Coarse: rstar boundaries [-30,200], tolerance 1e-10.
- Fine: rstar boundaries [-40,400], tolerance 1e-12.
- Explicit Vern9, linear method, horizon/infinity expansion orders 12.
- Julia 1.10.10, cached modules, compile=min; unchanged pinned package source
  c21fd88704aec780543a7af3b98c9d6b5b0b4f2e and resolved manifest.

Reuse the two completed IN,+0.5 rows from `direct-wave-gsn-extended-v1` after
verifying their receipt and the completed comparison. Run the six missing
cases concurrently, each with one Julia/BLAS/OMP thread and a 600-second limit.
The runner kills and reaps each timed-out process group. This is six independent
CPU-bound jobs, not a claim of 32-thread utilization.

## Files and checks

`scripts/direct_wave_gsn_matrix_case.jl` runs one case and writes its TOML.
`scripts/direct_wave_gsn_matrix.py` verifies parent receipts and pinned source,
launches the cases, and aggregates only successful rows into `radial.json`.
Partial execution is explicitly marked incomplete.

Output: `data/derived/direct-wave-gsn-matrix-v1/`.
Comparator: `scripts/direct_wave_gsn_compare.py`.
Expected comparison output: `data/derived/direct-wave-gsn-comparison-v1/`.

The comparator requires terminal success, exactly the eight unique cases,
the fixed coordinates/settings/normalization, finite input arrays, and verified
receipts. It checks all 31 pinned source files against SHA256 and Git blob SHA1.

No fitted amplitude or phase. Unchanged thresholds:

- Maximum pointwise relative R and dR/dr difference versus local implementation
  <1e-6, separately for each frequency and boundary condition.
- Maximum coarse/fine relative change <1e-6 for each solution.
- W=(Rin*Rup' - Rup*Rin')/Delta: relative difference versus local W and relative
  variation across radii each <1e-6.
- Angular eigenvalue absolute difference <1e-10; tortoise-coordinate and
  unit-transmission absolute differences <1e-12.

Negative-frequency Julia solutions are evaluated natively with fixed m=2.
The local IN implementation uses simultaneous (m,omega) reversal and complex
conjugation of its positive-frequency seed, so this checks that convention
against a distinct implementation. It does not assume fixed-m source reality.

## Result

All six new jobs completed within their individual limits. With the two
verified reused rows, all eight expected cases are present. The executed
comparator reports `gate_pass: true` with the original thresholds.

| Frequency | Boundary | Maximum relative difference | Coarse/fine change |
| --- | --- | --- | --- |
| +0.5 | IN | 1.85251e-12 | 8.01175e-11 |
| +0.5 | UP | 2.24711e-12 | 7.67663e-11 |
| -0.5 | IN | 1.41042e-12 | 2.69043e-11 |
| -0.5 | UP | 1.67638e-12 | 7.75295e-11 |

Wronskian relative differences: 1.79433e-12 (+0.5) and 1.79329e-12 (-0.5).
Relative radial variation: 1.21987e-13 and 3.37033e-13 respectively.
Eigenvalue and unit-transmission differences are zero at recorded precision;
maximum tortoise-coordinate difference is 2.66454e-15.

All 31 source files verified. The comparison receipt also records Python and
package versions (pybhpt 1.0.0, NumPy 2.2.6, SciPy 1.16.3) and hashes the loaded
pybhpt radial wrapper and compiled Cython library. Both local radial regression
tests passed. All subprocesses are terminal; no timeout or discarded case.

Reproduction commands, from the project root:

```sh
.venv/bin/python scripts/direct_wave_gsn_matrix.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_gsn_compare.py
```

Completed output folders are immutable; these commands refuse overwrite.
For a fresh repetition use explicitly new versioned output paths, retaining
the recorded source revision and manifest.

## Decision after completion

If gates fail, retain the failure and isolate boundary, normalization or
conditioning before using these results in the source integral. Do not relax
the thresholds after seeing the result.

The gates passed. Proceed to an explicit source-convention audit against the
pinned source equations: particle mass, proper-time versus coordinate-time
measure, angular normalization, derivative placement and boundary/window
terms. Separate any new independent implementation from already completed
local algebra tests. Then validate the near-horizon source and matched signal.
Do not expand the radial matrix without a specific source-domain need.
This finite radial matrix does not cover
the full frequency band, arbitrarily small horizon gaps or a source integral.
Agreement of implementations of GR is not evidence of quantum gravity.
The broader goal is incomplete and active; this is component-validation progress.
