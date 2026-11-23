# Full manufactured-source cache

Built direct sources for all2313training coordinates of the enlarged n26,L30
design. Each point uses the unchanged exact manufactured field, direct symbolic
metric derivatives and exact rational tangent Ricci evaluation. Each is checked
against production mapped native jets and complex-step Ricci at100/120digits.
No source is generated as design A times a target vector or from the projected
approximation to the target.

## Verification

- All2313points pass60digit source agreement and both1e-70relative error gates.
- Maximum relative metric-jet error:1.3306072600713189e-90.
- Maximum relative source error:1.5262115229248396e-94.
- The6earlier pilot records match exactly after the global-index offset.
- Full2313point reconstruction reproduces all exact sources, numerical pairs,
  error metrics, aggregate arrays and report exactly.

The replay recomputes the sources rather than merely checking saved hashes.
Both passes use32workers. Relative errors use1+abs(reference) denominators.
Direct and production paths still share geometry/tensor conventions, so this
is not wholly independent physical validation.

## Reproduction and artifacts

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_source_cache.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_source_cache.py --verify
```

Both exit0. Script:`scripts/sgb_manufactured_source_cache.py`.
Output:`data/derived/sgb-manufactured-source-cache-v1/`, containing2313point
records, `report.json`, and `sources.npz`. The archive contains points,
60digit decimal targets, and exact rational targets. Point records retain both
numerical precisions. Array SHA256:
`1115cd495c1805684e70a402402ce371c6f5857dbd507ac8314402c9659f3dfc`.
Output creation refuses an existing directory and verification is read-only.

The coordinates follow the existing rounded spin/radius/u policy, with native
target fields consistently evaluated at x=p/r for that radius. This differs
slightly from evaluating at the original binary64 compact x; that distinction
must be retained in fitting/validation comparisons.

## Next

Construct a benchmark right-hand side from the direct sources using the same
target rounding, frame scaling and component normalization as production.
Leave the existing design matrix, map, columns and cutoff unchanged. Fit without
feeding in target coefficients; retain solve/recovery before evaluating known
field errors. Compare exact target, previously projected target, and fitted
field separately. Use previously inspected coordinates for diagnostics, leaving
the24reserved physical-validation coordinates untouched.

This is a source dataset for an artificial numerical benchmark. No benchmark
fit has been completed here, and no physical metric, convergence claim or new
physics has been established. All failed physical fits remain unqualified.
