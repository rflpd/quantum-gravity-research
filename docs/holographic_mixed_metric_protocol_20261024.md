# Mixed metric and force verification protocol

2026-10-24, frozen before the pilot. Inputs and conventions are in
holographic_mixed_metric_argument_20261024.md. No fitted parameter or
replica target enters. Refuse to overwrite output
data/derived/holographic-mixed-metric-v1 and preserve failed reports.

1. Evaluate T=1,2,3,4 and the pure primary CONTROL at t=0,.17,.3 and
   r=.2,.8,2,5:60 points. Source time quadrature96, mode cutoff24;
   compact radial quadrature64 and96, plus mode cutoff16 control.
   Independent jobs use up to32 processes, six BLAS/thread variables1.
2. Construct all metric time/radial jets from stress integrals and local
   radial derivatives. Use the existing full metric-jet Ricci helper to
   compare all physical3D linearized Einstein components with8pi T^a_b.
   Require relative1e-8; complex-step sizes1e-25/1e-20 must agree within
   relative1e-10. A real centered step1e-5 must agree within relative1e-6.
   Use denominators max(norms,1e-12). Separately compare the integral's
   a_t with -16pi r A T_tr, using the whole stress normalization as a
   floor so symmetry zeros do not create relative divisions by zero.
3. Radial64/96 and mode16/24 metric changes must be relative1e-8.
   Check the full primary a,b,h against the known expressions to1e-10.
   Integrate the total mass over u in[0,1] independently at every T/time;
   compare a_inf=-8 sum omega|c|^2 to relative1e-9. Do not set a_inf=0.
4. Evaluate fhat at Y=0,.5,1,2,4,6 for all five states. Compare radial
   quadratures64/96 and the analytic primary potential insertion to1e-9.
   Retain the full radial/source arrays and force components for replay.
5. For each state evaluate the compact-probe metric length derivative
   with u(Y)=exp[-1/(1-(Y/2)^2)] on|Y|<2, zero elsewhere. Use transverse
   quadrature64/96, central steps1e-3 and5e-4. Compare the smaller-step
   direct normal-graph derivative with integral f_n u dY to relative2e-5;
   transverse refinement below1e-7. Retain both step results and summed
   weights. This checks metric shape force without assuming stationarity.
6. Record a negative control dropping h_tt from the complete metric jet;
   it must change at least one full Einstein residual by relative1e-3.
   Record time variation at finiteT and avoid interpreting reflection
   symmetry at t0 as stationarity of the full state.
7. After terminal completion, independently replay radial-potential and
   compact-profile sums with scalar math.fsum, verify all input/output
   hashes, and integrate the analytic review. Convergence and residuals
   are numerical evidence, not rigorous error enclosures or new physics.

Once checks pass, do not refine for extra digits. The full mixed QES and
its surface functional are a subsequent calculation requiring the same
metric force, endpoints, gauge and qualified matter-entropy prescription.
