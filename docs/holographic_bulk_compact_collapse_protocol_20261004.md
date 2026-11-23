# Fixed-Cap Compact Radial Collapse

October 4, 2026. Numerical extension of the
[exact compact probe](holographic_bulk_compact_pair_protocol_20261004.md).
Keep the full Wightman kernel and exact advanced scalar, their source
normalizations and all six tensor components. No actual cap integration
or contour-width limit is computed by this script.

## Target and Domain

Use the same compact external source j_P and fixed cap observation0
`(tau,r,Y)=(.7,2.4,.35)`. Directly integrate the smooth boundary kernel
against j_P to obtain P_j, differentiate analytically, and compare the
OUTWARD outer-radial face to `-H[P_j]`, with no adjustable coefficient.
This target must use the Poincare-to-Rindler weight `Omega^-3` in the
boundary kernel pairing, not an unweighted Rindler source array.

The complete Lorentzian support for positive Poincare time lies within
Rindler `T in [0,1.05], r>1.25, Y in [-1,1.4]`. Indeed the source has
`x_b-t_b>=.4`, `x_b+t_b<=3.6`, and `t_b/x_b<=1.3/1.7`.
Bulk advanced support implies `x-t>=.4`, `.4<=exp(Y)<=3.6`,
`T<=atanh(1.3/1.7)<1.05`, and `r>=1.7/1.3>1.25`.
The last inequality follows from the boundary-to-bulk null arrival
`s-T>=acoth(r)`. Thus the horizon, transverse and upper-time faces
vanish exactly for the exact compact scalar, not for a finite-width
approximation. At finite outer radius only that face and the outward
initial face remain. The latter has its lower-time minus sign.

## Controls and Gates

Retain the first exploratory radial cases r8/order64/source256 and
r32/order96/source512, which were not yet independently qualified.
Evaluate r4,8,16,32 at order128/source512; at r32 independently increase
face order to192 and source order to1024. Require separate refinements
below1e-4 and last target difference below.1. Target differences are
finite-cutoff effects, NOT quadrature errors. No extrapolated value is fitted.

Evaluate the initial face at r8,16,32 with order128/source512, and r32
with independent order192/source1024 changes. Record tails separately;
their smallness does not prove joint uniformity under cap integration.
Check the boundary pairing against direct Poincare scalar derivatives
and a separate source refinement. Preserve any failure, including failure
of apparently improving radial values to pass independent quadrature.

This control tests the coefficient/sign of the proposed fixed-cap
Lorentzian collapse. Analytic support, convergence and joint bounds
must be reviewed separately before using it in the two-vertex observable.
No full selected diagram, entropy result, novelty, state map or unification
is established here.
