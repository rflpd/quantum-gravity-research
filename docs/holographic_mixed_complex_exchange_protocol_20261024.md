# Complex four-leg exchange: prospective adapter check

2026-10-24. Implements only the GO task in the independent
[contour review](holographic_mixed_interacting_contour_review_20261024.md).
Freeze this protocol and implementation before evaluating F1. Existing
amplitude, source, theory and prior reports remain unchanged. Output
data/derived/holographic-mixed-complex-exchange-v1 must not exist.

Use D=1.5,H=1,alpha=pi/4,T=1 and exactly these independent source tuples:

```
((.2,.1),(.7,1.2),(1.1,2.4),(1.6,4.0)),
((.4,.8),(.9,3.1),(1.3,5.2),(1.8,2.0)).
```

Each is evaluated at s=0,+.3,-.3: six physical configurations, not a
source quadrature. Geometry uses the review's four signed thermal angles,
opposite chiral boosts and independently integrated leg labels. Obtain
L_U,L_V by summing individual continued denominator logarithms. The
proven support permits principal logs for each denominator, not an
unexamined reset of logs of products or quotients.

Before any F1 value, enforce:

- Raw chiral flow ratios have opposite signs, error<1e-12.
- Chiral and thermal-denominator cross-ratios agree<1e-11relative.
- Their denominator identity agrees<1e-11relative.
- Free four-point Wick sum agrees with the normalized F0 interface
  for the same four independent legs to1e-11relative.
- All denominator, angular and Mellin phase bounds from the review hold.
- A deliberately same-direction antichiral boost fails the raw-position
  check by at least1e-3 for nonzero s.

Reject log arguments outside |Im L_U|<2pi,
|Im(L_U-L_V)|<2pi and |Im L_V|<2pi. Reuse the unchanged kernel;
preserve complex values of each of three channels. The explicit pole
uses 2D^2[L/tanh(L/2)-2] with its even Taylor series for |L|<1e-3.
Theory parameters are fixed, not user-overridable.

For each configuration use three grids: base512/.04/10/.25,
refined1024/.03/12/.25, shifted512/.04/10/.30, denoting pole count,
frequency step, extent and contour. Up to32processes, one numerical
library thread each;18jobs need at most18workers. Save logs, geometry,
all complex channel values and all input/case hashes. Preserve failures.

After all geometry gates pass, interacting gates are:

- Base/refined and base/shifted F1 differ<1e-8absolute.
- Signed-s values are conjugate within1e-10absolute.
- s0 is real within1e-10 and agrees with a separate composition of
  existing positive-U,V seed calls within2e-9absolute.
- Transported-log crossing covariance differs<1e-8absolute.
- At least one signed-s F1 imaginary part exceeds1e-5, detecting
  accidental real projection in these nonsymmetric configurations.
- Existing primary z=.3 F1 agrees within2e-9 with its archived report;
  no repeated primary entropy integration.
- Inputs unchanged; invalid log-phase inputs are rejected.

Scalar replay: recompute one base-grid complex configuration using
math.fsum over real and imaginary inverse summands, then compare all
three channels within5e-12absolute. Recheck all case/input hashes.
No positive-real error budget is assigned to complex points. The two
grids and contour are diagnostics, not certified intervals. Before any
finite-T Q1 integration, derive evaluated phase-sensitive frequency/
mesh bounds, a modular-tail constant and a feasible four-leg smearing
method. Formal tree convergence is not a finite-G derivative theorem
or an independent gravitational bulk reconstruction.
