# Decay Weighting Diagnostic

## Controlled Experiment

Use the existing 576-point training grid with the equation-derived asymptotic
constraints. Assemble 35 NEW validation points, including x=0.003 and0.999,
with both angular signs. Eight worker processes build the fresh cache.
Run degrees14/18 and18/18 under three weighting schemes, each with and without
unit-column-norm equilibration (12 fits total).

The original scheme is component-RMS scaling. The two alternatives first apply
asymptotic flat-frame factors and multiply all frame components by r^2 or r^4,
then use component-RMS normalization. For component order
tt,tphi,rr,uu,ru,ur,phiphi,phit, the frame factors are

    1, r*sin(theta), 1, 1, r/sin(theta), sin(theta)/r, 1, 1/(r*sin(theta)).

These are asymptotic factors, not an exact local Kerr tetrad near the horizon.
The r^4 scaling is motivated by leading scalar stress decay, but remains a
numerical weighting choice, not a physical error bound. Report every scheme
against the SAME r^4-frame validation metric as well as raw component errors.
Column equilibration divides each matrix column by its norm, solves, and maps
coefficients back; it is a numerical control, not an extra boundary condition.

## Results

Un-equilibrated18/18 fits:

| Scheme | Condition | Free asymptotic scale | Fresh raw max | Fresh r^4-frame max |
| --- | ---: | ---: | ---: | ---: |
| Component RMS | 2.354e10 | 3.128349 | 2.690e-4 | 20.7425 |
| Frame r^2 | 3.798e8 | -1.114077 | 2.151e-4 | 0.123794 |
| Frame r^4 | 1.455e6 | -1.118756 | 1.953e-4 | 0.00106526 |

All fits retain full column rank. Equilibration lowers the18/18 r^4 condition
further to1.086e6 and changes the sampled fields by at most1.389e-12; its largest
second-derivative change is1.025e-9. The original component-RMS field change
under equilibration is1.189e-6, far smaller than its multi-unit disagreement
across radial orders. Thus plain column scaling does not cure the original
instability, whereas changing radial weighting materially changes the optimum.
This points toward weighted truncation-error amplification, not merely a
floating-point solver failure; a rigorous decomposition is not yet established.

With r^4 weighting,14/18->18/18 changes the free scale from-1.11875343 to
-1.11875553. Maximum field change is2.160e-6. However, r/u derivatives change by
1.049e-4/3.490e-4 and rr/ru/uu by0.02134/0.03835/0.02981. This fails to establish
derivative convergence. The near-boundary fresh residual remains finite and
non-negligible; no global or horizon regularity conclusion follows.

## Interpretation

The previous component-RMS objective severely undercontrolled the outer-region
equations in this discretization. Decay weighting gives a substantially better
conditioned and radially more stable diagnostic candidate on these tests.
Raw errors alone would have hidden the difference: all18/18 raw maxima above
are of order10^-4 while scaled discrepancies span four orders of magnitude.

Do NOT call this a physical result or certified error reduction. All weights
were compared during development, and the freshly tested grid is now a
development set. The chosen asymptotic frame is only approximate near the hole.
All coefficients and controls remain DIAGNOSTIC_ONLY.

## Reproduction And Next

`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_rotating_decay_weights.py --verify`

Numerical replay uses atol1e-10,rtol1e-8 with exact metadata/hashes. It refits
the hashed training/fresh caches without rebuilding their tensor entries.
Artifacts: `data/derived/sgb-rotating-decay-weights-v1/`.

Next increase ANGULAR degree at fixed radial order with the better-conditioned
r^4 scheme, retain r^2 and row-norm sensitivity controls, and evaluate derivative
stability on denser points near horizon and axis. Inspect where derivative
differences peak before increasing radial degree again. No new physics,
qualified rotating metric or ringdown inference.
