# Angular Added-Row Expansions

Built all261 added local-operator expansions for fixed radial degree26
and angular degrees26/34. Unchanged policy: multiply the75-digit cached
8x24 local operators by binary64 basis values at100 working digits,
then round the expanded matrix and source targets to binary64.

| Angular degree | Expanded array shape | Full reconstruction |
| --- | --- | --- |
| 26 | 261x8x1390 | Exact |
| 34 | 261x8x1794 | Exact |

All coordinates and source targets match the existing angular30 reference
exactly. At indices0,107,108,260, the same expansion routine with angular30
reproduces the saved reference expansion and targets exactly. Both new
full261-row reconstructions pass exact array equality and report/hash
comparison. Reference control scope is four rows, not all261 angular30 rows.

## Provenance

Script: `scripts/sgb_angular_expansion.py`.
Outputs: `data/derived/sgb-angular-expansion-v1/angular-{26,34}/`, each
with added.npz and report.json, including source/map/protocol hashes.

Archive SHA256:

- Angular26: `8337486b7bcfad44356d3ba3cd411ce93d169f6d070c1c7a627d42a3c4d2f406`
- Angular34: `14f9a81f6c4ea2c2172ac718c4e20054f6b28de2cb63a6524b12109efe8d5bab`

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_expansion.py --lmax 26 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_expansion.py --lmax 34 --verify
```

Both commands completed successfully. Existing inputs were not replaced.
The18 validation points remain unevaluated for this experiment.

## Next

Assemble all1989 training points into the full split-product design for
each angular degree, using the already verified maps, unchanged physical
weights and normalization policy. Reconstruct matrices, validate selected
exact products and normalized entries, then fit/recover/replay and audit
actual fitted actions. No full solver design or fit was built this batch;
there is no new convergence evidence, qualified metric or new physics.
