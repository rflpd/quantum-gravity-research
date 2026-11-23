# Frozen oman rotation-law diagnostic

Use only existing nuisance-v1 zero and oman +/-1,+/-0.5 native-scale
outputs. Verify saved hashes, finite rows and unchanged non-residual fields.
Extract radian scale from exact native.tsv. No new integration or step tuning.

For r(theta)-r(0)=a*sin(theta)+b*(cos(theta)-1), full-step odd/even responses
predict half-step responses by multiplying respectively sin(s/2)/sin(s)
and sin(s/4)^2/sin(s/2)^2. Coefficients are determined solely from +/-1;
hold out both +/-0.5 outputs. Whiten by original errors.

Require norm(predicted-observed odd)/norm(observed odd)<=0.01 AND the same
separate criterion for even. Zero denominator is failure. Report full-vector
differences, max ns discrepancy, both ratios and reconstructed plus/minus
predictions. Thresholds are local screening heuristics, not rigorous bounds.
No fit to data or historical mismatch, no extra polynomial/harmonic terms.
Preserve failure. A pass is local support for geometric curvature, NOT a
global sinusoidal model or a replacement full-nuisance qualification.
