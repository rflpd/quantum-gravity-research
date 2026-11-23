# Outer metric and infrared coefficients: results

Previous goal turn: verified progress on the direct gravitational action
and scalar variation. This turn uses the complete smoothed boundary
constraints to determine the outer radial coefficients and investigate
their low-momentum behavior. The original goal remains ACTIVE.

## What was established

At each nonzero momentum the radial metric is z^2*C2+C0 plus a decaying
remainder. The constraints force C2 to be purely longitudinal and
C0_TT=-2*C2_LL/p^2. An independently computed Lie derivative reproduces
this homogeneous outer part exactly. Its coordinate growth therefore
does not by itself establish a physical singularity.

The small-momentum scalar coefficient is continuous but nonanalytic:

    sigma(p)=sigma(0)+1.3085370374322898*|p|+o(|p|),
    C0_LL-C0_TT=3.9256111122968695*|p|+o(|p|).

Both coefficients were derived using elliptic loop coordinates, not fitted.
The numerics independently approach these values with three fixed regulator
choices. The associated tangential coordinate vector is bounded but
direction-dependent at zero momentum. This replaces a possible artificial
1/p divergence with a precise infrared issue; it does not prove global
gauge admissibility or physical regularity.

See `holographic_bulk_heat_outer_argument_20261013.md` for the source,
normalization, radial primitives, Lie derivative and infrared derivation.

## Evidence

Outer report `data/derived/holographic-bulk-heat-outer-v1/report.json`:
SHA256 `9fc291da197049428ad11060e156c93c198fab0b8816700627cd47039f108b09`.
Seven gates, full fresh replay, and seven immediate provenance hashes pass.
Four focused tests cover radial integrals, reduced coefficients, an
independent Lie derivative and the zero-momentum integral.

Maximum coefficient angular refinement:5.86631e-14.
Maximum outer constraint residual normalized to coefficient norm:9.81437e-14.
Maximum reduced sigma relative discrepancy:1.70530e-13.
Largest deeper-sample remainder relative norm:1.19416e-9.
Omitting the initial tensor fails the transverse outer constraint as planned.

The actual compact source is retained through its Fourier weights, including
both reflected supports. Examples at wall=.04,ell=.08:

| P | Jhat, real part | Source-weighted sigma, real part |
| --- | --- | --- |
| (1,0) | .05209691029077358 | -.4889075055425466 |
| (0,1) | -.014915663419894165 | .13997720316677117 |

Imaginary parts are roundoff-sized for these symmetric source samples.
These four Fourier checks are not a complete inverse-source reconstruction.

Infrared report `data/derived/holographic-bulk-heat-outer-ir-v1/report.json`:
SHA256 `53918185ed91e195ebd1115250536e5698b13500f05f38353f468ea7fad2b4e8`.
Four gates, full fresh replay and eight immediate provenance hashes pass.
Three focused tests verify the stable subtraction, elliptic angular
integrals and rejection of zero momentum in the slope routine.

At p=.0003,wall=.04,ell=.08, the two numerical slopes are
1.3085740954816227 and3.926013111020876. Their relative prediction errors
are2.83202e-5 and1.02404e-4; errors decrease along the full declared sequence.
Across all three regulator choices the largest finest relative error is
1.90687e-4. Moderate-momentum direct/stable crosschecks also pass.
Adaptive quadrature estimates are retained but are not certified bounds.

Seven new focused tests pass; the full project suite was not rerun.
Historical failed reports remain unchanged. All production and replay
processes are terminal. System python3 was used throughout.

## Review and limits

Internal reviewer Hilbert independently confirmed the canonical radial
coefficient reduction, outer constraints, PBH signs and continuous p=0
limit. The review emphasized the distinction between fixed-p decay and
the inverse transform over a compact source. Its separate infrared-slope
review also completed: both unfitted coefficients, elliptic/circular
subtraction and o(p) regulator corrections were independently confirmed.
The reviewer did not inspect the new code or rerun numerical production.
No external validation is claimed. Reviewer completed and closed.

This calculation selects the nonzero-momentum boundary constraint tensor
in the stated decaying class; it does not impose or prove the physical
global metric regularity condition. The outer homogeneous term has a
vacuum coordinate representation, not a demonstrated globally proper
gauge transformation. The finite-wall/heat state is not silently replaced
by the asymptotic source preparation.

## Next decisive work

1. Control the inverse Fourier transform, especially |P| of order1/z,
   using the derived nonanalytic coefficients and bounds on their remainders.
   Test the actual compact preparation, not only individual plane waves.
2. Track the coordinate vector and metric in charts covering the remaining
   ends, with permitted gauge falloff and boundary charges explicit.
   Determine an admissible regular representative or document the obstruction.
3. Use that selected metric family in the common-regulator weak comparison
   with arbitrary Dirichlet normal jets and matched scalar contact terms.
   Do not substitute an interior limit before its boundary-layer moments
   are controlled. Then return to the physical mixed modular/QES observable
   and the unchanged complete same-order state/entropy ledger.
