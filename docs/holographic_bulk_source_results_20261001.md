# Smooth source qualification for the bulk reconstruction

October 1, 2026. Progress toward the active bulk reconstruction goal.
This batch constructs and checks a physical leading free-field source
tangent, not just an arbitrary finite matrix. The full interval dictionary,
order-G bulk entropy and selected graviton diagram remain unfinished.

## What changed

The source-to-pair map is now explicit for the fixed real AdS3 scalar,
Delta=3/2, unit boundary O and T2=:O^2:/sqrt(2). Bulk Klein-Gordon modes
and the boundary cylinder correlator independently fix the same relative
normalizations and phases. A smooth source separated from the preparation
slice produces a normalizable leading two-particle ket. Its complete norm
includes all angular and radial pairs at each energy shell.

The allowed local source imposes a constraint: after stripping the external
mode coefficients, pairs with the same total energy and angular momentum
have the same source moment. A generic quadratic matrix need not satisfy
this. This is a necessary global-source condition, not a no-go theorem for
the desired reduced tangent, whose purification is not unique.

## Independent normalization checks

| Source | Leading ket norm through shell 32 | Boundary versus mode relative difference |
| --- | ---: | ---: |
| Original smooth noncompact cylinder profile | 8.6545532798183108144e-6 | 9.43e-13 |
| Compact profile, temporal length 2 | 1.7952953881568917088e-6 | 1.23e-14 |

The norms are for the DERIVATIVE of the ket with respect to source
amplitude at zero; they are not entropy coefficients. The profiles are
different physical preparations. No coefficient or normalization was fitted.

Both series have a proven positive omitted-norm bound after shell 32 of
9.21e-29 or less using the conservative analytic majorant. That is a
truncation bound evaluated with high-precision arithmetic, not an outward-
rounded enclosure for all numerical errors. The compact source's finite
integration domain has no omitted temporal tail. Its last quadrature-grid
change is 1.45e-14 relative. For the original source, the separate omitted
boundary-integration domain is bounded by 8.54e-20; its last grid change
is 6.23e-10. Quadrature convergence is diagnostic, not a rigorous enclosure.

The Bessel source moments agree with independent positive quadrature, and
the angularly averaged boundary kernel agrees with direct angular
integration, at the frozen high-precision tolerances. Five bulk modes pass
the radial Klein-Gordon equation, norm and boundary-limit checks. Ordered
and normalized unordered Fock sums agree; omitting the identical-particle
factor fails. Source-map equal-energy constraints and a deliberately
incorrect conformal weight also have explicit controls.

## Coordinate issue found and addressed

The first source is smooth on the noncompact cylinder but only C2, not C3,
at the point added by conformal compactification. Its finite-norm result
remains valid. The paper explicitly requires smooth turnoff at the cut;
this issue is not by itself a proof that the first profile is disallowed.
It does prevent calling the transformed source globally smooth without
further analysis of the diagram's limits.

The [separately frozen compact-source protocol](holographic_bulk_source_compact_protocol_20261001.md)
removes that issue. Its support is an annulus strictly away from both the
compactification point and the preparation circle. The Cayley map
w=-i(1+z)/(1-z) takes it to a smooth compact source in the lower half-plane.
Its support stays at least tanh(1/4)=0.2449186624 from the preparation line.
The positive half-line corresponds to the cylinder semicircle 0<phi<pi.
This qualifies the paper's source PREPARATION CLASS, not the old primary
state or affine mixture and not the old small-interval observable.

The unit-composite source transforms as J_plane=Omega J_cylinder. The
paper writes the unnormalized composite :OO:, so using its operator
convention requires J_paper=J_plane/sqrt(2). Equivalently rescale its
boundary legs, but never do both. The independent source/diagram review
checks this map and normalization; it does not claim to rerun the source
norm computations.

## Diagram audit and current gate

The [independent source and diagram review](holographic_bulk_diagram_source_review_20261001.md)
identifies the selected Figure 4(a) precisely: one Euclidean and one
Lorentzian graviton-exchange vertex. It records the Schwinger-Keldysh
contours, symplectic pole, horizon distributions, surface charge and
remaining same-order matter term. The paper's S^(2) is a second derivative,
not the quadratic coefficient; a factor 1/2 is required for the latter.

Several printed convention/sign transitions need rederivation before
numerical use. They are reproducibility questions, not a declaration that
the paper's conclusion is false. In particular, use the canonical action
to fix the metric vertex and graviton normalization, retain the one-sided
horizon prescription, and do not drop the stress term whose cancellation
is deferred to other matter diagrams. AdS3 has no local propagating
graviton modes but does have boundary degrees of freedom and matter
constraints; neither a zero polarization sum nor an unmodified
higher-dimensional polarization sum is a valid implementation.

GO for reproducing the selected diagram in the compact pure source family,
starting with canonical separated stress/metric legs and boundary conditions.
This is not approval to transplant it into the affine mixture or to call a
partial diagram the full generalized entropy. A common regulator,
counterterm prescription and gravitational-entropy treatment are still
required for the full sum.

## Separated metric response

A further analytic check found a useful simplification at Delta=3/2.
For a separated Poincare boundary insertion b, write
u=z/(z^2+|x-b|^2), f=u^3 and H_ab=(nabla_a nabla_b-g_ab)f.
The canonically normalized stress leg for Q=:OO: is
K_ab=3 H_ab/(16pi). H is transverse and traceless and satisfies
Box H=-3H. With E^(1)(h)=-(Box+2)h/2, the local particular metric
response is therefore h_part=3G H. Divide by sqrt(2) for the unit T2.

The independent review verifies these tensor identities and gives a
second derivation from pure-gauge and conformal metric variations. This
is a separated-point PARTICULAR solution, not the complete mixed Green
function. Homogeneous terms, boundary contacts, residual gauge and causal
gluing have not been fixed. On the Euclidean source support, smearing f
produces pi J/(2z)+O(z), so pointwise falloff away from the insertion
cannot justify ignoring the source-dependent boundary terms.

This offers a concrete next route to the metric leg instead of requiring
a nonexistent local AdS3 graviton-polarization sum. It does not yet
reproduce the selected diagram, its horizon distribution or its surface
charge. The independent analytic addendum is separate from the source
numerical report and is not claimed as a report-verified tensor solver.

## Reproduction

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_source.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_source.py' -v
```

The exclusive-create report is
`data/derived/holographic-bulk-source-v1/report.json`. It pins the code,
original protocol, argument, additional compact-source protocol and the
existing primary-source receipts. The original source tests were executed
before the compact addendum; neither was retrospectively replaced. All
17 numerical/symbolic gates pass and replay passes. The 14 focused tests
pass. The initial 11-test run is overlapping, not an additional 11 tests.
The full regression runs pass 268 holographic, 67 entropy and 10 citation
tests: **345 distinct tests**, including the focused 14. Full holographic
runtime was 99.830 seconds. All parent command sessions are terminal.
The report SHA256 is
`b2ee877eb19d9bfa788a18debe754609cc1ff4ffbd8ee3f0f6871e2866973c44`.
All 11 actual local links in the five source/review documents resolve.
The finalized independent source/diagram review, including its particular-
metric and nontrivial-region addenda, has SHA256
`6e400aca8b0e0252d9ac24bc280302cad150df88062885e114df0260270d2489`.
It is separate from the frozen numerical report. The reviewer completed
its work and was closed. No live command or review session remains.

The leading ket's finite norm and the compact plane-source smoothness are
qualified. Reduced-tangent matching, physical order-G matching, selected
diagram reproduction, full interacting source construction, certified
floating-point enclosure and new-physics flags remain FALSE.

## Remaining requirements

The state dictionary has advanced to an explicit smooth source and its
leading global ket, but its interval reduction is not yet matched to the
affine target. The full renormalized same-order ledger is still incomplete.
No graviton diagram or missing matter diagram has been evaluated. The
independent review provides the next reproduction setup rather than a
substitute for those calculations. All these gaps keep the goal ACTIVE.

The next calculation should implement and independently check the canonical
particular metric response, then address its boundary/causal completion
before the symplectic and horizon comparison. Use a nontrivial interval
for the surface-displacement test: the same angularly uniform compact
source with cylinder interval |phi|<pi/4 is a better diagnostic than the
semicircle, whose symmetry can protect its normal displacement. The source
norms do not depend on this region choice. Record the new region explicitly;
do not infer that every Hollands-Wald boundary charge vanishes in the
semicircle case merely from the displacement symmetry.
