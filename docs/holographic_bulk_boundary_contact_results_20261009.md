# Metric Boundary Contact Audit: Results

October9,2026. The [argument](holographic_bulk_boundary_contact_argument_20261009.md)
computes the particular metric's cutoff response and shows why a
classical boundary substitution cannot automatically remove quantum
contacts. Full metric identification and entropy remain incomplete.

[Report](../data/derived/holographic-bulk-boundary-contact-v1/report.json)
SHA256 `340e029d63b2a9071bf14891c8f64ff1225c22d66c43e89bc664f6409cf9c82b`.
All six gates and a full fresh replay pass.

| Check | Result |
| --- | --- |
| Eight symbolic identities | exact, including action sign and radial delta |
| Nonlinear metric derivative vs linear boundary response | max relative1.74554e-8 |
| Noncommuting finite-part contact identity | max relative1.27334e-16 |
| Actual-source joint smearing refinement | max relative3.92072e-10 |
| Finest split vs zero-split smearing | relative2.46167e-4 |

The contact smearing per coupling g approaches -.0019395049561255254
for the declared smooth probes and actual preparation. It is neither an
entropy coefficient nor the contact evaluated on the physical metric
variation. Finite-split discrepancies decrease by about four under
halving; no rigorous global quadrature/error bound is inferred.

The gravitational response has a leading tracefree source divergence.
A candidate intrinsic J R term cancels that part but leaves a trace
remainder. This is not a renormalized Ward violation and not a computed
missing matter contribution. The finite-part Robin calculation retains
a boundary contact AND separately records the full Green distribution's
radial delta. Neither can be dropped without its prescribed treatment.

Four production tests, two separate postproduction local Ward tests and
five scalar-wall dependency tests pass:11 focused tests. Full suite not
rerun; earlier saved failures remain. The new local classical Ward tests
are outside frozen report provenance; their SHA256 is
`7638703471cf24747c5331a30362888aa45caf32e0094af0ff5ab177f0f3dd89`
for tests/test_holographic_bulk_boundary_local_ward.py. No prior production
or report was rewritten. The [protocol](holographic_bulk_boundary_contact_protocol_20261009.md)
and its explicit radial-contact qualification predate production.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_boundary_contact.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p test_holographic_bulk_boundary_contact.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p test_holographic_bulk_boundary_local_ward.py
```

NEXT combine the regulated metric variation and all matter/source/reference
contacts, derive its Ward balance, then control boundary removal. Do not
infer a physical counterterm by subtracting a desired entropy or match
the two different residuals by fiat. Full goal ACTIVE, with physical
metric domain, actual QES contours, interacting state map and complete
same-order unfitted sum still required.

## Internal Review

Reviewer01a11ffe-0aa7-7532-a786-1b53174804fe independently checked the
action sign, Codazzi flux, source counterterm remainder, finite-part
contact and classical local Ward identity. It inspected nonlinear metric
normals/induced traces and the actual-source bra/ket smearing. All eight
provenance entries and six gates were independently checked; all11focused
tests pass in its separate run. It emphasized the full radial delta,
the O(z) induced flux versus1/z reference components, and the classical
versus quantum distinction. This is internal review, not external
validation or a novelty audit. Reviewer closed; full replay and all
parent calculations terminal.

Follow the [common-regulator next task](holographic_bulk_quantum_boundary_next_20261009.md).
The current h_part boundary calculation and finite-wall scalar Green
calculation are different regulated systems; they cannot yet be summed
as one physical boundary stress without matching the actual metric.
