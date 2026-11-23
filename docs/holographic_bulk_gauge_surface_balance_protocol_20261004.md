# Finite Actual Source Gauge Balance

October 4, 2026. Supplement frozen after the gauge-source report, before
the actual finite-region transformation calculation. No earlier input
or result is changed. This is a smooth bare EH test, not a full contour.

Use the actual compact preparation on t=0, the existing finite shell
1.05<=r<=2.5, -2<=Y<=2, and k=-3G/sqrt(2). Set
h=kH[F], h'=h+Lie_V g=-kgF, V=-k grad F/2,
q=Lie_xi F, zeta=-k grad q/2, B'=Lie_xi h'=-kgq.

Test the complete identity

```text
Omega(h',B')-Omega(h,Lie_xi h)
 = - integral_boundary chi_zeta(h) + integral_boundary chi_V(B')
   - integral_Sigma zeta.T_h + integral_Sigma V.T_B'.
```

Use full five-term P contractions for the volume currents, independent
surface quadratures for all four directed faces and explicit contractions
with T_h=kH[F]/(16piG), T_B'=kH[q]/(16piG). Neither sourced leg is a
vacuum Einstein mode. Never set the matter contractions to zero.

Use shell quadrature orders16,24,36 and actual source64x128. Require the
final normalized residual below1e-6, final quadrature change below1e-6,
and nonzero second-charge contribution above1e-12. Separately compare
source40x80 and64x128 at order36; require1e-6 relative agreement for every
nonzero aggregate. Test that dropping source terms or the second surface
term fails1e-6. If a gate fails preserve it; do not tune any coefficient.

The exact symbolic gauge-source identity supplies the continuum argument.
This quadrature checks the actual original wedge coordinates, all finite
slice boundaries and source contractions. It does not implement the
unprojected causal fold, corner distributions, matter-state Berry form,
or the physical selected modular diagram.
