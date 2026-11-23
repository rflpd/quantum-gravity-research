# Consistent Dense Trajectory

## Status

A new dense trajectory representation passes the high-precision exterior pilot,
two-resolution checks across all four source regions, and a separate-variable
release-to-tail quadrature check. No source integral has yet been replaced;
the existing negative-frequency aggregate failure remains. This is numerical
verification of known Kerr geodesics, not new physics. The previous consistency
diagnosis and this dense-trajectory batch both made concrete progress.

## Inputs and grids

`scripts/direct_wave_consistent_dense_track.py` fixes the stored binary64 a,E,L,
then reconstructs horizon, turning root, distance and quotient at60/90digits.
Both constructions round to identical longdouble constants. These constants
retain63 mantissa bits on this machine, rather than reverting derived inputs
to binary64. The existing QuadratureTrack integrator is reused without edits,
at step.005/order32 and step.0025/order48, with y endpoint6.

The versioned output contains:

- Exterior:3360 original fixed-radius nodes and radial weights.
- Near-horizon:1008 original explicit-gap nodes and log-gap weights, now relative
  to the consistently reconstructed horizon.
- Tail:960 original explicit-gap nodes and log-gap weights with that same horizon.
- Startup:96 NEW y-coordinate Gauss32/64 nodes from the consistent turning point
  to r3.5. These are NOT the old Mino nodes. New radial/source values are required.

Every region uses one release origin t=phi=0 at the consistent physical turning
root. Existing physical a,E,L remain fixed. Grids save explicit gaps, radii,
states, integration Jacobians, weights and orders; constants are decimal strings.
The y representation is only claimed through the finite source window, not at
arbitrarily small gaps. No old outputs or scripts were altered.

## Checks

Seven high-precision exterior reference radii: maximum time error2.843e-14 M,
phi error7.106e-15 radians (fixed absolute1e-11 gate). Maximum inter-resolution
changes on all dense grids are5.685e-14 time,7.106e-15 phi,1.422e-14 proper time.
The original input consistency problem is not repaired by tighter quadrature
alone: consistently rebuilt constants are essential to this result.

`scripts/direct_wave_consistent_track_crosscheck.py` independently integrates
in z=sqrt(rt-r), using the exact cubic Taylor identity to cancel the release
square root. It derives the physical radial polynomial directly, not from
stored quotient values. It checks r3.54, r3.5, gap1e-5, and gap2.5e-14, with
the same release origin. Its60/90digit changes are<=1.827e-47, passing1e-40.
Dense time/phi discrepancies are<=1.777e-15 and4.441e-16 after rounding the
reference outputs to binary64, passing1e-11. Zero reported discrepancies at
some probes mean equality at saved precision, not exact equality.

The formulations share GR and physical inputs; this is not external physical
verification. The four extra probes do not alone prove a rigorous error bound
at every dense node, nor do they verify radial waves or source integration.

## Reproduction and next batch

```bash
.venv/bin/python scripts/direct_wave_consistent_dense_track.py
.venv/bin/python scripts/direct_wave_consistent_track_crosscheck.py
```

Outputs refuse overwrite and hash dependencies. All processes completed.

Next recompute source integrals consistently across all regions. Startup needs
fresh radial samples at its NEW nodes and correct dy weights/Jacobian. Reuse
previous radial data only where the evaluation coordinate is unchanged and
normalization is verified; keep high-precision/explicit-gap source conventions
consistent with each region. Compute separate source implementations and a
cancellation-aware aggregate; sharing this checked trajectory must be disclosed
and not counted as an additional independent trajectory test. Preserve the old
aggregate failure and quantify the old-to-consistent model-input shift.
