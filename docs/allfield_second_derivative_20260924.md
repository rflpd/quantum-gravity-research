# Retained all-field second-derivative coefficient

Date: 2026-09-24. Previous batch: progress, curved weak-loop bulk/current
calibration. This batch moves to the actual retained all-field kernel rather
than adding another weak-action geometry test.

## Coefficient and conventions

Source operator: [Bastianelli et al.,0812.4849v1, Eq4.6](https://arxiv.org/html/0812.4849v1),
as implemented in `scripts/nled_jet_response.py:renormalized_kernel`.
The existing second-derivative term has two contractions, h1 and h2.
In an orthonormal Euclidean frame set

    H_mnab = nabla_b nabla_a F_mn
    B=G_B(coincident), D=dot G_B(coincident), V=G_F(coincident)
    Delta=determinant(frequencies,t).

For the scalar proper-time kernel its coefficient is

    QH_mnab = antisym_mn { i t^2 Delta/8 *
                  [ B_ab (D_mn-2 V_mn) + D_mb B_na + D_ma B_nb ] }.

Antisymmetrization has weight1/2. Contract over all ordered indices. The Q
of the earlier covariant notes is obtained by mapping derivative indices:
Q^{cd mn}=QH_mn d c. Here QH is symmetric in its derivative pair, but the
stored H ordering must still be respected in the larger kernel.

This coefficient includes the field-dependent determinant. It does NOT
include sqrt(g), the proper-time integration weight exp(-t)/t^3, the common
loop prefactor, or conversion back to dimensionful fields. Consequently this
is NOT the integrated effective-action Q used in a physical current.

`scripts/allfield_second_derivative.py` constructs the full matrices from
the existing field-block Green functions, then extracts QH directly. The
comparison route evaluates the old projected h1/h2 kernel with an H direction
and zero curvature/first gradients, using its existing projection code.
Both routes share the Green functions and field decomposition. Agreement
checks the extraction, not independent validity of the published action.

## Weak-field subtlety

The simplified weak action used in recent calibration employed Bianchi
identities. Its Q=b*g*F with b=1/36 is not an unconstrained componentwise limit
of the unsimplified QH above. Before Bianchi reduction, the leading tensor is

    QH_mnab = t^3 antisym_mn [5 F_mn delta_ab
                             - F_mb delta_na - F_ma delta_nb]/144 + O(F^3).

On a consistent flat potential third jet H_mnab=(k_m a_n-k_n a_m)k_a k_b,
its contraction agrees with t^3 F_mn H_mn aa/36. On arbitrary tensors that
do not obey those identities, it need not agree. Do not overwrite the raw
all-field coefficient with its Bianchi-reduced representative or call their
unconstrained difference a physical discrepancy. Curvature and derivative
representatives must be transformed consistently when constructing the current.

## Checks and results

Test choices were encoded before execution in
`tests/test_allfield_second_derivative.py`:50-digit arithmetic; F01=.3s,
F02=.1s,F23=2s; t=.7,1.3; s=1,10 for the original-kernel comparison.
Use both a closed potential jet (k=(1,-2,3,2),a=(2,1,-1,3)) and a sparse
arbitrary antisymmetric H. Eight scalar response comparisons require relative
error<1e-40, using max(1,|response|). Antisymmetry and derivative-pair symmetry
also pass. At s=1e-6, the closed-jet weak response agrees within1e-9 relative;
the arbitrary direction intentionally differs by more than1e-3.
Deleting the exchanged D*B contractions fails the1e-6 negative-control bound.

At t=.7 for the closed jet, the response divided by its weak approximation is

| Field scale s | All-field / weak response |
| --- | --- |
| 1e-6 | 0.9999999999997237173684 |
| 1 | 0.7947192829735491024788 |
| 10 | 0.3221434481533271202857 |

These are local proper-time integrand contractions for fixed test tensors,
not integrated observable corrections or bounds on omitted physics. They
must not be attached to the earlier absorption contrast.

All3 new test methods passed in20.733seconds. Command:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_second_derivative -v`.
Existing source modules were not changed; no full-suite rerun this batch.

## Next gate

Next extract the all-field first-gradient coefficient P and explicit curvature
coefficient Z in the SAME unsimplified operator convention. Then integrate
the proper-time coefficients with controlled convergence and differentiate
their field dependence. Q alone cannot supply a current: the covariant formula
requires div Q, P, C_F and metric/curvature terms together. Weak-limit matching
must include Bianchi/commutator and boundary conventions, not just components.
The full background/mode/constraint/EFT/observable gates remain open. Production
stays NO-GO. No discovery, new downloads or ongoing jobs. Scientific source
ledger4,375,978,153bytes unchanged; full research objective active.
