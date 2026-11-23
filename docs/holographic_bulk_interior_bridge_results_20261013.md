# Interior bridge and boundary mismatch: results

Previous goal turn: verified progress on the finite-wall homogeneous
gauge quotient. This turn links the regulator-removed interior radial
tail to the canonical particular metric, and measures the boundary
change that prevents silently identifying their physical states.
The full goal remains ACTIVE.

## Result

The explicit eta integral vector in the prior plan is now derived and
tested. It maps C*F*g to the decaying radial tail; the map from h_part is
eta+(C/2)grad F. All normal components cancel, and the tangential field
and its first radial derivative agree with independently integrated
canonical stress tails. A dominated-convergence argument establishes
C^k convergence on interior compact sets, not at moving boundaries.

The map is NOT boundary-preserving: its leading compact metric is nonzero
even in the source-free preparation gap. This is a concrete boundary
obstruction, not a precision failure. The required cutoff/current and
surface-displacement terms remain part of the calculation.

## Saved evidence

Report `data/derived/holographic-bulk-interior-bridge-v1/report.json`:
SHA256 `7bdccd18aba0931e8d13a7a190a9fdb701447775979ffa3048ec1c4f84e4f215`.
Seven gates, full fresh replay and seven immediate provenance hashes pass.
Eighteen independent regulator samples used12 worker processes, BLAS1.
All parent production, supplementary-test and replay sessions are terminal.

At the two actual-source points, joint metric/first-derivative discrepancies
between the stress and scalar-gauge routes are1.53549e-14 and1.44307e-14.
Omitting the gauge map gives relative discrepancies1.10558 and1.30152.
Separate source, radial and heat refinements are at most2.03230e-12.
The finest independent finite-difference derivative error is1.54752e-7.

Regulator effects are larger than quadrature error: at wall=ell=.01,
the joint-path differences from the zero-regulator reference are .0243283
and .0191146. All declared heat, wall and joint sequences decrease.
These data do not claim1e-14 physical accuracy of a finite-regulator model.

At source-free (x,y)=(.2,0), the boundary compact metric is approximately

    [[-.014552959901897375, 0],
     [0, .010326407201819194]].

Its trace is negative and nonzero. At z=.005 the computed field is within
9.40029e-5 relative to this target; the errors decrease with z. Independent
stress moments at three boundary-gap points match both this boundary value
and the predicted limit of R'/z. They do not extend ordinary inverse-power
source kernels across their singular source support.

Four production-focused tests and two supplemental tests pass. The latter
check direct boundary stress moments and the formal compensated source
jets. The full project suite was not rerun; historical failures remain.

## Review and next calculation

Reviewer Banach independently confirmed the interior identity, boundary
coefficients and compact-interior convergence proof. A follow-up review
confirmed finite-part Fourier coefficients for a compensating boundary
vector and its locally normalizable difference from h_part. The review
did not rerun production or establish the common weak collar functional.
This is internal AI review, not external validation. Reviewer closed.

The tested argument is in `holographic_bulk_interior_bridge_argument_20261013.md`.
Follow `holographic_bulk_boundary_completion_next_20261013.md`: separate
the regulated local divergent vector and redistribute it to a shrinking
wall collar using a boundary-vanishing gauge difference, while keeping the
EXACT regulated remainder and full normal transition components. Then
calculate, rather than discard, the collar's boundary-sensitive weak limit.
The compensating coefficients are analytically reviewed; their independent
numerical finite-part test and full physical contact/charge calculation
remain future work. Actual modular/QES and the complete entropy sum remain open.
