# Independent Integral Check of the Pulse Response

Frozen before this audit executes, September 30, 2026. The main response
report has passed its declared numerical checks. Do not change that report
or its protocol. This audit targets the linear wave propagator through a
different integral formulation; it is not an external scientific review.

Set psi=sqrt(X0)*q. Verify algebraically that its vacuum equation is
psi_uv+W*psi=0, W=X0_u*X0_v/(4X0^2)-X0_uv/(2X0). Solve its Volterra
equation with composite trapezoidal cumulative integrals on N=256 and512,
fixed-point tolerance1e-13, maximum30 iterations. Reconstruct first
derivatives by differentiating that integral equation, not by finite
differencing the main script's wave grid. Integrate the mixed Y and X
sources with the same independent nodal quadrature. Compare both endpoint
X responses to the main diamond calculation within1e-5 and demand decreasing
discrepancy with refinement (allow1e-10 roundoff slack).

Use the stored full nonlinear amplitude pair to cancel its leading a^2
error by Richardson extrapolation (4*R(.01)-R(.02))/3. Report, rather than
fit, its difference from the mixed calculation. Do not claim new physics or
an independently established quantum kernel. The audit may import the
specified vacuum geometry and source pulse; it must not import the main
linear solver or its mixed-source integration routine.
