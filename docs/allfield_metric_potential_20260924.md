# All-field metric boundary potential versus scalar action

Date: 2026-09-24. Previous batch: progress in raw F-direction derivative
controls. This batch assembles the extracted P,Q,Z and their needed first
covariant derivatives into the metric boundary potential of the retained
all-field kernel, then compares with direct scalar-action differentiation.

## Covariant route

Implementation: `scripts/allfield_metric_potential.py`.
Use the curved one-coordinate profiles of `weak_loop_curved_bulk.py`:

    g00=2+x+x^2/3, g11=1+x^2/7, g22=3-x/4+x^2/5, g33=1
    A_y=s*(x+x^3/9), h00=1+x^2/3+x^3/7.

All other tangent components vanish. Compute the consistent primitive jets,
the orthonormal F,D,H,R, the covariant h derivatives, and the full all-field
coefficients at t=.7. This is NOT the weak-loop formula with coefficients
rescaled by a density ratio. P includes its u integral at order12.

Since Q and explicit Z depend only on F in this retained operator basis,
their covariant derivatives can be evaluated at a point in a parallel frame
by applying their F derivatives to nabla_d F. Use central field differences
with steps1e-5 and5e-6 to check this chain rule numerically. Metric dependence
of the orthonormal contractions is handled by metric compatibility; coordinate
frame and volume factors are restored in the final potential density.

With Q indices mapped from the stored QH convention, assemble

    S^{c ab}=P^{c ab}-nabla_d Q^{d c ab}
    V_e^{ij}=-2 S^{i j b}F_eb-Q^{ij ab}T_eab-2Q^{i d j b}T_deb
    W_e^{ij}=V_e^{(ij)}
    Theta_conn^mu=Q^{mu d ab}C_dab+W^{k mu j}h_kj-W^{mu ij}h_ij/2
    Theta_R^mu=2Z^{mu b c d}nabla_d h_bc-2(nabla_d Z^{mu b c d})h_bc.

C is the connection variation of nabla F defined in earlier notes. Return
sqrt(g)*(Theta_conn+Theta_R) in the coordinate frame. Because delta A=0,
the electromagnetic potential terms vanish for this comparison; they have
NOT been implemented or silently discarded from a claimed full current.

## Scalar-action route

Evaluate the ORIGINAL projected scalar kernel on the same coordinate jets,
including its volume density, all operators, determinant and subtraction.
For the metric component q=g00 the action depends on q,q',q''. Direct
partial differentiation of this scalar function gives the one-coordinate
Ostrogradsky boundary expression

    Theta_can^x=(partial L/partial q'-d_x partial L/partial q'') h00
                 +(partial L/partial q'') d_x h00.

The action route never calls the extracted P,Q,Z or their covariant potential.
Polynomial background/tangent profiles supply consistent higher derivatives.
All transverse derivatives vanish, so no uncomputed transverse divergence
contributes to the x-component comparison. The two routes share geometry,
Green functions and quadrature; this is not external independent review.

## Encoded verification and results

`tests/test_allfield_metric_potential.py` set x=.4,t=.7,s=1,5,50-digit
arithmetic, field-difference steps1e-5 and5e-6, u order12 before execution.
For both scales require action-route and step differences below1e-8, normalized
by max(1,|canonical potential|). A negative control deletes nabla Q and
nabla Z while keeping P,Q,Z; its difference must exceed1e-6 on the same scale.

Both cases passed all requirements. One focused unittest method passed in
35.809seconds. This includes the larger-field case and the coefficient-gradient
omission failures. No full repository-suite run. Reproduce with
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_metric_potential -v`.
No stand-alone numerical receipt was generated for this batch; the executable
test and source fixtures are the reproducible evidence.

## Scope and next gate

This tests the assembled all-field METRIC boundary contribution at fixed
proper time in a curved varying-field sector. It is not an integrated
symplectic current, physical energy flux, on-shell solution or black-hole
observable. An arbitrary four-dimensional perturbation is not certified by
this restricted background. The finite-difference check is not an analytic
derivative or a rigorous quadrature/error bound.

Next electromagnetic potential: include C_F-div P+div div Q, retaining
ordered covariant derivatives and all coefficient dependence. Compare that
potential with the coordinate scalar action's higher-derivative A variation
before antisymmetrizing to obtain the coupled current. Only after this should
proper-time integration/variation interchange and physical mode normalization
be claimed. Background, constraints, order reduction, EFT remainder and
qualified observable still gate production. Production stays NO-GO.
No discovery, downloads or ongoing jobs; source ledger4,375,978,153bytes
unchanged. Full research objective remains active.
