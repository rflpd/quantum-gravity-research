# Higher-Order Horizon Seed Check

## Result

Higher-order horizon seeds reduce the local quartic derivative spread to
`9.05e-8` across six settings, versus about `3.07e-6` in the earlier pilot.
The derivative remains approximately `0.0793814+0.0576077i`; its separately
normalized real/imaginary response remains `(0.212436,-0.647552)`.
The printed-source comparison `(0.22,-0.64)` still fails nearest-rounding
agreement. The tested first-order horizon truncation does not explain that
difference. This is not proof of a published error or a new physical effect.

## Method

Convert each inverse-radius polynomial to a Taylor expansion about r=2 by
the binomial identity for `(2+z)^(-k)`. This avoids numerical differentiation.
Using `a=A*z+...`, `U=C*z+...` and `phi=z^p*sum(c_n*z^n)`, the known
coefficients at each order determine c_n with denominator
`A^2*n*(2*p+n)`, where `p=-i*omega/A`. Near-resonant denominators are rejected.

The recurrence solves the same finite-coupling truncated operator as the
numerical integration; it does not elevate its higher-coupling powers to
physical predictions. Symmetric differences still target the derivative
at zero. Six series coefficients are enough to start at offset 0.01 for
this test rather than extremely close to the horizon.

| Horizon offset | Series order | Coupling steps |
| --- | --- | --- |
| 0.01 | 6 | 0.0003, 0.0001 |
| 0.001 | 4 | 0.0003, 0.0001 |
| 0.0001 | 2 | 0.0003, 0.0001 |

All use outgoing order 16, outer contour length 60, angle 0.7, matching
radius 3 and relative integration tolerance 2e-11. Offset and order change
together: this tests matched boundary prescriptions, not a complete
one-variable-at-a-time error decomposition. No certified error bar follows.

## Verification And Reproduction

```
python3 scripts/quartic_horizon_refinement.py
python3 -m unittest discover -s tests -p 'test_quartic_horizon_refinement.py' -v
python3 -m unittest discover -s tests -p 'test_quartic_*control.py' -q
```

Three new tests pass: the inverse-radius Taylor identity, first coefficient
against the existing closed form at positive/zero/negative coupling, and
direct equation residuals through order six. All 22 earlier component tests
also pass (25 total in these two commands). The full suite was not rerun.
All twelve roots, settings and dependency hashes are retained in
`data/derived/quartic-horizon-refinement-v1/report.json`.
No new data, packages or sources were downloaded.

## Decision

The first-order seed is no longer the leading numerical concern in this
tested range. Do not keep shrinking the offset or coupling without an error
model. The source comparison still requires source-author code or another
independent spectral implementation before attributing the difference.
Cap further quartic numerical refinement at that specific question; the
broader heavy-field target requires the omitted cubic gravitational response
and cannot be advanced by polishing quartic decimal places alone.
No complete heavy-field QNM shift or new-physics claim is made.
