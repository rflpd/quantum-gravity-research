# Independent integration of the two failed Jacobi refinements

September 30, 2026. The original report and changed-initial-mesh diagnostic
both retain failures. One of two changed-mesh cases converges, but the
other develops intervals below2e-10 with residual spikes around3e-7.
Coefficient stability is not enough to waive those failures. This next
check uses a different numerical method on exactly the same two cases.

For W_u=U*J*W+V*f+U*b, integrate a6-by8 transfer block
G=[T,B,C] over each of16 equal subintervals of u in[-1,1], with
G(left)=[I,0,0]. Its equation is G_u=U*J*G with f added to column6
and U*b added to column7. Then W(right)=T*W(left)+B*V+C.
Solve the resulting linear matching system for all endpoint W values
and common V, using six endpoint position constraints and the linearized
unit norm. This is multiple shooting with DOP853, not another initial
mesh for the collocation code.

Freeze rtol1e-12,atol1e-14 for each transfer integration; Gauss32 per
interval for A1,A2. Refine independently to24 intervals, to rtol2e-13/
atol2e-15, and to Gauss48. Initial cases lambda=.0005,.001, A64,inward,
zcut.001 remain unchanged. Add a constant-profile BTZ control lambda0.
Compare against the independent50-digit static coefficients to1e-9.

Require every integration success, matching boundary residual<1e-9,
linearized norm<1e-8, A1=2V within1e-8, and coefficient refinement<1e-9.
Audit W's derivative independently with a five-point finite difference
at four interior positions per segment (h1e-5), requiring absolute ODE
residual<1e-6; record its value, not just its pass/fail. This finite
difference diagnostic is not a uniform1e-11 collocation-error bound.
Compare coefficients to retained collocation outputs within1e-9,
report conditioning and transfer nfev. Reconstruct refined q1/q2 with
the replacement values and all three unchanged responses explicitly.

No original gate is relabeled passed. A successful independent method
would corroborate the physical coefficients despite the adaptive solver
failure, not establish its precise floating-point root cause. Keep the
same source assumptions and claim boundaries, archive reports exclusively,
pin dependencies and replay exactly. Stop this numerical diagnostic after
this alternate-method check, successful or not; use its outcome to select
the next scientific action rather than escalating grids indefinitely.
