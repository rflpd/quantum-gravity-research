# Conditional mixed QES and stationary surface coefficient

2026-10-24. Frozen before this second-stage pilot. The first metric pilot
is terminal with14gates passing, all Einstein components checked, and an
independent scalar replay passing. Its separate analytic review is still
in progress when this protocol is written. Preserve that distinction.
This calculation uses the qualified canonical leading matter derivative
and the actual mixed metric; its interpretation remains conditional on
the stated common free-algebra and entropy shape prescription. It does
not prove a nonlinear state/shape/G limit or complete entropy.

## Equation and endpoint prescription

In the same areal gauge and null frame, set
F(Y)=fhat_p(Y)+4s_p(Y)=fhat_m(Y)+4s_m(Y). The previously reviewed normal
Jacobi equation is J u=-2F, J=1-partial_Y^2, with vhat^p=vhat^m=u.
The coefficient of epsilon^2 G in the difference from the SAME functional
at fixed X0 is

```
u(Y)=-integral_R exp(-|Y-z|)F(z)dz,
C_on=(1/4)integral_R F u dY
    =-(1/8)integral_R(u^2+u'^2)dY.
```

This is a gauge-specified, shape-dependent coefficient. The fixed-X
second metric/state, counterterm and gravitational-entropy terms have not
been computed. They are not zero or optional. The number is not directly
a boundary relative-entropy coefficient or the selected pure-source
graviton contribution, and must not be added to a complete boundary answer.

Compute F on a master grid Y=0,.025,...,12 and reflect the exactly even
state/geometry. Use global-mode horizon flux with64 affine quadrature
nodes and mode cutoff24, source time96. This representation was checked
against the independent boundary-source flux in the preceding pilot.
Cross-check its six retained Y points against the frozen finest source
values to relative2e-8. Metric force uses compact radial quadrature96.

For each state (T1,2,3,4, exact-primary control) solve on the five grids
(L,h)=(8,.1),(10,.1),(10,.05),(12,.05),(12,.025). Outside[-L,L] set the
FORCING to zero, then use the whole-line Green function. Do not impose
u(+/-L)=0. The continued solution has tails
u(Y)=u(L)exp[-(Y-L)] at the right endpoint and the reflected left tail.
Its omitted exterior contribution to integral(u^2+u'^2) is exactly
u(-L)^2+u(L)^2 in this truncated-forcing problem.

Interpolate F by a cubic spline. Evaluate left/right exponential
convolutions by interval recursion, with8point Gauss integration on each
small interval. Then u=-(left+right), u'=left-right. Use composite Simpson
integration for coefficients and refinement checks. Save all profiles,
solutions, derivative arrays, weights, intermediate convolutions and
truncation metadata. These are numerical approximations, not enclosures.

For the underlying untruncated fields, fhat=O(exp(-3|Y|)), s=O(exp(-4|Y|))
and u=O(exp(-|Y|)); their area and matter endpoint terms vanish. These
estimates justify convergence of the written leading variational
functional, not ordinary differentiability of arbitrary finite-p entropy.
The compact-profile entropy argument can define its leading distribution;
extending it by these integrable weights is an explicit perturbative
prescription, not an unproved assertion of a simultaneous nonlinear limit.

## Independent checks and gates

1. Compare coefficient and u(0) between the finest two mesh sizes and
   between L10/L12 at h=.05 to relative2e-5. Compare L8/L10 at h=.1 as
   retained tail evidence. Use no fitted asymptotic displacement constant.
2. At the finest grid check the Jacobi equation using an independent
   five-point second difference away from two boundary nodes; require
   relative2e-5 against the source norm. Check the exact matched Robin
   relations at both ends to1e-12. These are not finite Dirichlet walls.
3. Compare C=(1/4)integral Fu, -B_full/8, and the off-shell functional
   B_full/8+(1/2)integral Fu to relative2e-5. Retain separate geometric,
   metric and matter pieces; their sum, not any one piece, is stationary.
4. At the finest grid for every state, compare the metric term to the
   direct normal-graph length variation from the metric argument. Use
   steps1e-3 and5e-4; the smaller-step discrepancy must be below2e-5.
   The finite-interval identity is M=integral f_n u+[hhat_ne u]. Keep
   that endpoint term explicitly before subtracting it for the fixed-end
   integrated functional. Include the exact exterior Jacobi B tail.
5. A deliberately matter-only convolution F_wrong=4s must differ from
   the combined displacement by relative1e-3 in at least one state.
   It is a negative control, not an alternative physical QES prediction.
6. Use at most32 worker processes with numerical-library threads1.
   Freeze script/protocol and prior metric/null-force reports. Refuse to
   overwrite data/derived/holographic-mixed-qes-v1. Replay saved profile
   and solution sums independently using scalar arithmetic, checking all
   frozen hashes. Preserve failures before any changes or additional runs.

No extra refinements after the prescribed gates pass. The separate review
must be integrated before describing this as a reviewed physical input.
