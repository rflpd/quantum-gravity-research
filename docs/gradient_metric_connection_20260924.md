# Metric-connection boundary potential for derivative electromagnetic terms

Date: 2026-09-24. Previous goal reply was a status clarification, not progress.
This batch supplies a missing formula-level component; it is not new physics.

## Frozen verification contract

Check the connection-only variation with delta A=0 using exact rational
four-dimensional local tensor jets, Minkowski metric, and fixed seeds 17,41,93.
Require exact zero residual, and nonzero residual when the Q*C boundary is
omitted at seed 17. Arbitrary antisymmetric F jets deliberately test a broader
algebraic identity without imposing Maxwell equations or closure. This is not
a curved-background derivative-commutator or action-specific Hessian test.

## Derivation

Use the P,Q conventions in `gradient_em_current_20260924.md`. Put h=delta g,
T_cab=nabla_c F_ab and U_cdab=nabla_c nabla_d F_ab. Lower-index F is independent
of the metric when A is held fixed. Then

    C_cab = -delta Gamma^e_ca F_eb - delta Gamma^e_cb F_ae
    delta_g T_cab = C_cab
    delta_g U_cdab = nabla_c C_dab - delta Gamma^e_cd T_eab
                     - delta Gamma^e_ca T_deb - delta Gamma^e_cb T_dae.

Integrate the outer derivative of Q*nabla C once. Define

    S^{c ab} = P^{c ab} - nabla_d Q^{d c ab}
    V_e^{ij} = -2 S^{i j b} F_eb - Q^{ij ab} T_eab
                -2 Q^{i d j b} T_deb
    W_e^{ij} = (V_e^{ij}+V_e^{ji})/2
    W^{kij} = g^{ke} W_e^{ij}.

All repeated indices are ordered sums, including antisymmetric a,b slots.
The remaining connection term is W_e^{ij} delta Gamma^e_ij. Substitute

    delta Gamma^e_ij = g^{ek}(nabla_i h_kj+nabla_j h_ki-nabla_k h_ij)/2.

Another integration by parts gives the connection-sector identity

    P delta_g T + Q delta_g U = E_conn^{kj} h_kj + nabla_mu Theta_conn^mu
    Theta_conn^mu = Q^{mu d ab} C_dab
                    + W^{k mu j} h_kj - W^{mu ij} h_ij/2
    E_conn^{kj} = -nabla_i W^{(k|i|j)} + nabla_i W^{i k j}/2.

The Q*C term contains derivatives of h and cannot simply be dropped. No
covariant derivatives were commuted. The derivation is tensorial for a
torsion-free metric connection; the automated check below is flat-point only.

## Scope and next gate

This is the connection contribution, not the complete metric variation:
explicit metric contractions, the volume measure, and curvature variation
remain separate. The physical coupled symplectic current also requires
varying all coefficients and the volume form. No QED-specific P,Q or curvature
coefficient has been computed here, and no corrected background/absorption
prediction is available. Production remains NO-GO.

Next: specialize to the retained weak-field heavy-loop derivative operators
and compare their integrated-by-parts representations, including curvature
terms. Do not repeat these generic jet checks as a search for new physics.
Full all-field response and EFT remainder remain necessary for the original
charged-hole calculation. Source ledger unchanged: 4,375,978,153 bytes.

## Verification

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_gradient_metric_connection tests.test_gradient_em_current -v`.
All four test methods passed in 0.914 seconds: three exact metric-connection
jet cases, their omission control, and the prior fixed-metric checks. The
omitted-Q*C residual is exactly 481/8 for seed 17. No full-suite or physical-flux
claim. The random seeds specify algebra checks, not a statistical ensemble.
No new downloads or ongoing jobs.
