# Six analytic RN_PL derivatives checked

The frozen protocol `pulsar_sep_noise_derivative_protocol_20260925.md` was
executed without changing steps, data or the native timing model.

For the eight-element RN_PL state, write the delay in microseconds as

    d(t) = A * sum(k^(-gamma) * sin(k*f*t + phi_k), k=1..4), phi_4=0.

Derivatives use all four harmonics for f, A and gamma; the three fitted
phase derivatives use their respective harmonics. In particular the gamma
derivative contains -log(k). Convert the delay derivative to an emission
time derivative with -1/(86400*1e6), then apply the spin polynomial,
phase-zero subtraction, period factor and actual weighted centering.
All columns include their exact native parameter scales.

## Evidence

All six local analytic derivatives were computed at12474 captured times.
102 independent mpmath.diff checks (six directions at17 predetermined rows,
including endpoints) at80 digits agree with the longdouble analytic raw
residual derivatives. Maximum scaled absolute error is1.44814e-20, below
the frozen1e-12 threshold. The complete scalar expression, including spin
and phase-zero terms, was differentiated independently for those checks.

Centered whitened column norms, in parameter order1,2,3,5,7,8:
1.634993,1.120111,0.413914,0.206527,0.0603591,0.163123.
These are derivative magnitudes per native relative shift, NOT independent
parameter sensitivities or posterior uncertainties.

The raw formulas use an additive delay change about the captured baseline
emission time, holding the pre-noise timing state fixed. This checks the
local noise submodel, not every possible full-model parameter dependency.
In particular pre-noise independence was directly established only for
quadrupole7 in the preceding capture experiment. The other five directions
still need that integration check before replacing full-model derivatives.

Artifacts: `data/derived/pulsar-sep-noise-derivatives-v1/` holds all six
response columns,102 check records, frozen protocol and provenance hashes.
`scripts/pulsar_sep_noise_derivatives.py` refuses overwrite. Tests independently
check all delay derivatives on a synthetic state, confirm overwritten second
and third harmonic amplitude fields are inactive, and replay saved vectors.
Both targeted tests passed in1.075seconds. The full regression suite was
not rerun for this isolated addition; its preceding run passed75tests.

## Next bounded batch

Extend the existing paired capture to the remaining five RN_PL directions
at the same four existing shifts (20 cases). Require residual-byte identity
with the original batch and exact pre-noise state invariance, just as for
quadrupole7. Freeze separately, preserve any counterexample. In parallel
with the mathematical work, inspect the full oman dependence before choosing
a derivative method; do not treat finite-rotation curvature as new physics.
No full projection/constraint until both integration and orbital checks pass.
Original frozen nuisance qualification and historical reproduction still fail.
