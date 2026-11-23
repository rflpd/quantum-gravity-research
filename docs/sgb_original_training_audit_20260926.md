# Original Training Precision Audit

## Selection and Method

Previous batch made progress by falsifying convergence of the fixed-coverage
radial sequence. This batch audits the old double training equations before
deciding whether a full high-precision cache rebuild is justified.

For the retained covered radial30/angular30 fit, select the top6 training points
by maximum frame-scaled component residual, the top6 after fixed component-norm
normalization, and six prespecified controls: indices0,35,864,899,1692,1727.
Their union has16points; no holdout participates in selection. The selected
indices and input/code hashes are retained in the report.

At each point, compare original double evaluation with successive changes:
MP contraction of cached operator against frozen double jets; HP operator
action; HP source; HP spectral jets. Signed differences telescope back to the
original-minus-final residual. Component maxima do not themselves add.
Geometry uses the same binary64 r; perturbation jets use stored x, while the
scalar uses rp/r. No refit or horizon-profile correction is performed.

Script: `scripts/sgb_original_training_audit.py`.
Report: `data/derived/sgb-original-training-audit-v1/report.json`.
Twelve audit workers;90/110digit action/source variants with different steps.

## Findings

All top-ranked points lie at x=.010262,.016545 or.022800: the far-field edge,
not the horizon. The largest frame-scaled training residual is index30,
x=.010262352136580832,u=.9346353082573287 (the report retains exact coordinates).
Its original maximum3.064800e-7 becomes3.065449e-7 under HP spectral evaluation.
At that point the contribution maxima are:

- Contraction order:1.519191e-11.
- Operator assembly:6.117656e-11.
- Source evaluation:5.325648e-15.
- Spectral evaluation:9.124208e-12.

Other high-residual examples persist similarly: index29 changes2.383500e-7
to2.383444e-7; index27 changes1.696891e-7 to1.697215e-7. Direct arithmetic
errors do not explain these large selected residuals. At the largest-operator-
error selected point, index33, that contribution is3.478353e-10 against a final
residual1.488888e-7. Interior and near-horizon controls are also retained.

This is a negative diagnosis of *direct evaluation error at selected fixed-fit
points*. It does not bound amplification of assembly noise through the solve,
prove every old row accurate, or exclude conditioning/truncation/boundary leakage.
A full HP refit could still differ, but this audit alone does not justify it as
the next cure. High precision of residual evaluation is not high precision of
the fitted coefficients.

## Verification and Next Test

Initial run and complete numerical replay pass. Final residual strings agree
at50 saved digits between90/110digit variants at all16points. Historical fit
replay failures and nonconvergence remain unchanged.

Next examine far-field/asymptotic behavior of the retained radial22/26/30 fits:
audit leading boundary coefficient defects and angular derivatives in high
precision, then scan residuals toward x=0 at fixed angles without refitting.
This tests whether the observed far-field excess scales like boundary leakage
or persists as an interior approximation error. Do not assert either explanation
before those checks, and do not tune more training points to the held-out score.
No qualified metric, ringdown prediction or new physics established.
