# Potential Consistency and Release-Origin Pilot

## Finding

The stored factored potential does not exactly represent the rounded physical
a,E,L passed to the independent solvers. Its coefficients and turning point
were originally derived with unrounded E,L, then rounded separately. This
numerical consistency issue reproduces the previously observed local trajectory
increment error. It is not a physical anomaly or a new quantum-gravity finding.
The previous attribution batch and this diagnostic/pilot batch made progress.

## Evidence

`direct_wave_input_precision.py:build` computes energy, angular momentum, turning
root and polynomial quotient at high precision, then converts each to float.
The subsequent local track uses the stored quotient, while independent solvers
reconstruct a potential from rounded E,L. The effective local turning radius is
the exact sum of stored rp and distance, not necessarily stored rt.

`scripts/direct_wave_potential_consistency_audit.py` holds binary64 a,E,L fixed
and independently reconstructs the physical potential and consistent factorization
at60/90digits. It also reproduces the effective stored track's potential and
rounded-horizon Delta convention without modifying them.

- Consistent outer root:3.545495568261146657879766359486...
- Stored effective outer root exceeds it by2.0227084938225124e-13 M.
- Stored turning-radius physical-potential residual:-9.37319e-15.
- Across601 samples from3.2 to3.5, maximum relative potential mismatch is
  5.945e-12; consistent high-precision factorization error is<=8.421e-87.
- The stored-potential model predicts the local time/phi increment error to
  within8.793e-14 M and1.233e-14 radians, passing the predeclared1e-12 diagnostic
  explanation gate. Its predicted inner time shift is about-2.382e-10 M.
- 60/90digit increment agreement is4.419e-58, passing1e-45.

Changing only the potential reproduces the shift at saved binary64 output
precision; the rounded-horizon Delta contribution is not resolved there. This
does not partition every arithmetic contribution or explain the independent
KerrGeoPy discrepancy by itself.

## Consistent release origin

`scripts/direct_wave_consistent_release_track.py` rebuilds root, horizon and
factorization consistently from the fixed rounded a,E,L, keeping their values
at high precision. It integrates the regular y-coordinate equations from the
outer turning root with t=phi=0, using fixed quadrature breakpoints and no phase
fit. Seven saved exterior radii are tested at60/90digits.

Absolute time/phi coordinates agree across precision levels to2.459e-56.
Their differences match the previous unfactored radial-coordinate integrals
to1.351e-86; both fixed1e-45 checks pass. These independent formulations still
share Kerr physics and physical inputs, so this is numerical cross-validation,
not external physical verification.

At r=1.8000173739566059, the consistent pilot has time257.9266889777253 M and
phi39.982188725285646 radians. Existing local values differ by approximately
-1.839e-10 M and-2.743e-11 radians; existing independent values differ by
-3.728e-10 M and-5.566e-11 radians. Errors vary across the exterior region.

## Limits and next batch

No production arrays or historical reports were replaced. The negative-frequency
complete-source1e-6 gate failure remains. The pilot improves the reference for
the declared fixed-binary64-physical-input convention; it does not silently
restore the slightly different unrounded original E,L model.

Next build a consistent dense trajectory representation verified against this
high-precision pilot. Propagate the same release origin, turning point and
coordinate conventions across startup, exterior, near-horizon and tail before
recomputing affected source integrals and cancellation-aware totals. Do not
replace only exterior phase with a fitted correction and call the full source
independent. Preserve the old model/results as a numerical-sensitivity record.

Reproduction in `.venv`:

```bash
.venv/bin/python scripts/direct_wave_potential_consistency_audit.py
.venv/bin/python scripts/direct_wave_consistent_release_track.py
```

Outputs refuse overwrite, contain provenance hashes, and all jobs are terminal.
Broad research goal remains active and incomplete; no new-physics claim.
