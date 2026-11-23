# NS5 Full Continuum Geometric Receiver Protocol

Frozen before execution, September30,2026. Compute the SAME normalized
geometric receiver as ns5-geometric-noise-v1 directly from continuum
scattering modes. Include, rather than discard, its high-frequency tail.
The old0.1% negligible-tail gate remains failed. This is not a new detector,
not another box scan and not a relaxation of that gate.

## Finite Continuum Domain

Compute all modes with0<E<256. Subgap0<E<1 has only the horizon channel,
using the right-decaying solution and unit incoming horizon normalization.
Use E=sin(theta), Gauss24/36 over theta in(0,pi/2), Jacobian cos(theta).
Above threshold use p=sqrt(E^2-1) with dE=(p/E)dp and both incoming
channels. Panel edges are E=1,2,4,8,16,32,64,96,128,192,256, transformed
to p; Gauss12/18 per panel. Do not insert threshold endpoints themselves.

Three cases: coarse quadrature at B16, fine at B16, fine at B12. This is
144+216+216=576 radial jobs before any exact duplicate deduplication.
Use up to32workers, one numerical thread each, DOP853 rtol1e-11,atol1e-13,
maxstep.05. Evaluate both q modes AND x derivatives on spatial Gauss64/96.
Reuse upstream incoming-channel formulas and normalize per dE. In the pair
sum multiply each mode by sqrt(its dE weight); the two Wick contractions
are still required. Store compact fineB16 mode arrays for future information
calculations, plus per-job sample hashes, not full ODE trajectories.

Calculate the unmasked full E,E'<256 rectangle covariance and translated
correlations at0,.1,.25,.5. Report mode-pair groups with0/1/2subgap modes;
also record the sharp Omega>160 and min(E,E')<16 tail-corner diagnostics.
These sharp subregion masks converge less regularly than the smooth total;
do not use their apparent precision to claim a rigorous tail bound.

## Exterior Remainder

Add the leading traveling-wave estimate OUTSIDE the energy square only,
avoiding double counting. For256<Omega<512 this requires
|delta|>512-Omega; forOmega>=512 the whole delta interval contributes.
Use the previous a_hat,bX_hat definitions and integrate to3200 with
outer panel widths<=16 Gauss24/32, inner Gauss192/256. Carry the existing
leading Sobolev bound above3200. Do not call that a bound on the difference
between exact modes and the asymptotic approximation.

Record a hybrid full-variance estimate (exact finite domain plus leading
exterior remainder). Clearly separate quadrature, radial-boundary, spatial
integration, leading-remainder and UNPROVEN full-theory remainder errors.
No complete exact or string uncertainty certificate is assumed.

## Frozen Acceptance

Above-threshold flux errors<1e-7. Total energy-quadrature refinement<0.1%,
B12/16 total difference<1e-5 relative, spatial64/96 total difference<1e-5.
Translated correlations must refine to<0.1% when normalized to the variance.
Exterior leading integral refinement<0.01%. Retain every failure unchanged.
Verify positive weights, positive frequency, correct channel counts, finite
profiles, and subgap reflection modulus to1e-10. Validate the quadrature
Jacobian by integrating1 and E over both sectors to1e-10 relative.

Exact whole-report replay AND exact retained-mode-array replay required.
Focused tests plus selected NS5 regression tests. Archive/reuse provenance
and update local research state. Full spectral remainder, state/gauge/string
control and a genuine information-sensitive prediction remain goal gates.
