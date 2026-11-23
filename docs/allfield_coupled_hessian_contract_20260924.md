# Full local coupled curvature Hessian contract

Compute all561 symmetric entries in the33-coordinate quotient, at its zero
perturbation point, r2,theta1,eta.5,mu1000,chi_h1,e.3,t_proper=.7,u12,60digits.
Metric coordinates have their existing normalization; electromagnetic quotient
coordinates are kernel-normalized (canonical coordinates divided by e/mu^2
when constructing the input). Retain the complete curvature/gradient kernel
and sqrt(g). Do not skip predicted zeros or substitute a weak-field matrix.

Three fixed dense ORIGINAL52-slot directions, including s and unused G slots,
test Hessian contractions after applying Q. Direction rule is encoded in
probe(k),k0..2; p0,r and p1,t are set explicitly to ensure nonzero Pfaffian.
Compare with the independent full-matrix nonzero stencil S(2h)-S(h) over3h^2,
h1e-4/5e-5,u12/20. No singular-matrix evaluation. Also differentiate the
published raw SI weak bracket along each direction, including metric changes,
and compare with the full projected kernel at gauge-field scale .001 divided
by .001^2. That weak control is off-shell at fixed curvature, not another RN
solution. No changes to existing frozen files or fixtures.

Relative contraction errors normalize by max(abs(H contraction),abs(matrix
probe),abs(weak reference),1e-60), never1. Require matrix comparison, h change,
u change<1e-5; weak agreement<1e-4 relative to abs(weak reference),floor1e-60.
Global relative imaginary Hessian norm<1e-30. Omitting the metric/EM mixed
block must affect at least one probe>1e-4 in the same normalization.
These are directional numerical checks, not independent entrywise proof of
all561 values. The matrix's mirrored symmetry is not an independent test.

576 total tasks,32 single-native-thread workers,4MiB derived budget,100GiB
reserve. Flush every result to checkpoint; freeze hashes, refuse overwrite.
No parameter/angular/t grid, downloads or installations. Retain any failure
without changing the thresholds after observing it.

The33 variables remain local jets, not independent global fields. Full
Hessian reconstruction uses Q and unit factors; spacetime derivatives require
the original compatibility relations. No physical loop normalization,
background shift, diffeomorphism reduction, continuation or flux is supplied.
Production NO-GO and full research objective remain unchanged.
