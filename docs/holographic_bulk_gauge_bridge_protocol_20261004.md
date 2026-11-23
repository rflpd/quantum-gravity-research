# Conserved Kernel and Boundary Gauge Bridge

October 4, 2026. This bounded calculation follows the rejected literal
homogeneous-mode identification. It does not replace the frozen kernel,
the source, or the full reconstruction goal.

## Primary Construction and Timing

The selected paper's reference52 is Costa et al., *Spinning AdS Propagators*,
already archived as 1404.5625v1. Sections3.4 and4.4 keep a finite exchange
representative after dropping total derivatives against conserved currents.
They do not justify dropping such terms at our contour boundaries. The
arXiv abstract page was checked October4 and lists only v1; this is a
version check, not a priority or novelty audit.

Exploratory coefficient checks BEFORE this protocol found that substituting
d=2 directly in equation82 loses a constant. Retain that failed substitution
as a known negative control, not a blind prediction. The boundary integral
and its numerical thresholds below have not yet been computed.

## Exact Bridge to Test

Write Z=cosh distance, S=sqrt(Z^2-1) on the continued Euclidean sheet,
p=d_X Z, q=d_Y Z, M=d_X d_Y Z. Let

    G0=(Z/S-1)/(4pi), G3=(Z-S)^2/(4pi S), Hcore=-Z^2 G0,
    C_ab,cd=(M_ac M_bd+M_ad M_bc) G0/2+g_ab g_cd Hcore,
    Ufull=U-g_X g_Y G3/2.

U is the unchanged complete TT inverse. If its raw coefficients are B1..B5,
define, with prime=d/dZ,

    a=B3-G0/2, b=B5-a'/2, c=(B1-G3/2-Hcore)/(2Z),
    xi_X,b;cd=a(M_bc q_d+M_bd q_c)/2+b p_b q_c q_d+c p_b g_cd.

Use the X/Y-swapped expression for xi_Y. Then test the full tensor identity

    Ufull-C = nabla_X,(a xi_X,b);cd + nabla_Y,(c xi_Y,d);ab.

Symmetrization has weight one half, not one. The five raw coefficients
of its right side are (2Zc,2b',a,a+Zb+c',a'/2+b). Verify every coefficient,
including both nontrivial derivative identities, using high precision;
also differentiate selected full coordinate components independently.

The naive core is Hnaive=Z(Z-S)/(4pi)-G0. Its mismatch in the fourth
coefficient is 1/(8pi Z^2). The corrected Hcore=Hnaive-1/(4pi).
Check the d->2+ limit of the primary double integral using incomplete
beta integrals, not a fit. This correction is trace-only, so it cannot
change the current traceless-source bulk contraction on its own.

## Finite Actual Source Test

Keep the original analytic Rindler tensors and coordinates, with a finite
Euclidean patch X and Lorentzian patch Y:

    cap: tau=[.6,.8], r=[2.3,2.5], Y=[.2,.4], t=-i tau;
    fold: T=[0,.12], r=[1.8,2.1], Y=[.4,.6].

Use the actual prepared continuum H[F] through its qualified angularly
integrated source quadrature, and the exact advanced compact H[q_A], not
a one-sided finite-width approximation. Contract the gauge bridge with
both stress tensors. The two divergence terms give SIX cap faces with
a fold volume plus SIX fold faces with a cap volume. The cap-time flux
has factor i because partial_t=i partial_tau. Retain all twelve terms.

Configurations (fold order, cap order, advanced source order, prepared
source order) are (12,4,128,64), (20,6,128,64), (28,8,128,64),
(20,8,256,64), (28,6,256,64), (28,8,256,64), (28,8,256,96).
Separate source, fold and cap refinements; tolerance1e-4 each, and1e-4
for the final volume-versus-boundary identity. Report the full Ufull and
core volumes, their difference, and every face contribution. No nonzero
answer is an acceptance requirement. Omitted faces and wrong Wick factors
are diagnostic negative controls, not fitted repairs.

High-precision local identities must agree below1e-35. The vectorized
implementation must match an independent mpmath derivative evaluation
below1e-9 on fixed Euclidean and complex points. Keep both kernel roots
and their logarithm on the existing analytic sheet. At most28 parent
workers leave room for the independent review within32 total; BLAS1.

## Scope

This can establish an explicit representation change WITH its finite-region
boundary term. It does not identify the physical Hilbert-space covariance,
justify a bare symplectic cut, evaluate the infinite cap/fold/modular
limits, fix source counterterms, compute the actual surface entropy term,
or complete the same-order ledger. No gauge derivative may be dropped
merely because this bridge exists. Preserve the compact ordered zero.
