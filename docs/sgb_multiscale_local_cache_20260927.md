# Multiscale local operator cache

## Question and result

Can the frozen 324 additional coverage coordinates supply reproducible local
operators and sources for the n26,L30 coverage experiment? Yes, with
coordinate-specific exact-zero substitution backed by the previously replayed
rational certificates. This is a numerical prerequisite, not a physical result.

All 324 raw 100/120-digit pairs disagree at 75 saved digits. Preserve these
raw arrays; none is silently accepted. Replacing only entries whose matching
coordinate/component/column certificate has exact numerator zero gives
agreement for all 324 operator/source pairs. All 1,944 nonzero entries in the
certified columns match their exact rational values at 75 digits at both
precisions, with no replacements. No tolerance-based mask is used.

## Reproduction

Script: `scripts/sgb_multiscale_local_cache.py`.
Artifacts: `data/derived/sgb-multiscale-local-cache-v1/`.
Each point JSON retains raw and corrected precision pairs and nonzero controls.
`report.json` records input and point hashes, failures, and scope.
`local-operators.npz` contains points (324,2), operators (324,8,24), and
targets (324,8). Operators and targets retain decimal strings.

Commands, both completed with exit status zero:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_local_cache.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_local_cache.py --verify
```

The second command recomputed all points with 32 workers and compared all point
records, report content, and cache arrays exactly. It did not merely inspect
hashes. Replaying the same implementation is not independent physical validation.
Build refuses an existing output directory; verification does not overwrite it.

## Limits and next action

Certificates cover columns 12,13,14 only at the matching rounded coordinates.
The other columns and source have precision agreement, not exact certification.
No new fitted metric, convergence result, ringdown prediction, or new physics.

Next expand these operators using the fixed n26,L30 basis and append to the
existing 1,989 training coordinates: 2,313 points / 18,504 scalar rows. Preserve
the map, component weights, split-product assembly, and solve cutoff. Adding
rows changes the least-squares objective, even with fixed component weights.
Audit the resulting fitted action and parameter recovery before evaluating
the 24 reserved validation points. Those residuals remain unevaluated here.
Preserve all earlier failed pilots and regression outcomes.
