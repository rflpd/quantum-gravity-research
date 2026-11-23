# Original-source radial constraint protocol

2026-10-24. The synthetic radial controls have passed. This separate pilot
tests the actual capped heat/radial source, including preparation stress,
before interpreting the radial tail as its full Einstein solution. It
does not evaluate the integrated response pairing or entropy.

Reuse the frozen refined source with source order8, x momentum order12
and cutoff48, y momentum order16 and cutoff512, radial-kernel order36,
cap transition64, heat width0.16 and normalized radial profile width0.04,
upper support0.4. No periodic extension is used. These are finite-point
continuous-Fourier quadratures, not a globally L2 numerical representation.

At (z,x,y)=(0.06,0.1,0.4) inside the collar and (0.6,0.2,0.35) outside,
reconstruct all three normal source components from spatial stresses:

```
Tzi(z)=z integral_z^infinity div_X(T_spatial)_i(t)/t dt,
Tzz(z)=integral_z^infinity tr_X(T_spatial)(t)/t dt
       + (1/2) integral_z^infinity (t^2-z^2) div_X div_X(T_spatial)(t)/t dt.
```

For each diagonal scalar leg phi with m2=-3/4 and coefficient c=-sqrt(2),
the spatial moments used on the right are computed from analytic Fourier
derivatives, not differentiation of the preparation tensor:

```
tr_X T = c[-phi_z^2-m2 phi^2/t^2],
div_X T_i = c[phi_i Delta_X phi-phi_z phi_zi-m2 phi phi_i/t^2],
div_X div_X T = c[(Delta_X phi)^2+grad_X phi.grad_X Delta_X phi
                  -|grad_X phi_z|^2-phi_z Delta_X phi_z
                  -m2(|grad_X phi|^2+phi Delta_X phi)/t^2].
```

Sum these over the original source weights. The independent left side is
the original canonical bulk stress plus the original U,V,W preparation
tensor with tail order36. The preparation has zero spatial components.
Its omission is a negative control inside the collar. Both are zero in
that sector above the upper radial support.

Use Gauss-Legendre orders12 and20 per radial panel with edges selected
from z,0.2,0.4,0.8,1.6,3.2,6.4,12.8 above the observation. Integrate the
last tail by t=12.8/u, u in(0,1). For t>0.4 reuse the exact multiplier
P(t)=exp[-p(t-0.4)]P(0.4), P_z=-pP. This follows from the original
kernel, not a change of radial source. Four independent jobs, one numeric
thread per job. Predeclared checks:

1. Direct vs reconstructed normal vector relative error below5e-4 for
   both resolutions and both points (floor1e-14 in the vector norm).
2. Coarse/fine reconstruction change below2e-4 at each point.
3. Original spatial moments agree with the independently assembled direct
   spatial stress trace below1e-10 at both points.
4. Original source inverse discrepancy below1e-5 in heat-peak units.
5. Omitting the preparation fails by more than1e-3 inside the collar;
   outside the collar its tensor is exactly zero.
6. All finite values and frozen input hashes are retained.

Any failed check remains failed and is diagnosed in separate artifacts.
Write exclusively to data/derived/holographic-bulk-radial-source-v1.
Sampled agreement does not certify global source accuracy, the Hilbert
construction, a physical modular contour or regulator removal.
