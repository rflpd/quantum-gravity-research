# Global GR Benchmark For The Local Quartic Solver

## Result

A two-sided Regge-Wheeler integration recovers the Schwarzschild ell=2,
n=0 frequency at zero EFT coupling. Four boundary/contour variants agree
with a fresh qnm 0.4.4 continued-fraction computation to absolute error
at most `3.07e-10` in M*omega. This is known GR, not a quantum correction.

The reference is computed afresh with `SchwOvertoneSeq`, not fitted into
the differential equation. The integration root starts from `0.37-0.09i`.
Reference package: [qnm documentation](https://qnm.readthedocs.io/en/latest/).
An older RN collocation implementation exists in the workspace; it was
inspected but not changed or rerun. This new check exercises the boundary
method intended for the local quartic operator.

## Method And Controls

In units M=1, use `f=1-2/r` and `U=f*(ell*(ell+1)/r^2-6/r^3)`.
Integrate the ingoing solution from `r=2+epsilon` to the matching radius.
Integrate the outgoing solution inward along
`r=r_match+s*exp(i*angle)`. The selected positive contour angles suppress
the outgoing exponential at the chosen damped frequency. All contours stay
to the right of r=2; no singularity is crossed.

The root is equality of logarithmic derivatives at the matching point.
Both solutions may be normalized arbitrarily at their own boundaries.
No finite real-axis QNM norm is used. The outgoing recurrence was implemented
numerically and crosschecked against the exact symbolic coefficients through
order nine. A deliberately detuned frequency produces a nonzero mismatch.

| Boundary variation | Absolute reference error |
| --- | --- |
| length 40, angle 0.7, order 12 | 2.35e-10 |
| length 60, angle 0.7, order 16 | 7.31e-11 |
| length 40, angle 0.9, order 16 | 1.90e-10 |
| matching radius 4, inner offset 3e-6, tighter tolerance | 3.07e-10 |

Acceptance thresholds were set before execution: reference error and
inter-variant spread below 1e-6, matching residual below 1e-7. All pass.
These are empirical component tolerances, not a certified spectral bound.
Changing several settings together is a robustness check, not an isolated
error decomposition. The smaller horizon offset did not improve the error;
do not assume moving the starting boundary closer always helps numerically.

## Reproduction

```
.venv/bin/python scripts/quartic_gr_global_control.py
python3 -m unittest discover -s tests -p 'test_quartic_*control.py' -v
```

Seventeen focused tests pass, including symbolic/numeric recurrence agreement.
The reference calculation uses the existing venv qnm installation; tests use
system Python for SymPy. No packages were installed. Report, settings, root
status, residuals, elapsed times and script hash are retained in
`data/derived/quartic-gr-global-control-v1/report.json`.
The full repository suite was not rerun.

## Next And Limits

Extend this integration to the retained first-order local quartic operator,
with matching boundary corrections. Compare symmetric coupling derivatives
over multiple step sizes and numerical settings; do not infer derivative
accuracy from the zero-coupling success alone. The finite-order horizon seed
also needs error control. Cubic corrections and complete heavy-field operator
matching remain required for the actual research target. No nonzero-coupling
frequency, observation, or new physics is reported here.
