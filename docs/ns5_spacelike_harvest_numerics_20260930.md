# NS5 Spacelike Probe Numerical Supplement

Frozen before implementation/run on September 30, 2026. This supplements,
and does not relax, `ns5_spacelike_harvest_protocol_20260930.md`.

## Mode Domain

Use continuum energy panels with edges [1,2,4,8,16,32,...,320], with
spacing 16 after 16. There are 23 above-threshold panels, integrated in
p=sqrt(E^2-1). Subgap modes use E=sin(theta) as in the accepted parent.
Coarse orders (subgap,per-panel)=(24,12); fine=(36,18).
Compute coarse B16 and fine B16/B12: 300+450+450=1200 radial jobs,
each evaluated at BOTH receivers and spatial Gauss orders 64/96.
Use DOP853 rtol1e-11,atol1e-13,maxstep.05, up to32 process workers,
one BLAS/OpenMP thread each. Archive the fine B16 unweighted modes and
quadrature data; report compact hashes of all other mode samples.

Evaluate nested squares E,E'<128,192,256,320 from complete panels,
not by cutting inside a panel. These are cutoff diagnostics, NOT full
tail bounds. Do not import the zero-gap, single-receiver exterior estimate
as an error bound on these new local/cross/time-ordered responses.

## Time Ordered Kernel

Let h=.12, G=gA+gB, d=gA-gB. With u=t-t'>0 and s=(t+t')/2-t0,
the upper triangle becomes

```text
F_G(u)=integral[-h+u/2,h-u/2] a(t0+s+u/2) a(t0+s-u/2) cos(G s) ds
T_G(k)=integral[0,2h] F_G(u) exp(-i k u) du
M_T=-2 exp(i G t0) integral dmu [c T_G(omega-d/2)+c* T_G(omega+d/2)]
c=vA vB*, omega=E+E'.
```

Use nested Gauss128/192 for u and s. Tabulate complex T_G at spacing
.0625 on [-8,648], using non-extrapolating cubic splines. Compare off-grid
values to direct192quadrature. Tabulate even a_hat to frequency704 with
Gauss192, compare128 and off-grid interpolation; do not extrapolate.
Require maximum absolute transform interpolation/order defects<1e-8.
Check 2 Re T_G(k)=a_hat(G/2-k)a_hat(G/2+k) independently. Check the
time-ordered expression against a second quadrature in (t,t') triangles
for synthetic complex c and frequencies0,7,80,300 and all five gap pairs;
absolute difference<1e-8. This is an algebra/numerics fixture, not NS5
entanglement.

For each of the three radial/energy bases evaluate all four cutoffs with
spatial96/time192. At fine B16/cutoff320 also evaluate spatial64/time192
and spatial96/time128. Reuse vertices and tabulated kernels, not radial
solutions, for the gap pairs. Compare energy quadratures at each cutoff;
boundary at each cutoff; spatial/time on the largest square.

## Gates and Reporting

Retain the scientific protocol's gates: P and complex M refinement<1e-3
in units sqrt(P_A P_B); boundary/spatial/time differences<1e-5 on that
scale; ordering defect and signed causal correction<1e-3 on that scale.
Apply these to M_AB,M_BA,M_sym AND M_T, not only the shortcut. Additionally
check Q refinement on that scale, positive quadrature weights, finite
mode samples, subgap reflection<1e-10, flux<1e-7, and Jacobian moments
<1e-10 relative. Cutoff drift is reported, not silently accepted as zero.

Recover the pinned parent variance by applying the new vertex contraction
to the PARENT archive and its own temporal transform (identical nodes),
to relative1e-10. New generic radial sampler must match parent samplers
at E=.5,2,30, B12, both spatial orders, to relative1e-9.

Use the stable partial-transpose expression
e_minus=2(P_A P_B-|M|^2)/(P_A+P_B+hypot(P_A-P_B,2|M|));
define it as0 if the denominator vanishes. Compare with eigvalsh on
unequal-noise fixtures. Retain both shortcut and time-ordered apparent
negativities, but neither is a discovery claim. The positivity bounds
apply to the corresponding M_AB/M_BA, not to cutoff-contaminated M_T.

Implement a finite convex mixture of local rotations as a classical
shared-noise null control and check partial-transpose positivity<1e-12.
Document that this is a restricted surrogate only.

Report all failed gates with artifacts retained, then replay exactly even
if the original exits nonzero. Require identical report and array payload.
No new package, no further PDFs, no change of geometry or gap selection.
Unknown full tail/finite-k/perturbative errors remain explicit null entries.
