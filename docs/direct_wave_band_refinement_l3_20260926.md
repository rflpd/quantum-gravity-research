# Frequency Spacing 0.0125 Check

## Completed Work

Added 32 midpoint frequencies with the unchanged matched-window worker and
64/128 source-panel controls. All children exited zero with empty stderr.
Combined grid has 65 frequencies and 130 verified source arrays. Maximum
source sampling change is 5.620e-12 relative. Recorded dependency hashes also
verified; no physical parameters, windows or band endpoints changed.

## Aggregate Gate Still Fails

| Diagnostic | Spacing 0.025 | Spacing 0.0125 | Relative change |
| --- | --- | --- | --- |
| Baseline band norm | 0.492728 | 0.514230 | 4.364% |
| 30M difference/baseline | 0.305795 | 0.293008 | 4.182% |
| 90M difference/baseline | 0.159193 | 0.152537 | 4.181% |

The 1% gate fails for all three. Changes reverse direction from the preceding
refinement; do not assume monotonic convergence or extrapolate a settled value.
These are finite-positive-band raw-coefficient diagnostics, not strain,
radiated energy, observational contamination fractions or a full waveform.

## Error Localization

The interval report separates squared norms of the baseline and the two
startup differences. Baseline changes now concentrate in [0.2,0.5], with
fine-minus-coarse squared-norm contributions about +0.005165, +0.008131,
and +0.008331 in successive 0.1-wide intervals. Thus the previous [0.2,0.4]
localization was not a proof that [0.4,0.5] had converged.

The unnormalized startup-difference norms change much less than the baseline
norm in this refinement. Much of the ratio movement is therefore denominator
movement. This distinction is recorded, but the declared joint gate is retained.

## Reproduction And Artifacts

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_band_refinement.py --level 3
.venv/bin/python scripts/direct_wave_band_intervals.py --level 3
```

Immutable outputs: `data/derived/direct-wave-band-refinement-l3` and
`data/derived/direct-wave-band-intervals-l3`. The latter retains the verified
combined raw spectrum, ramp durations, frequency grid and per-interval changes.
Its compact spectrum hash was independently checked. Both processes returned
zero; no jobs left running. Earlier failed convergence records remain intact.

## Next

Run the corroborating fixed-band spacing 0.00625 level, emphasizing baseline
structure over [0.2,0.5] without dropping the remaining band or changing the
three diagnostics. Keep the 1% threshold. If the baseline remains unstable,
cross-check frequency quadrature with an independent integration scheme before
further blind dyadic refinement. No validated inverse transform or new physics.
