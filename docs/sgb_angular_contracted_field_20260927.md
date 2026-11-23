# Angular-Contracted Field Evaluator

## Purpose And Implementation

The previous all-column horizon audit was substantive progress. This batch
adds `scripts/sgb_angular_contracted_field.py` to make full native corrected
matrix assembly practical without reverting to coefficient re-expansion.

For each fixed angle and map column, contract the Legendre factors and
their first two derivatives into radial coefficient triples. Reuse those
triples over radii, evaluating the Chebyshev factors and the original x
powers, charge terms and axis factor. Return all 24 native field jets in
the original order. A precision-local cache refuses evaluation after the
mpmath precision changes. Existing evaluators and artifacts remain intact.

## Saved Pilot Check

`scripts/sgb_angular_contracted_check.py` substitutes the angular-contracted
field evaluator and the previously checked boundary-profile evaluator in
the existing pilot. It restores module functions after each worker task.

All six fixed columns, three angles and three radii were checked at both
100 and 120 decimal digits. Every saved raw jet, corrected jet, full
equation action and correction action agrees with the original pilot at
all 40 recorded digits. Boundary and action-linearity gates pass. Cache
precision-change rejection is checked in every case.

Both commands exited 0; replay reproduces the complete report exactly:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_contracted_check.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_contracted_check.py --verify
```

Artifact: `data/derived/sgb-angular-contracted-check-v1/report.json`.
The report retains all 18 case records, dependency/reference hashes and
explicit scope. This is implementation cross-checking, not independent
physical validation.

## Additional Radial Check And Timing

An observational timing check used rounded map column 771, angle .683,
100 decimal digits, and 64 x coordinates constructed by
`mp.mpf(str(x))` from `np.linspace(.0001,.9999,64)`. The production p is
`mp.mpf(float(1+np.sqrt(1-.85**2)))`. Compare the original
`sgb_factored_infinity.jets` with one `AngularField` construction followed
by evaluations at every x, including construction time in the latter.

- Original elapsed: 4.205277319 seconds.
- Contracted elapsed: 0.215141403 seconds.
- Ratio: 19.5466x; one run, not a whole-solver speedup claim.
- Maximum abs(original-new)/(1+abs(original)) over all 1536 jet entries:
  1.24596142689384684035338341594e-97, below the fixed 1e-70 check.

Unlike the pilot report, this timing observation was printed by a one-off
command and is not an independently saved/replayed benchmark artifact.

## Next Work And Limits

Audit local equation-operator precision before building the corrected
2313-point matrix. The original 1728-point cache stores binary64 local
operators, whereas the later 261 and 324-point caches have high-precision
paths. Do not assume promoting the original floats to mpmath restores
their missing precision or resolves cancellation. Establish a suitable
high-precision operator path and compare its actions with fresh geometry
evaluations before assembling the full matrix.

Then assemble the native corrected design with the unchanged direct
manufactured source, weights, coordinates and solver cutoff; recompute
column norms and test rank/actions before fitting. Neither the full design
nor the fit has been completed. Reserved24 physical validation points are
untouched. No qualified physical metric, continuum convergence, ringdown
prediction or new physics has been established.
