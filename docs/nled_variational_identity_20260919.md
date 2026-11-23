# Variational flux identity with derivative couplings

This is a derived Green identity for a specified second-order operator,
not a claim that the full curvature action has already been reduced to that
operator. It supports the efficient-route proposal in
`nled_mode_action_next_gate_20260919.md`. Known variational mathematics is
not a new physical discovery. The proof below is algebraic; no new source
download is needed. It does not establish a black-hole scattering result.

## Assumptions and proof

Use a common radial coordinate x and fixed frequency. For each model let
P and C be symmetric matrices, B arbitrary, with the bilinear quadratic
density and canonical momentum

```
Q[y] = y'^T P y'/2 + y'^T B y + y^T C y/2,
pi[y] = P y' + B y,
L[y] = -pi[y]' + B^T y' + C y.
```

C can contain Q0-omega^2 W. B retains first-derivative channel mixing.
Transpose, not conjugate transpose, is used for this reciprocal bilinear
identity. A physical energy/flux current also requires the appropriate
complex conjugation, reality and normalization conditions.

Compare L0 and L1, using phi from model 0 and psi from model 1. Define

```
J_cross = phi^T pi1[psi] - pi0[phi]^T psi,
I = phi'^T deltaP psi' + phi'^T deltaB psi
  + phi^T deltaB^T psi' + phi^T deltaC psi.
```

Differentiate J_cross, substitute pi_i'=B_i^T y'+C_i y-L_i[y],
and group equal terms. Symmetry of P and C gives the exact off-shell result

```
J_cross' = I - phi^T L1[psi] + L0[phi]^T psi.
```

Hence for exact homogeneous solutions of their respective models,

```
J_cross(b)-J_cross(a) = integral_a^b I dx.
```

No assumption of a pure potential perturbation, equal kinetic matrix or
zero B is required. Endpoint terms are explicit. In the first-order
perturbative limit, replacing psi with the unperturbed wave in I incurs
second-order error only when the regular perturbative solution expansion
and common boundary problem have been justified.

## Conditional scattering specialization

If both systems have P=I, B=0 and the same unit-flux wave basis at infinity,
with solution matrices

```
Phi = exp(-i*omega*x)*I + exp(i*omega*x)*R0,
Psi = exp(-i*omega*x)*I + exp(i*omega*x)*R1,
```

then J_cross(infinity)=2*i*omega*(R1-R0^T). If reciprocity establishes
R0=R0^T in this basis, that is 2*i*omega*(R1-R0). A vanishing inner term
requires common purely ingoing phases and the corresponding common kinetic
normalization. Otherwise keep the measured inner term. At finite radii
retain tails and the actual asymptotic basis; flux closure alone does not
establish those assumptions.

For the earlier same-f, potential-only NLED comparison, deltaP=deltaB=0
and deltaC=deltaV, recovering the previously proposed cross-Wronskian
integrand. For the full curvature correction, none of those simplifications
has been established. A moving horizon or changed tortoise coordinate
requires a common-coordinate pullback before comparing the two operators.

## What is still missing for the research observable

The field equations must first be reduced, with constraints and higher
derivatives handled consistently, to an operator obeying the hypotheses.
There may be frequency-dependent matrices and nontrivial boundary actions.
The local Euclidean proper-time Hessian does not yet supply P,B,C.
The corrected background contributes S0'''[phi0]*delta_phi_bg as well as
S1''[phi0]. Its tadpole equation, charge/mass matching, horizon shift,
physical wave normalization and Wick continuation remain required.
Unknown pure-gravity coefficients remain independent parameters.

Tests in `tests/test_nled_variational_identity.py` check the off-shell
identity and its finite-interval integral with variable symmetric P,C and
nonsymmetric B. A separate constant-coefficient matrix-exponential solution
test checks the on-shell version with kinetic, derivative and potential
changes present simultaneously. These are mathematical calibration tests,
not the missing full black-hole operator or a prediction of an observation.
