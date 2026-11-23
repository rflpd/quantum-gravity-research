# Radial contact shape: completed checkpoint

Calculation completed October12; checkpoint reconciled October13 after
the user resumed the goal. See the frozen protocol, script and
[argument](holographic_bulk_radial_shape_argument_20261012.md).

The declared Euclidean-normal smear requires a curvature contact H*m1
in addition to c_delta. Exact sphere controls show the two tested
profiles converge to the same DN finite part only after this correction.
At R=1, flat-only subtraction instead gives -1.5 and -1.75, rather than -1.
Do not subtract a second H/2: that contribution is already in DN.

All six numerical gates passed, with fresh full replay before pause.
Three focused tests pass again October13; all ten immediate provenance
hashes match. The report SHA256 is
`c8ff29f6c8dfaf064ca9e418aacbb92641e5d719ab3d349250367101b070bda6`.
Worst finest sphere errors: exact subtraction .00497976918312;
first-shape subtraction .00638309634417; curvature coefficient .00187110288137.

For the actual source, omitting only the curvature contact produces these
spurious logZ shape derivatives at p=1 and zeta=.04:

| Heat length | Exponential smear | Gamma2 smear |
| --- | --- | --- |
| .16 | -.00714789630488 | -.0107218444573 |
| .08 | -.0287336820929 | -.0431005231394 |
| .04 | -.115072956867 | -.172609435300 |

Source and position refinements are below 4.83e-10 and 1.87e-9;
profile quadrature changes are at roundoff. Uniform heat derivative
control error is below 1.71e-9. These are numerical comparisons, not
certified error bounds. The nonuniform heat trace has no independent
finite-shape derivative check in this report. Contact cancellation is
algebraic, not an independent Ward identity. Sphere controls test the
local mechanism, not the actual AdS hemisphere spectrum.

Reviewer Bacon found no blocking implementation issue and recommended
moving to removed-regulator linear boundary-data selection, not expanding
this into a prerequisite full nonlinear finite-wall renormalization.
The full stress tensor, state dictionary, homogeneous modes and selected
modular/QES contribution remain open. No new physics or full entropy result.
Historical failing reports and full-suite failure remain preserved.

Replay: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/holographic_bulk_radial_shape.py --verify`
