# Corrected Inner Sources and Total

## Result

The corrected finite-window source sum is now assembled at omega+/-0.5 and
N32/48. Weak-signal total disagreement improves from1.539e-6 to3.671e-9/5.229e-9.
Both cross-N total comparisons pass. The unchanged conservative segment-envelope
gate nevertheless FAILS for negative omega,N48, at2.124e-6 versus1e-6. Overall
report remains false. Do not describe this as all-gates validation or new physics.
The previous exterior batch and this inner/aggregate batch made progress.

## Inner source work

Four fresh explicit-gap ISEM jobs on the1008-node near-horizon grid completed
normally, without warnings or fallback. Tail radial data were reused only after
hash verification and exact gap equality. All inner cases' incidence amplitudes
and eigenvalues exactly match corresponding corrected startup runs. The same
physical a,E,L and pinned solver controls are retained.

Near-horizon and tail sources were freshly assembled on the corrected shared
trajectory, using60-digit unreduced coefficients versus the local regularized
source. The local horizon series is checked at orders12/16 throughout the inner
domain; maximum source change4.502e-15. This justifies using that representation
also above the former local gap.01 switch for this tested interval. Largest
unreduced/regularized source difference is1.899e-14. Window complements avoid
endpoint subtraction loss. No independent trajectory claim is added: both
paths share the separately checked consistent trajectory/Jacobian.

All eight inner component cases pass unchanged1e-6 gates. Independent/local
quadrature changes<=2.668e-14. Normalization dominates observed integrand
differences. Original radius-based and inconsistent-input failures remain intact.

## Complete finite-window audit

Four segments are summed at each frequency/resolution, preserving original
total-disagreement and segment-envelope1e-6 checks. The local summed-quadrature
check is also retained explicitly. Observed agreements are not rigorous bounds.

| Case | Total disagreement | Segment envelope / total | Gate |
| --- | ---: | ---: | --- |
| +0.5,N32 | 1.846e-10 | 2.580e-10 | PASS |
| +0.5,N48 | 2.525e-10 | 3.529e-10 | PASS |
| -0.5,N32 | 3.671e-9 | 1.154e-7 | PASS |
| -0.5,N48 | 5.229e-9 | 2.124e-6 | FAIL |

Cross-N total changes:1.881e-10 positive,3.195e-9 negative, both pass1e-6.
Negative summed independent quadrature changes<=2.715e-9 of total; local<=9.543e-9.
The corrected local negative total changes by1.692e-8 relative to its old value.

Corrected local negative total:

```text
9.646797045039868e-7 - 9.910002361755405e-7 i
```

The surviving conservative-envelope failure is consistent in scale with the
N48 shared normalization difference (3.210e-11) multiplied by the roughly66378
component-magnitude cancellation ratio. This is a hypothesis for a dedicated
correlation audit, not grounds to discard the failed check or fit normalization.
The lower-N case passing while higher-N fails also cautions against assuming
monotonic numerical improvement with N.

## Reproduction and next batch

```bash
.venv/bin/python scripts/direct_wave_consistent_near_run.py
.venv/bin/python scripts/direct_wave_consistent_inner_compare.py
.venv/bin/python scripts/direct_wave_consistent_total_audit.py
```

The runner uses `direct_wave_consistent_near_radial.jl`. Outputs are versioned,
refuse overwrite, hash dependencies, and all jobs completed.

Next algebraically separate the common normalization discrepancy from residual
segment source differences using the independently recorded Wronskians. Keep
the original conservative failure; report both the old envelope and a justified
correlated decomposition without fitting to the final sum. Check numerical
closure and whether residual source/trajectory errors meet the total budget.
Then decide whether independent normalization refinement is needed. This is
still only two frequencies in one specified windowed GR setup, not a full
waveform, observational test, or bridge to quantum mechanics.
