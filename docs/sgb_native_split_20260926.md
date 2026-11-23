# Compiled Split-Product Equivalence

## Purpose

Reduce the cost of the pending degree22/26/30 resolution study without
changing the established split-product arithmetic. This is a numerical
implementation check, not evidence for the physical model.

## Implementation

`scripts/sgb_native_split.c` computes the same four ordered partial products
per inner index and the same Neumaier compensation as the Python reference.
The shared library is built with GCC, `-fno-fast-math` and
`-ffp-contract=off`. The ctypes wrapper checks the long-double representation
against NumPy. The original Python implementation and design remain intact.

## Evidence

- `sgb_native_split_audit.py`: all16 previously MP-audited product vectors
  match exactly; three seeded rectangular controls match the Python kernel.
- The audit's `--verify` replay passes, including source/library hashes.
- `sgb_native_design_check.py`: full reconstruction of the frozen degree26
  design passes exact numerical array equality for all seven saved arrays:
  design, rhs, columns, selected, selected_products, points and norms.
- The design is15912 by1543, covering1989 training points with16 workers.
  Normalization and extended-precision column scales are included in the
  comparison. NumPy's float128 label here does not mean113-bit precision;
  this platform uses extended precision with64 significant bits.
- Reports preserve source, library and input hashes in
  `data/derived/sgb-native-split-v1/report.json` and
  `data/derived/sgb-native-design-check-v1/report.json`.

The full compiled reconstruction has been run once; its separate `--verify`
mode has not yet been run. No controlled end-to-end speed benchmark was
recorded, so no numerical speedup factor is claimed. Exact array equality
does not imply byte equality of long-double storage padding or independent
physical validation.

## Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_split_audit.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_design_check.py --verify
```

## Next

Use the validated kernel to assemble the pending degree22 and30 designs
from the already verified radial inputs. Validate selected rows against
arbitrary precision, fit and replay each resolution, and evaluate fresh
native residuals and field differences. Preserve fixed weights, sample
coverage and acceptance gates. No new fit or resolution convergence was
established in this batch; previous nonconvergence remains unresolved.
