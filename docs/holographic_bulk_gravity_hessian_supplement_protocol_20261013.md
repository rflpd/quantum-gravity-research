# Exact trace-free control supplement

The original gravity-hessian-v1 report is retained as FAILED: its strict
monotone step-refinement gate fails on the tracefree row. That row has
relative errors 5.34e-43,8.65e-42,3.32e-41 at50 digits, while both other
rows decrease with step. No original threshold or artifact is changed.

Hypothesis to test before interpreting the failure: for the entire frozen
tracefree family b=-a, sqrt(det M)=1 and the reduced gravitational action
is exactly constant+integral a'^2/(8pi*z). A centered mixed difference
therefore has no truncation error at any nonzero step. Verify this
algebraically and reevaluate the unreduced action at80 decimal digits.

Frozen supplemental gates: exact symbolic quadratic identity; all five
original gates other than step_refinement remain true; both nontracefree
rows have strictly decreasing errors; all original tracefree errors <1e-35;
all new80-digit tracefree errors <1e-60. Retain action values and hashes.
This supplements and diagnoses the original failed report; it does not
turn its all_gates_pass field into true. No full action/entropy claim.
