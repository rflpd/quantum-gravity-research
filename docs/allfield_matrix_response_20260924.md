# Field-direction response and coincident-frequency control

Date: 2026-09-24. Previous batch: progress in selected nested P integration.
This batch begins the missing explicit F derivative of the retained raw
kernel. It differentiates a direction that changes orientation as well as
strength and checks a coincident-frequency background.

## Independent matrix-function route

`scripts/allfield_matrix_response.py` evaluates the same retained scalar
curvature/gradient kernel using full matrix exponentials, inverses and
determinants. It does not call `field_blocks`, scalar-block Green functions
or their field-dependent projectors. Existing Einstein summation and quadrature
utilities are shared. The operator contractions implement the same published
action; this is a numerical implementation comparison, not a new theory.

For Z=tF the full-matrix coincident functions are

    B = Z^-2 (Z cot Z-I)/2
    dotB = i(cot Z-Z^-1), G_F=-i tan Z
    ddotB=-2Z cot Z, dotG_F=2Z tan Z
    Delta=sqrt(det(Z/tan Z)).

Separated functions use the corresponding matrix exponentials with
d=1-2u, as in the earlier matrix Green-function control. Matrix sine/cosine
are constructed from exp(+iZ) and exp(-iZ). This implementation requires
invertible Euclidean F; it is NOT qualified at zero frequency or in Lorentzian
electric-field pole regimes. It is a control, not a replacement for the
production evaluator's removable-singularity series.

## Directional derivative

Hold independent raw D,H,R tensors fixed, and evaluate

    C_F:V ~ [K(F+epsilon V,D,H,R)-K(F-epsilon V,D,H,R)]/(2 epsilon).

This is the explicit partial derivative of the raw kernel, not the variation
of a globally consistent spacetime field solution. Background/tangent choices
are local coefficient probes. It includes determinant and all retained
operator dependence on F; it does not include proper-time weighting or
integration. It is one contraction of C_F, not its complete tensor.

Encoded pilot:55-digit arithmetic, t=.7, steps1e-5 and5e-6, u quadrature
orders8 and12. Compare the direct matrix route (single u panel) with the old
projected route (its usual endpoint panels). The generic field is the previous
F01=.3,F02=.1,F23=2 fixture. The coincident-frequency field is F01=F23=2.
In both cases V02=.7,V13=-.2,V01=.1, antisymmetrized. D is the closed gradient
fixture divided by7, H the closed third jet divided by11, R the algebraic
curvature fixture. Require route agreement<1e-10 and step/order changes<1e-7,
normalized by max(1,|fine derivative|).

The derivative pilot passed at both fields (one unittest method,24.650s).
After that pilot an additional control compares the kernel VALUES at the
exact center, including exact frequency coincidence, with tolerance1e-10.
This post-pilot control is documented as such, not called preregistered.

## Retained audit

Runner: `scripts/audit_allfield_matrix_response.py`, two single-native-thread
process workers. Receipt: `data/derived/allfield-matrix-response-v1/checks.json`.
Stores both cases, criteria results, source hashes and timing; refuses overwrite.
Both retained cases pass all criteria. Audit wall time17.615seconds. Real
directional responses are -0.05356956810663174 (generic) and
0.004172243301623031 (coincident frequencies); imaginary residues are<5e-52.
Maximum normalized errors: base value3.74e-19, derivative route comparison
6.32e-19, step change4.12e-13, order change9.75e-11. Source hashes and recorded
thresholds were independently replayed offline and passed. The additional
exact-center checks passed in this retained audit; the unittest was not rerun
after adding that assertion. No full repository-suite claim. No jobs remain.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.audit_allfield_matrix_response`.
Focused test: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_matrix_response -v`.

## Interpretation and next gate

Equal spectral frequencies must not be interpreted as a physical singularity
merely because individual projectors become ambiguous. This audit tests only
the specified invertible cases and finite derivative steps; it is not a
global proof of smoothness or high-order derivative accuracy at degeneracy.
Finite differences are controlled estimates, not analytic Frechet derivatives.
No evidence of new physics follows from the numerical coefficients.

Next evaluate field derivatives together with the required covariant
coefficient derivatives in a consistent all-field current calculation. The
integral/derivative interchange also needs control; selected integrated P/Q/Z
responses do not establish it. Complete coefficient tensors, corrected
background, physical mode projection, constraints, order reduction and EFT/
observable qualification still remain. Production stays NO-GO.
No new sources/downloads; ledger4,375,978,153bytes unchanged. Full goal active.
