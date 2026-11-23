# Local Stress Aliasing Resolved

## Controlled change

Preserved the original local stress calculation and reports. Changed ONLY
the spatial derivative of quadratic scalar stress: differentiate the field
legs spectrally before multiplication. Radial derivatives remain measured
by finite differences of stress, step5e-6. State/source, normal regulator,
metric convention, mass, heat/cap filters and source sampling are unchanged.
No desired conservation identity or scalar equation generates the measured
stress divergence. No entropy coefficient has been fitted or adjusted.

At source8, box10, epsilon.04,R.4, all three components at all three depths
pass the preregistered-in-code1e-6 gate on both grids:

| Grid | Max original residual | Max corrected residual |
|---|---:|---:|
| 129 squared | 5.41820e-4 | 1.72607e-8 |
| 257 squared | 1.54424e-4 | 1.72432e-8 |

Both columns use the same component scales from the corrected comparison;
the original column therefore differs slightly in normalization from the
previous report. The stress and preparation densities themselves did not
change. Results support product aliasing as the cause of the previous
local residual floor. The remaining residual is compatible with the radial
finite-difference scale seen earlier, not an independent continuum bound.

Fine-grid corrected residuals by depth, ordered(z,x,y):

    .03: (1.72431e-8, 1.85668e-9, 1.90188e-9)
    .16: (7.90702e-9, 3.54844e-9, 3.54069e-9)
    .28: (3.84918e-9, 6.08050e-9, 6.14320e-9)

## Independent numerical formulation check

One analytic off-shell field test chooses modes resolved on a15x15 grid
whose quadratic products exceed its frequency range. The leg-derivative
method agrees with direct stress differentiation on45x45 followed by exact
restriction to coarse nodes, to absolute tolerance2e-11. The same-grid
aliased derivative has error greater than1. Nine focused tests pass across
dealiased/local/radial/interior modules. This is a separate numerical
formulation check, not external review or proof of originality.

## Scope and next action

This validates conservation for the finite Fourier interpolant and
declared compact normal-operator extension at sampled depths. It does NOT
establish source-amplitude convergence, infinite domain or regulator
limits, uniqueness of renormalization, or the state dictionary.
The preparation divergence still comes from contracted A and the derived
vertex law. Numerically reconstruct the actual tail tensor K next, examine
its near-boundary/far-boundary behavior, and qualify the bulk domain.
Then apply the trace+TT inverse exactly once. Do not keep expanding local
Ward tests as a substitute for that metric calculation.

The full selected modular surface contribution, matter/counterterm ledger,
independently challenged feasibility and unfitted entropy sum remain open.
No new physical prediction, publication readiness or unification claim.

## Artifacts

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_dealiased_quantum_ward_run.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m pytest -q tests/test_holographic_bulk_dealiased_quantum_ward.py tests/test_holographic_bulk_local_quantum_ward.py tests/test_holographic_bulk_regulated_quantum_ward.py tests/test_holographic_bulk_interior_normal_transport.py tests/test_holographic_bulk_interior_vertex_ward.py

Report: data/derived/holographic-bulk-dealiased-quantum-ward-v1/report.json.
SHA256 c1686c7737caf72d50af519683ed6c214b836b29c4fb9636b120b722a83b0e89.
Protocol SHA256
643724a3fe5c1ad7cbb40d1a68f300d9c7f9e6c3b7e91cd3d02f3f9fab4c3c53.
Eight input hashes embedded; cases checkpointed independently. Exclusive
directory creation protects previous evidence; replay requires a separate
workspace with the output directory absent. No full replay or independent
review performed. The older unrelated cross-domain test failure remains.

Previous/current turns progress. All owned commands terminal. Goal ACTIVE.
