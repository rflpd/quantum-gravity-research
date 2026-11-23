# Fixed-metric electromagnetic current with derivative terms

Date: 2026-09-24. Bounded analytical batch: derive the fixed-metric potential
for both derivative orders present in the retained action; test off-shell
integration by parts. No charged-hole production run or discovery claim.
Previous turn: progress in boundary scope clarification, not corrected physics.

## Contract and conventions

Take S=integral sqrt(-g) L(g,R,F,nabla F,nabla nabla F), with metric fixed,
torsion-free metric connection and F_ab=2 nabla_[a A_b]. Define P,Q by the
variation itself (ordered-index sums, antisymmetric in a,b):

    delta_A L = L_F^{ab} delta F_ab
                + P^{c ab} nabla_c delta F_ab
                + Q^{cd ab} nabla_c nabla_d delta F_ab.

Do not commute the two derivatives on a tensor. Twice integrating by parts
defines

    H^{ab} = L_F^{ab} - nabla_c P^{c ab} + nabla_d nabla_c Q^{cd ab}
    E_A^b = -2 nabla_a H^{ab}
    Theta_A^mu = 2 H^{mu b} delta A_b
                 + (P^{mu ab} - nabla_c Q^{c mu ab}) delta F_ab
                 + Q^{mu d ab} nabla_d delta F_ab
    delta_A L = E_A^b delta A_b + nabla_mu Theta_A^mu.

Derivation: integrate the outer c derivative of the Q term, then integrate
the remaining d derivative of -(nabla_c Q) nabla_d delta F. Combine the
remaining delta F terms with L_F and the P contribution. Antisymmetry of H
then turns H delta F into 2H nabla delta A and gives the displayed Euler term.
No field equations or background solution were used in this identity.

For Maxwell L=-F_ab F^ab/4, H=-F/2 and Theta_A^mu=-F^{mu b}delta A_b.
For fixed-metric variations the symplectic current follows by antisymmetrized
variation of the COMPLETE Theta above, using the chosen Iyer-Wald sign.
It is conserved for perturbations satisfying the corresponding linearized
field equations, not arbitrary off-shell profiles.

## Why both derivative orders matter

[Bastianelli et al., 0812.4849v1](https://arxiv.org/html/0812.4849v1)
retains field derivatives along with curvature; its weak-field expressions
include gradient-square and second-derivative terms and discuss total-
derivative rearrangements. This establishes the relevance of including Q,
not a new derivation of the published loop action. The formula above is
ordinary variational calculus, with action-specific P,Q still to be evaluated.

## Focused verification

Test independent direct variation against E delta A + divergence Theta for
the flat two-coordinate representative

    E = partial_t A_x - partial_x A_t
    L = E^2/2 + lambda*(E_t^2-E_x^2)/2 + gamma*E_tt^2/2.

Its generalized displacement is D=E-lambda E_tt+lambda E_xx+gamma E_tttt.
Theta_t=D delta A_x+(lambda E_t-gamma E_ttt)delta E+gamma E_tt delta E_t,
Theta_x=-D delta A_t-lambda E_x delta E. The test differentiates explicit
polynomial fields and variations at two nontrivial points using 50-digit
mpmath arithmetic. Frozen cases: (lambda,gamma)=(0,0),(.2,0),(.2,.03).
Require normalized residual <1e-40 in all six cases. Deliberately removing
gamma E_tt delta E_t must give residual >1e-6 in the declared first point.
This representative is not a covariant black-hole model or a healthy UV theory.

Run: `env OPENBLAS_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_gradient_em_current -v`.
No SymPy is installed; none was added. This test uses the existing mpmath.
It checks derivative bookkeeping, not four-dimensional curvature commutators,
the complete all-field QED Hessian, or an independent physical flux solver.
Both test methods passed (six retained-order cases plus omission control) in
0.226 seconds. Full project suite not rerun; no existing implementation changed.

## Scope limit

Metric variation changes raised indices, curvature, connection and measure.
The full coupled current therefore requires additional metric and connection
terms. This fixed-metric expression MUST NOT be used as the coupled graviton/
photon current. Background shifts, order reduction, horizon conditions and
EFT remainder are also unresolved. No classical limit can silently replace them.

This is a completed formula-level component, not a reopened absorption project.
Do not repeat polynomial tests as a discovery search. A next substantive
calculation would have to obtain the missing metric/connection contribution
from the retained action with an explicit covariant comparison. Source ledger
unchanged: 4,375,978,153 bytes. No empirical result or new physics established.
