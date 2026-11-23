# Corrected Startup Source Control

## Result

Fresh radial and source evaluations on the96-node consistent startup y grid
pass all four component comparisons (omega+/-0.5,N32/48) at the unchanged1e-6
relative threshold. This replaces no historical data and does not establish a
repaired complete source. The previous dense trajectory batch and this source
batch made concrete progress; no new physics is claimed.

## Implementation and checks

Four bounded single-thread Julia ISEM jobs sampled the NEW startup radii, with
the explicit-control route, no selector, no GSN fallback and no warnings. The
producer asserts3.5<r<3.55. The runner validates the consistent dense trajectory
and its independent-variable crosscheck before exporting binary64 radii. All
four jobs completed normally.

The local path freshly evaluates PiecewiseIn and the reduced source at the same
binary64 radii. Its previous same-parameter Wronskian is reused only after hash
verification. The other path independently assembles the unreduced source with
literal coefficients and radial-ODE second derivatives at60digits. Both paths
share the checked consistent trajectory and dy Jacobian; this is NOT a new
independent trajectory comparison. Startup windows use betainc and an explicit
polynomial respectively. New dy weights must not be confused with old Mino
weights. The radial/source argument uses rounded radii on both paths, while the
trajectory grid retains longdouble radii and explicit gaps; this distinction
remains recorded rather than being hidden by a phase fit.

Largest relative differences across the four cases:

| Quantity | Difference |
| --- | ---: |
| Radial values/derivatives | 2.286e-13 |
| Unreduced versus reduced source | 1.043e-10 |
| Pointwise integrand | 2.553e-10 |
| Integral | 2.524e-10 |
| Independent quadrature change | 3.458e-14 |
| Local quadrature change | 1.478e-13 |

N48 independent fine integrals:

```text
omega +0.5:  0.4302677990244207  - 0.18523659503137718 i
omega -0.5: -0.037009930282146976 - 0.0260649028344574 i
```

The normalization differences track the integral differences: maximum2.525e-10.
For the weak negative total, even the N48 startup normalization difference
produces a component discrepancy of order1e-12. This must not be interpreted as
a physical source correction or combined indiscriminately with other solver
normalizations.

## Reproduction and next batch

```bash
.venv/bin/python scripts/direct_wave_consistent_startup_run.py
.tools/pybhpt/bin/python scripts/direct_wave_consistent_startup_local.py
.venv/bin/python scripts/direct_wave_consistent_startup_compare.py
```

The runner uses `scripts/direct_wave_consistent_startup_radial.jl`. Versioned
output directories are `direct-wave-consistent-startup-{radial,local,comparison}-v1`.
All refuse overwrite and record provenance. All jobs are terminal.

Next recompute the remaining consistent-trajectory source segments. Use a
coherent independent normalization across the full sum: fresh ISEM exterior
radial data at N32/48, with matching normalization for startup, near-horizon and
tail. Do not merely mix old GSN exterior normalization with ISEM startup and
then attribute cancellation-amplified differences to physics. Reusing fixed-gap
radial values requires exact node and physical-parameter checks. Preserve both
N levels and compare full sums as well as individual components. The local
path's single checked Wronskian remains the local reference, not a fitted
normalization for the independent path.
