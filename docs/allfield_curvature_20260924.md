# Retained all-field explicit curvature coefficient

Date: 2026-09-24. Previous batch: progress, all-field first-gradient extraction.
This batch extracts Z from the same unsimplified kernel, including its
field-independent curvature subtraction, and combines P,Q,Z in a weak check.

## Raw-basis extraction

`scripts/allfield_curvature.py` differentiates the explicit curvature terms
of `nled_jet_response.py:renormalized_kernel`, holding F,D,H fixed. It
reconstructs the coincident full Green matrices and contracts their tensor
products directly, without using the old projection coefficients. Ricci
dependence is lifted through Ric_bd=delta^ac R_abcd. The returned tensor is
projected to antisymmetry in each pair, pair-exchange symmetry and the cyclic
Bianchi identity. Projection does not change contraction with an algebraic
Riemann variation.

The source is the retained [Bastianelli et al.,0812.4849v1,
Eq4.6](https://arxiv.org/html/0812.4849v1). This is coefficient extraction from
known physics, not a new effective action. The formula is implemented term
by term to match the raw operator convention of the preceding P,Q batches.

Let K(t)=Delta*(K_Ricci+K_FR+K_R+K_H+K_D)+t R/12 be the subtracted scalar
proper-time kernel. Then

    Zraw^{abcd}(t) = dK(t)/dR_abcd at fixed F,D,H
    Z(t) = algebraic_Riemann_projection(Zraw(t)).

The +tR/12 term is essential: the field-independent curvature response must
cancel at F=0. It contributes t*(delta^ac delta^bd-delta^ad delta^bc)/24
after projection. The negative control omits exactly this subtraction.
This subtraction follows the existing kernel's renormalization convention;
it is not a claim that all pure-gravity quantum corrections vanish.

Z includes Delta and the explicit subtraction. It does NOT include sqrt(g),
the exp(-t)/t^3 proper-time weight, t integration or the physical prefactor.
Since covariant H has curvature-dependent compatibility conditions, raw Z
must be used with raw P and Q, not spliced into a Bianchi-reduced weak formula.

## Checks

`tests/test_allfield_curvature.py` encoded these choices before execution:
50-digit arithmetic, F01=.3s,F02=.1s,F23=2s, s=1,10 and t=.7,1.3.
Compare Z contracted with an algebraic Riemann tensor against the old projected
kernel with that curvature and zero D,H. Four responses must agree within
1e-40 normalized by max(1,|response|). Tensor symmetries must hold within
1e-40. At F=0, require Z smaller than1e-40, while omitting the subtraction
must produce a curvature contraction larger than1e-6.

A combined weak-limit check uses the existing consistent curved RN primitive
jet at r=3/2,eta=1/2 with the three established perturbations weighted
(.02,.03,.01). Scale all potential derivatives by1e-6, use mass normalization1
and t=.7. Its scalar curvature must be nonzero (>1e-6). Verify

    Z:R + QH:H + PD:D/2 = t^3 C_SI_weak + O(F^4)

within1e-9 relative. The factor1/2 reconstructs the quadratic gradient term
from its derivative PD. This combined check respects the Bianchi and
commutator relations of the consistent geometry instead of demanding false
componentwise equality with simplified weak coefficients.

All3 new methods passed in9.945seconds. All9 combined extraction methods
passed in54.119seconds. No jobs remain. No full repository-suite claim. Command:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_curvature tests.test_allfield_first_gradient tests.test_allfield_second_derivative -v`.

The two routes share the Green functions and spectral field decomposition.
This is not external review or an independent derivation of the source action.
The weak-limit test also shares the existing geometry/invariant evaluator.

## Next substantive step

Raw P,Q,Z are now available at the proper-time kernel level. Next integrate
selected coefficient responses with the proper-time weight and show numerical
convergence and weak-limit normalization before constructing the full current.
The F dependence of these tensors, C_F, div Q and the covariant derivatives
of Z are still needed; no complete integrated current has been evaluated.
Retain the raw basis through that calculation. Do not substitute these local
checks for the corrected background, full mode Hessian, constraints, order
reduction, EFT remainder or qualified observable. Production remains NO-GO.
No discovery, downloads or new scientific acquisitions. Source ledger remains
4,375,978,153bytes. Full objective active.
