# Original Master-Equation Crosscheck

## Result

Direct integration of the original frequency-weighted local quartic axial
equation reproduces the transformed-equation derivative to within `3.71e-6`
across the four smaller-step controls. At step 0.0003, the differences are
`1.14e-7` and `1.55e-7` for the two numerical settings. This supports the
Liouville transformation implementation but is not a fully independent
reproduction: the two paths share asymptotic boundary series, source inputs
and the integration library.

The published printed-precision mismatch remains unresolved. No paper-error,
new-physics or full massive-scalar QNM claim follows from this crosscheck.

## Independent Equation Path, Shared Boundaries

The original metric and axial potential were separately transcribed from
the retained Cardoso et al. source into `quartic_original_equation_control.py`.
In the fixed-horizon coordinate, let `s=dr/dx`, original potential U and
frequency weight w. The directly integrated equation is

```
s^2*Psi_RR + s*s_R*Psi_R + (omega^2*w-U)*Psi = 0.
```

It is represented in the common integration routine by the effective
frequency-dependent potential `U-omega^2*(w-1)`, without transforming the
bulk equation. The original boundary derivative is obtained from the
previous transformed series using `Psi=w^(-1/4)*phi`, hence
`Psi_R/Psi=phi_R/phi-b1*w1_R/4` to first order.

Local tests verify both speed and potential transformation identities at
five exterior radii and recover the GR mismatch at zero coupling. The
comparison checks upstream code hashes before reusing its saved results.
All twelve direct roots and their residuals are retained.

The two finite-coupling implementations have different unspecified terms
beyond first order. Their agreement is therefore assessed on symmetric
derivatives, not exact equality of finite-step roots. The smallest step in
the tighter variant shows more numerical scatter, so shrinking the step
alone is not justified as a route to greater precision.

## Reproduction

```
python3 scripts/quartic_original_equation_control.py
python3 -m unittest discover -s tests -p 'test_quartic_*control.py' -v
```

Twenty-two focused tests pass. The full suite was not rerun. No downloads,
packages, observations or data fits were needed. Report, upstream hash,
script dependencies and root records:
`data/derived/quartic-original-equation-control-v1/report.json`.

Next: increase the horizon series order and test a wider range of starting
offsets while keeping the source equations unchanged. A second independent
boundary or spectral method is still needed before assigning significance
to the paper comparison. Cubic contributions and full heavy-field matching
remain essential and are not supplied by this quartic-only check.
