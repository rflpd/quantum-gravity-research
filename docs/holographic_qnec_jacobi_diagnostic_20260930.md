# Jacobi refinement failure diagnostic contract

September 30, 2026, after the frozen main batch. The original report is
retained with its failed BVP gate. Two A64 inward responses, lambda=.0005
and.001 at tolerance1e-11, exhausted their 30000-node allowance. Their
maximum collocation residuals are about2e-7 despite small norm/identity
errors. These are numerical failures, not quantum-gravity violations.

Do not enlarge an unrestricted grid or relax the tolerance. For exactly
these two cases, recreate the original 401-point initial mesh and inspect
the worst residual interval and minimum mesh spacing. Then try a different
601-point initial mesh at the SAME tolerance1e-11 and node cap30000.
This is a diagnostic after seeing failure, not a preregistered passing
result or a replacement of the original report.

Require status0, maximum reported collocation residual<=1e-11 and the
same norm/endpoint/metric-amplitude identity controls as the original
contract. Compare A1,A2 and A1' to the retained values at1e-9 absolute;
report differences without substituting them silently. If a changed
initial mesh converges, recompute the affected refined q1,q2 transparently
using the two replacements and three unaffected responses, with all
hashes linked. This diagnoses sensitivity of the refinement solver, not
a proof of uniform physical control. Preserve failures even on replay.
