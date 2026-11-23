# R3F2 S2 x S2 Kerr Control

The exact `S2 x S2 x T3` inventory was replayed directly on nine fixed
Lorentzian Kerr probes. The external Kerr Riemann tensor was transformed to a
local orthonormal frame, while the internal flux was taken as

```text
F4 = f vol(S2) wedge vol(S2)
```

with `f=1` for the reported shape values. Separate unit-curvature controls
were run for the first and second `S2`, along with their joint unit-curvature
control. Internal-only baselines were subtracted before comparing external
shapes.

## Result

The flat branch has rank one, with `B21[29]/B21[30]=2`. The curved controls
have rank two and their support is exactly:

```text
B21[5], B21[29], B21[30]
```

The two `S2` controls agree under factor exchange. After removing the common
flat `X^3 f^2` baseline, the joint curvature increment equals the sum of the
two unit-curvature increments to the recorded floating-point tolerance. Thus
the independent internal curvatures do not create a third external Kerr shape
in this partial basis.

## Meaning

This is a stronger Lorentzian version of the product inventory, not a completed
black-hole calculation. It narrows the available partial `R3F2` source space;
it does not provide the missing coefficients, metric variation, flux
backreaction or supersymmetric completion.

## Reproducibility

```bash
python3 scripts/mtheory_r3f2_s2s2_kerr_controls.py
python3 scripts/mtheory_r3f2_s2s2_kerr_controls.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_s2s2_kerr_controls.py
c4e3524456351dfab52228e5cb0f56011ad26a81396e942c69a4bb38f75b6c42
docs/mtheory_r3f2_s2s2_kerr_protocol.json
5fe6fc034ac5cebce2fefdfea48e26ef8c2fe7fc60c7b4b9ccd6364e4dc0974e
data/derived/mtheory-r3f2-s2s2-kerr-v1/report.json
57a5089e1e0a31863176b6035b64b51e808b69f1eba95b67fa0ac4cd8aa6004f
```
