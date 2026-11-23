# TT Inverse and Homogeneous Covariance Audit

October 4, 2026. Prospective bounded test implementing the approved
[discovery strategy](holographic_discovery_strategy_20261004.md) and
[compact-zero decision](holographic_bulk_compact_zero_decision_20261004.md).
This is a physical-identification check, not a new-physics search or a
replacement of the active reconstruction objective.

## Question and Decision

Can our unchanged complete Euclidean TT inverse be identified, component
by component on separated analytic points, with an unmodified sum of
homogeneous linearized Einstein modes of the type used in equations
(4.31)-(4.33) of the archived modular-Witten paper?

The necessary condition for that literal identification is L_X U=0,
where L=-Box-2 on TT covariant tensors and the AdS radius is one. Our
inverse instead has L_X U=P2, a nonlocal TT projector. Compute the full
tensor residual, not just the scalar generating ODE. A stable nonzero
residual rejects the literal homogeneous-bisolution identification.
It does NOT reject a constrained gauge-fixed propagator, the paper, a
physical quotient, or a suitably completed cut with boundary terms.
Vanishing at the finite test points would not establish a global identity.

## Frozen Calculation

Use Euclidean Poincare coordinates (z,x,y), metric delta_ab/z^2, and the
unchanged trace-reconstructed complete kernel in
`scripts/holographic_bulk_inverse.py`. Source point is (e,0,0), with e=0.6.
Observation points are (1,0,0), (0.8,0.3,-0.2), (1.2,-0.4,0.6).
Compute all six symmetric source legs, each giving a full observation
tensor, at 55 and 80 decimal digits. No fitted coefficient or regulator.

Two implementations of the covariant rough Laplacian must agree: direct
connection contraction and a separately reduced Poincare matrix formula.
Control both on the covariantly constant metric; the homogeneous TT field
diag(0,1,-1); H[z^3]=diag(8z,-4z,-4z), which satisfies L H=H; and the
off-axis H[(z/(z^2+x^2+y^2))^3], also with L H=H. Include a generic smooth
off-diagonal tensor to avoid testing only TT identities. Check transversality
and trace of the actual kernel independently from the operator residual.

## Acceptance and Claim Ceiling

Normalized operator-form, analytic-control, TT, and 55/80-digit differences
must each be below 1e-30. Values are high-precision numerical checks, not
certified interval bounds. Record norm(LU)/norm(U), every matrix component,
and whether the residual is resolved above 1e-20. Do not tune that threshold
to the output; nonzero is a diagnostic outcome, not an acceptance requirement.
Replay the saved report, validate source receipts, and retain any failure.
Use at most 32 process workers, with one BLAS thread per worker.

This does not compute the Lorentzian discontinuity of the projector,
constraint reduction, gauge-invariant observable, full symplectic cut,
common regulator limit, physical surface term, matter completion, or state
map. The immediate follow-up must distinguish a pointwise kernel mismatch
from a mismatch that survives the actual source and boundary pairing.
Internal AI review is not external expert review or novelty certification.
