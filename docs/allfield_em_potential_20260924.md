# All-field electromagnetic boundary potential

Date: 2026-09-24. Previous batch: progress in assembled all-field metric
potential versus scalar-action variation. This batch assembles the EM part
in the same raw operator basis at fixed proper time.

## Covariant construction

Implementation: `scripts/allfield_em_potential.py`. Use the established curved
one-coordinate metric and A_y profiles from `allfield_metric_potential.py`,
at x=.4,t=.7 and field scales1,5. Set delta g=0 and
delta A_y=2-x+x^3/5. This restricted tangent requires only Hdisplacement^{12},
not the entire six-component displacement tensor. The helper is explicitly
specialized to this diagonal background and radial potential component.

Compute

    Hdisplacement^{ab}=C_F^{ab}-nabla_c P^{c ab}+nabla_e nabla_c Q^{ce ab}
    S^{c ab}=P^{c ab}-nabla_e Q^{e c ab}
    Theta_A^mu=2 Hdisplacement^{mu b}delta A_b
                 +S^{mu ab}delta F_ab+Q^{mu e ab}nabla_e delta F_ab.

P is evaluated with its worldline u integral at order12. The fixed-F
partial derivative C_F^{12} is a finite difference of the full scalar
kernel, keeping raw D,H,R independent. The factor1/2 from ordered
antisymmetric index sums is included. For div P use simultaneous directional
changes of F and D along nabla_c F and nabla_c D.

In a parallel frame, the ordered second derivative of Q(F) is

    nabla_e nabla_c Q = Q_FF[nabla_e F,nabla_c F] + Q_F[nabla_e nabla_c F].

The implementation retains the ordered background Hessian H_abce for the
second term, not only products of first gradients. It does not set covariant
derivatives to commuting ordinary derivatives on the curved background.
All tangent fields and their derivatives are transformed covariantly; the
coordinate vector component and sqrt(g) density are restored at the end.

## Scalar-action comparison

The independent boundary route differentiates the original scalar kernel
directly as a function of coordinate metric and potential jets. The raw
second-field-derivative operator contains A''', so the canonical expression is

    p_j = partial L / partial A_y^(j), j=1,2,3
    Theta_can^x = (p1-d_x p2+d_x^2 p3)delta A_y
                   +(p2-d_x p3)d_x delta A_y+p3 d_x^2 delta A_y.

No extracted P,Q,Z, displacement, or covariant-potential helper is used in
this scalar route. It does share the background geometry, Green functions
and original kernel. It is an implementation cross-check, not external
review or an independent derivation of the published effective action.

## Encoded verification

`tests/test_allfield_em_potential.py` encodes50-digit arithmetic, central
field-derivative steps1e-4 and5e-5 and u order12. For both field scales require
potential-route agreement and step changes below1e-6, normalized by
max(1,|canonical potential|). A negative control removes the Q_F[ordered H]
term and must change the result by more than1e-7 in that normalization.
The finite-difference thresholds control these selected responses, not
arbitrary tensor derivatives or an EFT truncation.

Both cases passed route agreement, step control and the omitted-Hessian
negative control. One focused unittest method passed in110.177seconds.
No standalone numerical receipt or full repository-suite run this batch.
The test and source fixtures are the reproducible evidence; no jobs remain.
Command:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_em_potential -v`.

## Remaining scope

This is a fixed-proper-time EM boundary potential in one curved sector,
NOT the integrated all-field symplectic current or a physical flux. Metric
and EM potentials must still be antisymmetrized under consistent coupled
variations and compared with the full action's mixed bulk identity. The
finite-difference errors require control under that additional variation.
Proper-time integration/variation interchange and physical mode normalization
also remain unproved. No on-shell black-hole solution is used here.
Background, constraints, order reduction, EFT remainder and qualified
observable remain production gates. Production stays NO-GO; no discovery.
Source ledger4,375,978,153bytes unchanged; no downloads. Full objective active.
