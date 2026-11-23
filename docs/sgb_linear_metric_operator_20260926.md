# Interior Linearized Metric Operator

Previous goal turn: progress (Kerr response-source implementation).
This batch provides a local stationary operator, not a global rotating solution.

## Implementation

`scripts/sgb_linear_metric_operator.py` computes mixed Ricci R_mu^nu from metric
values, first derivatives and second derivatives in(t,r,u=cos(theta),phi).
Only r/u derivatives are nonzero. SymPy generates analytic input derivatives;
NumPy performs tensor algebra and inversion including non-diagonal entries.
The directional operator is obtained by a complex step in the full metric jet:

    L[h] = Im R[g + i*eps*h]/eps.

This uses analyticity of the local algebra at nonsingular exterior metrics.
It is numerical directional differentiation, not a closed-form operator proof.
No conjugation/absolute-value operation occurs inside the Ricci calculation.
Metric and derivative inputs must all belong to the same perturbation.

## Tests Executed

Six points: spins0,.85,.99; (r/r_plus,u)=(1.4,.2),(4,-.6).

- Kerr parameter tangent h=partial_a g: max null residual5.26e-14.
- Pure coordinate perturbation h=Lie_xi g, xi^r=(1-u^2)/r: max2.48e-14.
  This includes an r/u off-diagonal term, exercising more than the Kerr pattern.
- Known static correction: Ricci source reproduced to2.02e-16.
- Linearity on a combination of arbitrary and gauge perturbations: max2.49e-14.
- Complex steps1e-25versus1e-20: maxdifference2.23e-14.
- Non-null arbitrary perturbation compared to centered differences: final
  maximum difference1.31e-8, below unchanged absolute tolerance1e-7.

The centered-difference check initially FAILED near the spin.99 hole. Errors
at eps1e-3,5e-4,2.5e-4 were.00205755,.000514362,.000128589, consistent with
quadratic truncation. Extending to2.5e-5and2.5e-6 reduced the error to1.28581e-6
and1.30259e-8. The report retains the initial failure and all steps. Farther
out, roundoff eventually dominates; smaller steps do not always improve error.
No tolerance was loosened. No failure is interpreted as physical deviation.

Null tests and static-source recovery exercise distinct mathematical properties,
but share the local tensor assembly. This is bounded implementation validation,
not an independent scientific confirmation. Only sampled coordinate-component
errors are checked; horizon/axes/infinity and general time dependence are absent.

## Unfinished Global Problem

This operator can evaluate columns of a stationary metric-response matrix,
but it does not remove diffeomorphism/parameter degeneracies. Matching the
paper's four-function ansatz requires an explicit coordinate-gauge map from
the static areal-radius regression. In particular its common rr/angular H3
is not the gauge used by the stored static solution. The spin0limit also
degenerates the H2 t/phi factor and needs explicit treatment.

Next derive that static gauge transformation and the associated asymptotic
mass/time and horizon conditions. Then test constrained operator rank and
boundary residuals before a small rotating collocation pilot. Do not simply
invert the unconstrained interior operator or impose arbitrary coefficient
zeros that alter the physical mass/spin. No new QNM, metric solution or fit.

## Replay

    env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_linear_metric_operator.py --verify

Report at `data/derived/sgb-linear-metric-operator-v1/report.json`; static
source/solution hashes retained. Existing system NumPy/SymPy; no installs.
Broad goal incomplete; observational holds and heavy-field falsifications intact.
