# Weak Initial Constraint Inverse

The direct Htt volume integral in the original protocol is retained as
failed. Its192-point spatial quadrature does not resolve cancellations;
source refinement alone does not fix that. The exact kernel differential
equation, delta normalization and asymptotic tests pass.

Test the SAME observable and finite domain using one integration by parts:

```text
q(X)=integral_domain (grad_E K.grad_E q+2Kq/z^2) dzdx
     +integral_bottom q K_z dx.
```

For the reflected observer outside the source domain the right side is
zero. For the Dirichlet wedge image use the difference of the two kernels.
This uses the analytically established tau_nn=alpha Lq and source C-infinity
regularity; it is a weak-source inverse test, not a successful numerical
integration of the archived strong source. No averaging, source change,
coefficient fit or boundary deletion is allowed.

Use the same two original-fold points, the same Duffy domain and errors,
with(order,source,epsilon)=(96,256,.03),(128,256,.03),(192,256,.03),
(192,384,.03),(192,384,.015). Keep relative1e-6 for full and Dirichlet
reconstruction/refinements, absolute1e-7 for reflected zero/refinements.
The128to192,256to384 andepsilon changes are tested separately. Preserve
any failure. This does not claim full causal kernel or contour completion.
