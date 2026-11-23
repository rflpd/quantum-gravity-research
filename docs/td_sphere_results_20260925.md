# Extended-Sphere Forward-Model Check

## Result

At the fixed proposal geometry and DIAGNOSTIC sigma=1mm:

| Phase computation | Total radians |
|---|---:|
|Uniform spheres, analytically integrated angular kernel|.6740775001002273|
|Independent radial/angular volume quadrature|.6740775001002327|
|Gaussian point-source shortcut|.6744195501139670|
|Unsmoothed Newtonian baseline|.6744195501722342|

The point-source shortcut exceeds the extended-sphere phase by
.00034205001373977rad (.342050milliradians). Independent full-volume and shell
integrations differ by5.4e-15rad. This is a deterministic model comparison,
not an experimental phase residual or a demonstrated observable signal.
No assumption was made that sigma=1mm survives existing gravity tests.

The physical reason for the difference is that the source has material much
closer to the nearby arm than its center. The Newtonian shell theorem does not
generally carry over to a Gaussian-modified inverse-distance kernel. A point
source can therefore hide a finite-size modification. This is standard forward
modeling, not novel physics.

## Derivation And Verification

The normalized spherical volume convolution is reduced to one radial integral
using an antiderivative of erf(s/(2sigma)). The independent implementation
retains both radial and polar integration with64/128Gauss-Legendre nodes.
Five frozen dimensionless fixtures cover center, interior, exterior and broader
smoothing, with relative agreement<=5.51e-15. Four small-smoothing fixtures
approach the Newtonian interior/exterior potential within the specified1e-8
absolute tolerance. This limit check does not resolve the tiny nonzero finite-
sigma correction there or prove accuracy for arbitrary untested scale ratios.

Six focused TD tests pass, including previous spectral-kernel tests. Source
receipts, code, protocol and tests were hashed and checked after execution.
Artifacts: data/derived/td-sphere-kernel-v1/{design.json,checks.json}.
Derivation and frozen choices: docs/td_sphere_protocol_20260925.md.
No broad suite rerun, downloads, solver, fitting or active jobs.

## Scope And Next Gate

Assumptions: uniform spheres, rounded radii6.3/7.9mm and masses20/40g,
fixed centers and midpoint, narrow probe branches, symmetric linear ramps,
no three-dimensional trajectory or density imperfections. The two rounded
mass/radius pairs need not imply identical density. Both masses and probe use
the same explicitly declared Gaussian smoothing convention.

The original-model linked phase/decoherence calculation now has a checked
extended-source phase implementation. It is still not an experimental test.
Before selecting further sigma values or studying identifiability, audit the
published inverse-square-law constraints relevant to this SAME smoothing
kernel. Do not copy a Yukawa range bound without mapping the force laws and
source geometry, and do not use2017constraints as current. Next bounded batch:
identify a source-pinned short-range constraint and determine whether its
published likelihood/response supports a defensible Gaussian-kernel mapping.
Stop a mapping that requires unavailable apparatus information instead of
claiming exclusion. No scan or new physics discovery this batch.
