# Actual-State Radial Quantum Ward Check

## Result and scope

For the declared geodesic normal-operator extension, compact radial weight
epsilon=.04, R=.4, heat width .16, and minimal scalar mass squared -.75,
the actual double-trace preparation contraction cancels the connected
scalar-stress divergence in the spatially integrated radial projection.
Both reflected source caps are included. This is a linear-in-lambda check,
not a full order-G entropy result, pointwise conservation proof, or novelty
claim. The physical regulator/reference prescription is still conditional.

The calculation directly finite-differences the stress computed from the
Dirichlet cross-propagator. It does not define that divergence by the
expected cancellation. The preparation divergence uses the previously
derived operator vertex, now Wick-contracted with the actual source.

At radial order36, source16, spatial size769, transverse order64:

| z | Scalar divergence (step5e-6) | Preparation divergence |
|---|---:|---:|
| .03 | .0001810513219007 | -.0001810513250829 |
| .08 | .0017245192601753 | -.0017245192550558 |
| .16 | -.0004709312839552 | .0004709313022772 |
| .28 | -.0010017169270392 | .0010017169338573 |

Maximum relative imbalance across both radial orders24/36 and both finite
difference steps1e-5/5e-6 is1.55547e-7. At the smaller step it is3.89058e-8.
Residual reduction is consistent with the central difference's quadratic
step error. Radial quadrature refinement changes the components only at
floating-point scale. Omitting the preparation contribution leaves unit
relative imbalance under this normalization; this is an algebraic omission
control, not a separately executed negative-control simulation.

## Amplitude refinement

Each refinement changes one resolution from the radial36 baseline.
The maximum relative change among Tzz,Txx+Tyy,Ar and all four depths is:

| Refinement | Maximum change |
|---|---:|
| Source16 to24 | 1.28999e-4 |
| Spatial769 to1537 | 4.53816e-8 |
| Transverse64 to96 | 2.97375e-14 |

All pass the1e-3 refinement threshold; all also retain radial cancellation.
These are componentwise checks at four depths, not uniform error bounds.
No box-size limit, regulator limit or full tensor conservation was tested.

Seven focused tests pass: two propagator tests plus five prior interior
transport/vertex tests. The propagator tests check its inhomogeneous radial
equation and recovery of the compact normal covariance by resmearing.
No assertion is made that the entire historical test suite passes; its
previously recorded cross-domain failure remains unresolved as a global test.

## Reproduction and provenance

Run with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1:

    python3 scripts/holographic_bulk_regulated_quantum_ward_run.py
    python3 scripts/holographic_bulk_regulated_quantum_ward_refine.py
    python3 -m pytest -q tests/test_holographic_bulk_regulated_quantum_ward.py tests/test_holographic_bulk_interior_normal_transport.py tests/test_holographic_bulk_interior_vertex_ward.py

Drivers use exclusive output-directory creation and checkpoint each case.
They intentionally refuse to overwrite existing evidence. To replay, use
a separate workspace with the output directories absent; preserve originals.
Baseline uses two computational workers; refinement uses three. These are
parallel calculations, not independent reviewers.

Baseline report: data/derived/holographic-bulk-regulated-quantum-ward-v1/report.json
SHA256 b8903c21fd35f46309da483b6328247cf5d532c26172e63dc798de790646ad33.
Refinement: data/derived/holographic-bulk-regulated-quantum-ward-refinement-v1/report.json
SHA256 50890491e1102f7df640337ecd7dab5c5a23f140874cb80ba80164a3d507677c.
Input hashes are embedded; no full independent replay or external review.

## Next required work

Compute spatially resolved or nonzero-transfer quantum stress and all
preparation vertex components, including tangential Ward identities and
radial tails. The integrated radial equation loses tangential transport
information and cannot certify the full source for the gravitational inverse.
Then qualify the regular bulk domain and apply physical trace plus TT
reconstruction once, without treating boundary response as extra forcing.
State mapping, selected modular surface contribution, matter correction,
counterterms and full unfitted entropy comparison remain required.

Previous status-only turn: no research progress. This turn: progress through
actual quantum contractions, refinement evidence and durable reports.
All owned commands are terminal. Full goal remains ACTIVE.
