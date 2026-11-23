# Retained all-field first-gradient coefficient

Date: 2026-09-24. Previous batch: progress, raw all-field Q extraction.
This batch extracts P from the same unsimplified proper-time kernel.
It does not replace the target action with its weak-field approximation.

## Extraction

Use existing `nled_jet_response.py` notation D_abc=nabla_c F_ab. With separated
worldline Green matrices B, dotB and G_F, the gradient term contains

    Lgrad(t) = -t^3 Delta/6 integral_0^1 du D_abc D_mnd W^{abc,mnd}
    W = dotB_an dotB_bm B_cd + dotB_an B_bd dotB_cm
        + (3/2) B_cd (G_F)_am (G_F)_bn.

This is the retained operator in [Bastianelli et al.,0812.4849v1,
Eq4.6](https://arxiv.org/html/0812.4849v1), already implemented by the old
projected scalar-kernel evaluator. Holding F and the metric fixed gives

    PD_abc = antisym_ab [-t^3 Delta/6 integral du
                  (W^{abc,mnd}+W^{mnd,abc}) D_mnd].

`scripts/allfield_first_gradient.py` contracts both gradient slots separately
with full matrices, integrates their64 components and antisymmetrizes. It
does not assume the two unintegrated contributions are equal. Its PD maps
to the earlier convention by P^{c ab}=PD_abc.

The coefficient includes the field determinant and u integration, NOT the
proper-time t integration, exp(-t)/t^3 weight, sqrt(g), or loop prefactor.
Nor does it include the F derivative of the coefficient. The latter belongs
in C_F and is necessary for the complete current; P and Q alone are not enough.

## Encoded checks

Test file: `tests/test_allfield_first_gradient.py`. All choices below were
encoded before execution. Use50-digit arithmetic, t=.7, F01=.3s,F02=.1s,
F23=2s, with s=1,10. D and its variation are independent closed potential
second jets, built from k=(1,-2,3,2),a=(2,1,-1,3) and
l=(2,1,-1,1),v=(1,3,2,-2). Their amplitudes are diagnostic, not physical.

- Compare PD.deltaD with [Lgrad(D+deltaD)-Lgrad(D-deltaD)]/2 using the old
  projected scalar kernel, order24. Since the gradient dependence is exactly
  quadratic, this is an exact directional variation, not a small-step limit.
  Require relative residual<1e-40 with max(1,|response|) normalization.
- Compare complete coefficient tensors at u quadrature orders16 and24,
  normalized maximum difference<1e-8. Use the existing frequency-dependent
  endpoint panels. This is an empirical convergence check, not a rigorous bound.
- At s=1e-6 on closed jets, require response agreement with the simplified
  weak derivative -t^3 D.deltaD/90 within1e-9 relative. Bianchi reduction
  does not imply raw componentwise equality on unrestricted gradient tensors.
- Antisymmetry must hold within1e-40. Omitting the second gradient slot must
  change the selected response by more than1e-6 in normalized magnitude.

Both routes share the Green functions and spectral field decomposition, but
their contractions and differentiation routes differ. This checks coefficient
extraction, not independent verification of the published effective action.

## Results and next gate

All3 new test methods passed in23.396seconds. At s=10,t=.7 the selected
directional response is2.818736644376204482358702; the imaginary component
is1.78e-50 (working-precision numerical residual, not physical absorption).
The normalized16-to24-order complete-tensor change is6.6675752196765804416e-25.
No full-suite rerun; existing source modules were unchanged. No jobs remain.
Command:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_first_gradient -v`.

Next explicit curvature coefficient Z in the SAME raw convention; then
proper-time integration, field derivatives, and coupled-current assembly.
Do not use coefficient-level checks as a full-field physical-flux certificate.
Background, constraints, order reduction, EFT remainder and qualified observable
remain missing. Production stays NO-GO. No discovery or new source downloads;
scientific source ledger4,375,978,153bytes unchanged. Goal remains active.
