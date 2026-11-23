# Global Isolated Join Results

October4,2026. Goal ACTIVE; this is a bounded continuation checkpoint.
Read the [argument](holographic_bulk_global_argument_20261004.md),
[protocol and failures](holographic_bulk_global_protocol_20261004.md), and
[independent analytic review](holographic_bulk_global_review_20261004.md).
Machine-readable evidence: [global report](../data/derived/holographic-bulk-global-v1/report.json).

## What Changed

The actual-source isolated join is now evaluated at and after first
conformal-boundary arrival. Beyond Z=-1 the complete covariance has an
additional reflected discontinuity; the earlier algebraic-only kernel
cannot be used there. A closed exact expression replaces an inaccurate
SciPy evaluation in this newly tested region. No previous qualified
report or frozen source was rewritten.

At the boundary-crossing time, a proposed zero endpoint was wrong.
Independent review derives the nonzero angularly integrated endpoint.
Using that analytic value repairs the apparent spectral divergence.
No target coefficient was fitted. The zero-endpoint implementation is
retained and fails the same refinement test even though its trace is tiny.

## Actual Values

Observation radius rx=2.4 and Yx=.35 throughout. Covariant components
are ordered(tt,tr,tY,rr,rY,YY), with NO3G multiplier:

```text
T=arccoth(2.4)=.4436515975004514:
(-.00150417627423, -.000341848628078, -.0000378893783674,
 -.0000773821644710, -.00000802564623763, .000301453539420)

T=.6:
(-.00265083856, -.000532071441, .000127093477,
 -.000105577317, .0000248197199, -.000313060774)

T=.8:
(-.00103890894, -.000143160258, .000223948056,
 -.0000154269152, .0000324025489, -.000834198125)
```

These are coordinate/gauge components of an intermediate response, not
entropy observables or empirical signals. Displayed digits aid matching
the report; they are not certified rounding intervals. The two later
values include both direct and reflected sectors. AtT=.6 their tt
contributions are about+.000506432 and-.00315727; neither can be omitted.

The critical smooth endpoint, distinct from the integrated join, is
`(-.00317172679612,-.000666329158849,0,-.000139985117405,0,0)`.
Its source coefficient agrees under64-to96 source quadrature refinement
to4.89e-13 relative. The independent test suite also compares that
coefficient with an adaptive arbitrary-precision source integral.

## Numerical Checks

All28 report gates pass. Degree48-to64 changes in full tensor norm are
1.44e-8 atT=.6 and9.16e-8 atT=.8. Angular288-to384 changes are1.12e-9
and1.62e-9. Angular-limit12-to16 changes are4.87e-6 and6.05e-6.
All pass the unchanged1e-4 thresholds. Trace diagnostics stay below
1e-7; the worst later-time one is1.10e-8. No uniform-time bound follows.

At the exact arrival, degree24-to36 changes6.90e-12 and angular216-to288
changes2.53e-13. The analytic endpoint is essential to that convergence.
Both chart invariants and Jacobians are independently differentiated
in40-digit arithmetic; errors are below6e-39.

Fifty-digit closed-form/hypergeometric scalar comparisons, including
two derivatives, agree to5.35e-50 or better in the tested cases.
Full bitensors checked against an independently differentiated kernel
agree to1.06e-12 or better. In the difficult post-antipodal case the
new error is at most3.72e-15 while the old error reaches1.99e-5.
An additional exact series calculation confirms that apparent integer
poles cancel: the analytic remainders near x=w^2 and x=1+w^2 start
`-3/(10pi) -/+24w^2/(35pi)-8w^4/(7pi)`.

The independent COMPLEX-kernel strip calculation retains both cuts and
uses theta in[-4,4]. Its72-point finite-regulator errors relative to the
unfitted finite-part strip result are12.47%,6.85%,3.67%,1.89% at
eta=.02,.01,.005,.0025. This is approach evidence, not equality at finite
eta. Corresponding48-to72 quadrature changes are at most6.29e-5.
These checks use frozen F0 gradients and do not prove finite-cap endpoint
equivalence or the jointly sharpened two-vertex product.

Retained failures include initial degree20-to32 change.00329, ordinary
double trace4.83e-6, wrong relative-Y parity errors10%-17%, and the wrong
critical endpoint producing Jtt=.158,.238,.357 as degree increases.
Passing regression checks require these known bad branches to fail.

## Next Mathematical Test

The review derives the exact full-fold identity retaining the projector
source Q=L A, all faces and the bare-current improvement. It also
identifies a nonzero causal boundary contact and an explicit smeared
remainder R_epsilon in equation24. Its required joint weak limit is
UNPROVED. This is the next bounded milestone; it must not be replaced
by a separated Euclidean falloff argument or fitted cancellation.

Infinite modular range, surface/corner and counterterm contributions,
interacting state/matter ledger, independent feasibility and justified
unfitted total comparison remain open. Selected diagram, renormalized
entropy, full orderG, new physics and unification claims remain FALSE.

## Reproduction

Final verification:511 distinct tests pass, comprising434 holographic
(including25 new),67 entropy and10 citation tests. All28 report gates
and the complete saved-report replay pass. Both independent agents are
closed and all parent calculation/test sessions have finished.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_global.py --verify --workers 32
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_global.py'
```

Creation uses exclusive-write mode; verification recalculates numerical
evidence and checks saved metadata, source hashes and provenance.
The code uses up to32 independent numerical workers, not32 threads for
each BLAS operation. Parent report numerics and independently authored
25-test suite are distinct from the analytical review.

Report SHA256:
`73ac2bf6838046e16c1ee14496779bf40714e076b2b14a655f891f4adc0b56cc`.
Review SHA256:
`4ab34ada0f71c216a118010f8c55e27f6c2d5e7a942c5ee3b024a642d896fec8`.
