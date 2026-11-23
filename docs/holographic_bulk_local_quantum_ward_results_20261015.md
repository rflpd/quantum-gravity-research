# Local Quantum Stress Conservation Check

## Evidence

The actual-source calculation now computes all six scalar stress components
on a two-dimensional torus and tests all three divergence components.
It uses both caps, source order8, length10, compact epsilon.04,R.4 and
minimal mass squared-.75. Preparation divergence is predicted from the
previously derived vertex and actual Wick-contracted Ar,Ax,Ay, not from
the measured scalar-stress divergence. The radial tails defining K itself
have NOT been numerically reconstructed for this state.

The maximum normalized pointwise residual over all components, three
depths and two radial finite-difference steps is:

| Spatial grid | Maximum relative residual |
|---|---:|
| 129 squared | 5.41816e-4 |
| 257 squared | 1.54424e-4 |

The fine-grid residual satisfies the protocol's1e-3 gate. At the smaller
radial step, component residuals (z,x,y) are:

| Depth | z | x | y |
|---|---:|---:|---:|
| .03 | 2.44156e-5 | 1.20841e-5 | 4.81198e-5 |
| .16 | 6.98275e-5 | 1.45028e-5 | 1.37596e-4 |
| .28 | 4.92374e-5 | 1.40655e-5 | 1.54424e-4 |

Normalization is per component using the larger maximum of bulk and
preparation divergence, avoiding division by local symmetry zeros.

## Important unresolved numerical issue

Halving the radial differentiation step barely changes these residuals.
The largest residual improves by about3.5 times with spatial refinement,
but the z component at depth.03 worsens from2.25992e-5 to2.44156e-5.
Passing the threshold does NOT establish convergence of every component.
Products of band-limited fields can alias when differentiated on the same
grid; sharp cap transitions are another resolution concern. These are
plausible causes to test, not an established diagnosis. No source-order,
box-size or regulator-limit claim follows. Source order8 is intentionally
fixed for an identity check, not promoted to a physical amplitude result.

Next: explicitly de-alias the quadratic stress derivatives, preserving
the input field modes, and compare against this frozen calculation. Then
reconstruct the actual preparation tail tensor and check its divergence.
Qualify the regular bulk domain before applying trace+TT gravity. Do not
substitute more unqualified Ward probes for the required gravity solve.

## Tests and provenance

Eight focused tests pass across the local, integrated-radial and interior
transport/vertex modules. The new test compares the covariant divergence
routine against the off-shell scalar identity for an analytic spatially
varying field; all three components are nontrivial. It independently checks
the AdS connection factors used in the production stress divergence.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_local_quantum_ward_run.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m pytest -q tests/test_holographic_bulk_local_quantum_ward.py tests/test_holographic_bulk_regulated_quantum_ward.py tests/test_holographic_bulk_interior_normal_transport.py tests/test_holographic_bulk_interior_vertex_ward.py

Driver refuses existing output directories; replay in a separate workspace
with this output directory absent. Cases are checkpointed separately.
No full replay or independent review has been performed. Historical
cross-domain test failure is not erased by these focused passes.

Report data/derived/holographic-bulk-local-quantum-ward-v1/report.json
SHA256 079e39d4d07dcd5e506a1b54c86f82ed69e1076f2e52eae8159455ff77473581.
Six production input hashes embedded. Supplement test SHA256
9ff26aca0a9b1cf647b88a713c1b6f12ba8a99c706fdf078ef5461fbadd410ae.
Protocol SHA256
fd786a5ed7054ee0aed0e696e1ac47bff82758df7b194e31e6b442276c9e9393.

This is finite-grid conservation evidence in the declared regulated state,
not a new physical prediction or completed entropy reconstruction.
Previous/current goal turns: progress. All owned jobs terminal. Full goal
ACTIVE; state mapping, modular surface term, matter, counterterms and
unfitted complete order-G comparison remain required.
