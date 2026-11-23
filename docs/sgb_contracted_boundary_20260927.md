# Contracted Horizon Profiles

## Purpose

Reduce repeated high-precision field differentiation before building the
global native boundary-corrected manufactured benchmark. This is numerical
infrastructure, not a physical prediction or discovery.

## Implementation

`scripts/sgb_contracted_boundary.py` contracts each radial polynomial block
at the true Kerr horizon into angular coefficients for field values and
radial slopes. Angular polynomial derivative triples and explicit product
rules then produce the nullness, surface-gravity and angular-velocity
profiles used by the existing stable radial correction. Only the simple
geometric K factors are differentiated numerically with mpmath.

The production compactification radius and true horizon remain distinct.
The map's binary64 coefficients are converted to arbitrary precision without
decimal reinterpretation. Construct a cache inside each precision context;
reuse across angles at that precision. Calling profiles after changing
precision raises ValueError. Boundary corrections can subsequently be reused
over radii, as in the existing pilot.

## Evidence

Commands, both exit 0:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_contracted_boundary_check.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_contracted_boundary_check.py --verify
```

Report: `data/derived/sgb-contracted-boundary-check-v1/report.json`.
The same six columns, three angles and three radii as the previous pilot
were tested at 100 and 120 decimal digits using 18 worker processes.
All raw/corrected jets, full actions and correction actions match the
original recorded arrays at all 40 saved digits. The inherited boundary
and action-linearity gates also pass. The report preserves source and
reference artifact hashes. Replay reproduces the entire new report exactly.
This is implementation cross-checking, not independent physical validation.

A separate single-run wall-clock check at 100 digits, column 771 and the
same three angles, measured 6.695480911 seconds for original profiles and
0.034733498 seconds for construction plus reuse of the contracted cache
(192.77x). Timing was observational, not a preregistered performance gate,
and says nothing yet about full solver speed. The same check confirmed that
changing precision to 120 rejects reuse of the 100-digit cache.

## Next Work / Limits

Build the separately versioned full corrected benchmark design using this
cache. Preserve the direct manufactured source, coordinate policy, equation
weights and solver cutoff; recompute column norms for the changed basis.
Check full design actions and rank before fitting. Reuse this pilot to
validate further acceleration. The reserved 24 physical validation points
remain untouched. No all-column certification, successful global fit,
continuum convergence, qualified physical metric or ringdown prediction
has been established.

The preceding goal turn was a user-requested status explanation, with no
new research evidence. This batch resumes substantive work with a tested
implementation; the overall research goal remains active.
