# Angular Test Protocol And Maps

Fixed radial degree26; angular degrees26/30/34, with existing30 as
reference. Frozen protocol is `docs/sgb_angular_test_protocol.json`.
Eighteen validation points are the Cartesian product of its listed six
decimal x values and three decimal u values, selected before new angular
fits. All18 are distinct and disjoint from the1989 training coordinates.
This is not a claim of an exhaustive search of all historical diagnostics.
No validation residuals have been evaluated for this experiment yet.

## Map Results

Same nullspace/QR, three triangular refinement steps, extended map
accumulation and1e-8 map/Gram/boundary/span gates as the reference.

| Angular degree | Parameter rows | Free columns | Worst rounded gate |
| --- | --- | --- | --- |
| 26 | 1390 | 1347 | 4.598348369e-10 |
| 34 | 1794 | 1739 | 7.068194918e-10 |

Both extended and rounded variants pass every gate. Both verification
runs pass exact reports, rechecking all gates over the whole saved map,
rounding identity and six independently reconstructed prescribed columns.
This is not full map reconstruction in the verification run.

## Provenance

Builder: `scripts/sgb_angular_map.py`.
Outputs: `data/derived/sgb-angular-map-v1/angular-{26,34}/`, transform.npz
and report.json with source, protocol, reference and archive hashes.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_map.py --lmax 26 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_map.py --lmax 34 --verify
```

Both completed successfully, using eight workers per map. No prior
artifact was replaced. No new added expansions, solver designs or fits
were built in this batch.

## Next

Expand the261 cached added operators into each new angular basis using
the existing100-digit multiplication of75-digit operators by binary64
basis values. Include angular30 reference expansion checks. Assemble full
designs with unchanged coverage, weights, native split products and
normalization; verify reconstruction and selected exact products before
fitting. Keep gates and failure records unchanged. The resulting solutions
still need physical probes and convergence checks; a valid coordinate map
is not a qualified metric or new physics.
