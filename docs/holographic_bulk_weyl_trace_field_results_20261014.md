# Trace Field and Refinement Results

## Full discrete field

Saved `data/derived/holographic-bulk-weyl-trace-field-v1/fields.npz`
contains coordinates, heat/covariance/reference Weyl densities and two
trace alternatives on257x257 grid, length10, source12, heat-time16,
ell=.16, exponential radial comparator epsilon=.005. Both caps are
included by reflection, not by doubling the ket field.

Report SHA256:
`b04b8323b9f4158991b66f01d631449e961f18ab94560f5bb0018dd112da1ce9`.
Field SHA256:
`e5be276b51d0cbae87236272cadbd979ac739766b5b47c6af99a279e7ede0e29`.
Five inputs are hashed. Frozen inputs remain unchanged.

Pairing the full field against the prior Gaussian reproduces direct heat,
covariance, reference and W1 to relative6.662e-16 or better. This validates
the adjoint representation, NOT continuum convergence or reference selection.
Gaussian identity-trace pairing=.10559079922501617; Weyl W1 is TWICE
this, according to delta W=int B_ij delta g_ij. Derivation and stress
normalization are in `holographic_bulk_weyl_trace_field_argument_20261014.md`.

The artifact verifier independently checks input hashes, NPZ hash,
dimensions, finite values, reflected-cap symmetry, saved pairings and
trace algebra. It is explicitly not a full numerical recomputation.

## Three refinement comparisons

Report: `data/derived/holographic-bulk-two-dimensional-refinement-v1/report.json`.
Baseline source12,size257,length10,time16. Componentwise maximum relative
changes across heat/covariance/reference and both W1 alternatives:

| Variation | Max change | Identity W1 |
| --- | --- | --- |
| source16 | 1.86674e-5 | .2111776718246054 |
| time24 | 4.44089e-16 | .21118159845003254 |
| length15,size385 | 7.40792e-5 | .2111726202819491 |

All three1e-3 gates pass. The largest box change occurs in covariance,
not the combined W1. This is compatible with the review warning about
nonlocal periodic images. Spatial193->257 previously changed W1 by6.56e-4.
These probe comparisons are NOT a certified error bound for every mode
or point of the saved trace field. Cap resolution and high-frequency
aliasing still require care when reconstructing the full tensor.

Three independent process workers, each single-thread BLAS/OMP, ran the
refinements. Initial session81068 completed computation but failed JSON
serialization on a NumPy gate boolean before writing its report. Corrected
gate conversion to native bool, added per-case checkpoint files and a
serialization regression test, then reran via3695 to successful exit.
No scientific threshold changed. This was a real reporting failure;
initial computed cases were lost and recomputed. The new checkpoints
preserve completed cases but the runner does not implement resume loading.

## Tests and review

Twelve focused tests pass: two adjoint-field tests, two heat tests,
three source-density tests, four boundary-reconstruction tests and one
report serialization/checkpoint regression. Production trace session48218
and tests61544,36988 terminated successfully. No jobs remain live.

Internal reviewer Hubble confirmed full-field factors, heat adjoint,
covariance-kernel equivalence, reflection indexing, stress convention and
the analytic-versus-discrete reference Laplacian distinction. They also
checked the fixed-flat W_J,W_chi formulas recorded in the argument. This
does not validate a complete diffeomorphism-covariant regulator/embedding
prescription or establish a physical subtraction scheme. Reviewer closed.

Reproduction (BLAS/OMP threads1):

    python3 scripts/holographic_bulk_weyl_trace_field_verify.py
    python3 -m pytest -q tests/test_holographic_bulk_weyl_trace_field.py tests/test_holographic_bulk_two_dimensional_probe.py tests/test_holographic_bulk_source_density.py tests/test_holographic_bulk_boundary_reconstruction.py tests/test_holographic_bulk_refinement_reporting.py

Production drivers refuse to overwrite artifacts. Their source and config
are preserved for fresh-path recomputation; no full replay is claimed.

## Next physical gate

We now have a discrete trace FIELD, not only Gaussian pairings. Next compute
W_J,W_chi with the same regulators, include consistent reference/embedding
terms in the Ward force, and test its integrated balance and Fourier reality.
Then reconstruct nonzero-q boundary tensor with independent zero/infrared
conditions. The accepted bulk trace+TT inverse is not yet applied. Full
state mapping, modular surface and missing matter/entropy requirements
remain active; do not promote this regulated trace to an entropy result.
Previous and current turns: progress, not blocked or complete.
