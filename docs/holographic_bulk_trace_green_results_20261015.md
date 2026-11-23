# First Regular H3 Trace Convolution: Refinement Failures Retained

## Substantive progress

The extra physical trace source F=C/2+trace(Tprep) now has an explicit
fixed-regulator L2 domain argument and an actual convolution with the
regular H3 mass-three inverse. See holographic_bulk_trace_domain_argument_20261015.md.
The Green function is nonperiodic; the numerical source still has FFT-box
approximations that require convergence checks. No torus filling or
arbitrary homogeneous solution has replaced the specified vacuum filling.

This computes psi_extra/G at three points outside the radial collar,
not the full gravitational metric or entropy. No coincidence quadrature
was needed at those points. Eight workers completed88 checkpointed radial
slices, including independent radial/spatial/source/box configurations.

## Provisional values, not convergence-certified coefficients

Baseline source8/grid129/box10/radial8 gives:

| (z,x,y) | Scalar-source part | Preparation part | Total psi_extra/G |
|---|---:|---:|---:|
| (.6,0,0) | -1.95231980e-4 | -1.87576570e-5 | -2.13989637e-4 |
| (.6,.3,.4) | -3.85060431e-4 | -2.90079295e-5 | -4.14068361e-4 |
| (1,0,0) | -2.13759614e-4 | -1.73645220e-5 | -2.31124136e-4 |

These are spatially dependent metric trace contributions at a fixed
regulator, NOT entropy coefficients and not a comparison to the frozen
replica target. Source12 changes totals to approximately
(-2.14965884e-4,-4.15205193e-4,-2.32108481e-4).

## Failed accuracy gates

Require relative changes below1e-3 for each scalar/preparation/total
component and observation; do not hide component errors by cancellation.

| Refinement | Maximum change | Gate |
|---|---:|---|
| Radial8 to12 per segment | 5.83682e-6 | PASS |
| Spatial129 to257, box10 | 1.04743e-3 | FAIL |
| Box10 to20, grids129/257 | 1.66326e-3 | FAIL |
| Source8 to12 | 4.77950e-3 | FAIL |

Driver returned exit1 AFTER writing the complete report. No threshold
was relaxed. In particular, the spatial miss remains a failure even
though it is close to the threshold. The box test changes grid spacing
slightly and therefore does not isolate image effects. Radial total is
especially stable but componentwise radial checks are the relevant gate.

The earlier very small conservation residuals were algebraic consistency
of the finite interpolant. These amplitude failures show why those results
must not be advertised as physical convergence.

## Next work

Increase source sampling to16/24 at the refined spatial grid. Separate
spatial resolution from box size: use identical spacing and aligned nodes
for enlarged boxes, e.g. size257,length10 then size515,length10*515/257.
Retain radial refinement evidence and recheck it if other parameters
change the needed accuracy. Do not use the provisional numbers as a
certified metric until the amplitude gates pass. Then extend the corrected
trace response as needed and construct the TT remainder in the original
regular domain, without duplicating the physical trace.

The fixed-regulator scalar L2 argument is not yet independently reviewed
and does not prove all interacting renormalization/state/TT-domain claims.
The complete matter, modular surface and unfitted entropy goal stays open.

## Tests and reproduction

Twelve focused tests pass. The added test checks mass-three radial equation,
short-distance normalization and integral of the positive Green kernel
(1/3), plus the Poincare/geodesic-distance relation. These tests do not
override the failed production refinement gates. Historical failures remain.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_trace_green_run.py

Exclusive output-directory creation prevents overwriting evidence. Replay
in a separate workspace with that directory absent. Production report:
data/derived/holographic-bulk-trace-green-v1/report.json, with nine input
hashes and all configuration/component values; individual slices retained.
Report SHA256
90385ab3f153d86eb60d255115c52bfe05617e0a66cc0ba15a5cbaf8d4495505.
Domain argument SHA256
1e420c26eebcf2ae566f4f0ec0f6b75318904c2c60161605c41e7473004e7332.
No full independent replay or external review. Previous/current goal turns
progress; all owned commands terminal. Full objective ACTIVE.
