# Radial Split-Product Designs

Built degree22 and30 designs using the previously verified radial maps and
added expansions, and the native kernel validated against the full degree26
reference. Both complete reconstruction runs pass exact equality of all
seven arrays and report hashes. No fit was run in this batch.

| Radial degree | Rows | Free columns | Training points | Reconstruction |
| --- | --- | --- | --- | --- |
| 22 | 15912 | 1291 | 1989 | Exact |
| 30 | 15912 | 1795 | 1989 | Exact |

Angular degree remains30. Coordinates, normalized right-hand side and
physical component norms match the degree26 reference exactly. Old local
operators are expanded with the same binary64 basis policy; added operators
use the previously verified expansions. Map products use split partial
products and compensated extended accumulation. Weighting and column norms
remain extended precision; final normalized solver inputs are binary64.

## Provenance

Builder: `scripts/sgb_split_radial_design.py`.
Outputs: `data/derived/sgb-split-radial-design-v1/degree-{22,30}/`.
Each directory contains `design.npz` and `report.json` with source/library,
reference and input hashes. Original artifacts were not changed.

SHA256 of the design archives:

- degree22: `5225c947e98c1b591c890214d0398e3ea9316aef0f7e6dd828df85d7e573e24e`
- degree30: `7ed15545e18fa9875b007995f2298856d86a1086c07df60eca9f189507110c06`

Both commands completed successfully after the first builds:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_design.py --n 22 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_design.py --n 30 --verify
```

Each build/replay uses16 workers. Builds overlapped, as did some replay work;
this is a configured worker count, not a measurement of sustained CPU use.

## Remaining Gates

Degree-specific arbitrary-precision row validation must precede fitting.
Then fit with the frozen cutoff and high-precision parameter recovery,
replay the fits, evaluate fresh native exterior/horizon probes, and compare
field/derivative changes across22/26/30. Exact matrix reconstruction is
reproducibility, not accuracy or resolution convergence. Previous physical
nonconvergence remains unresolved; no qualified metric or new physics.
