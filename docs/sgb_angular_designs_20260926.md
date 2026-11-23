# Full Angular Solver Designs

Built both full fixed-radial-degree26 designs with the validated native
split-product kernel and established extended normalization. All1989
coordinates, component norms and normalized rhs values match the existing
angular30 reference exactly.

| Angular degree | Solver matrix | Full reconstruction |
| --- | --- | --- |
| 26 | 15912x1347 | Exact |
| 34 | 15912x1739 | Exact |

Each verification rebuilds the whole matrix and checks exact equality of
all seven arrays: design, rhs, columns, selected, selected_products, points
and norms, plus exact report/hash agreement. Both runs completed. This
is reproducibility, not full-matrix arbitrary-precision certification.

## Artifacts

Script: `scripts/sgb_angular_design.py`.
Outputs: `data/derived/sgb-angular-design-v1/angular-{26,34}/`, each with
design.npz and report.json including source/input/protocol hashes.

Archive SHA256:

- Angular26: `65f68b24c47cc2ea5d14d5b4cb6c3d68199c611adee9108545adabf2b6cdd977`
- Angular34: `13ad3e44295cddb997b4d39863abd9813a0da2028ba3c47c836ef58e3e20f7f6`

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_design.py --lmax 26 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_design.py --lmax 34 --verify
```

Both completed successfully. Each job uses16 worker processes; builds
overlapped, as did some reconstruction work. No measured utilization or
speedup claim is made.

## Next Gates

Apply the prescribed16-row exact dyadic product checks and normalized
entry checks at both angular degrees. Then fit at the frozen cutoff,
recover parameters and replay, and test actual fitted actions before
physical evaluation. Existing controls and the18 frozen validation points
remain separate. No new angular fit, convergence result or new physics
was produced in this batch; all negative controls remain unchanged.
