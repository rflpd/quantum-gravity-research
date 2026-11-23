# Finite Scalar Boundary Prescription: Results

October9,2026. The [argument](holographic_bulk_scalar_wall_argument_20261009.md)
derives a leading source-wall prescription from the action, counterterm
and renormalized momentum. A mixed-boundary Green calculation reproduces
the source Wick tangent's sign and normalization. This advances scalar
boundary data, not the full gravitational variation or entropy result.

## Evidence

[Report](../data/derived/holographic-bulk-scalar-wall-v1/report.json)
SHA256 `764cf0ca4d8e5e12af231a0b60881044355abfdc49c2d41210cea99f7277c296`.
Six gates and a full fresh replay pass. Eleven symbolic identities cover
the action density, momentum kernel, Legendre variation, Robin condition
and fixed-wall normal variation.

| Check | Result |
| --- | --- |
| Fourier boundary derivative vs Wick | max relative6.41346e-8 |
| Angular multiplier vs BesselJ0 | max absolute1.132e-16 |
| Actual-source joint quadrature refinement | max relative8.946e-14 |
| Wall=.01 covariance difference, pair1 | relative.00860961 |
| Wall=.01 covariance difference, pair2 | relative.00806167 |

At wall=.01 the actual covariance derivatives are -.0003757189032510894
and -.00036141346351647736; zero-wall references are -.0003725117232851783
and -.0003585231663596486. Deviations decrease approximately linearly
with cutoff. They are not integration errors or uniform boundary bounds.
Both source quadrature orders change together, as declared; no separate
axis bound is claimed.

A single-insertion stress trace is -.0103791,-.00486263,-.00235312 at
walls .04,.02,.01, and roundoff at zero. It confirms finite-wall stress
is not TT, but is not an actual-source integrated trace or entropy term.

Five new plus11 point-split dependency tests pass. Full suite not rerun;
prior coarse Ward and other saved failures remain. The
[protocol](holographic_bulk_scalar_wall_protocol_20261009.md) predates
production. No earlier production/report was modified.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_scalar_wall.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p test_holographic_bulk_scalar_wall.py
```

## Review and Decision

Internal reviewer01a11ffe-0aa7-7532-a786-1b53174804fe independently
derived the action, counterterm, finite-split boundary variation and Wick
factors. It inspected the implementation, ran five passing tests and
checked saved arithmetic and provenance. It emphasized that a finite
Dirichlet wall defines a different reference covariance/vacuum. Only
its fixed-interior removal is tested here, not harmlessness for all
observables. The induced-versus-flat measure conversion is explicit in
the argument. AI review is not external expert validation.

Known input-validation limitation: wall_kernel does not explicitly reject
NaN zeta. All frozen inputs are finite and satisfy z>zeta>=0. This gap
does not invalidate these rows; do not treat this script as a hardened
general-purpose boundary solver. Frozen code/report remain unchanged.

Use the explicit momentum/Legendre prescription perturbatively. Its
on-condition momentum-metric term cancels, not the entire boundary
variation. Preserve reference/composite counterterms and the canonical
minimal stress. No unique physical scheme or finite-coupling UV stability
is claimed. NEXT complete metric boundary/gauge data and prove convergence
of the physical difference before applying uniqueness. Actual QES contours,
interacting state map, matter/reference ledger and unfitted full entropy
sum remain required. The full goal stays ACTIVE.
Reviewer closed; all parent calculations and the full replay are terminal.
