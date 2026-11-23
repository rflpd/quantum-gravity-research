# Lapse quadrature after the preserved spacing failure

The strong-form lapse-source-v1 report failed the unchanged 2% refinement
gate: grid change50.217%. Preserve its script/report/tests. Source, time
and box changes were smaller; the thin probe had only13 or19 rows.

Use an analytically equivalent y-integrated weak form, with no changes
to source, ell, probe, configs or thresholds:

    integral g delta L G
      = integral F*[g_y G_y-.5*(g_yy G+g G_yy)]-.5*F_xx*g*G.

Compact smooth y support removes endpoint terms. This removes F_y and
F_yy from sampled quadrature; FFT differentiates the smooth adjoint heat
field g instead. Keep F_xx analytically, avoiding x integration by parts.
Independently test weak versus strong forms by adaptive y integration.
Repeat all original source, spacing, box and time controls, retaining
the same2% gate. No inference about covariance or full lapse charge.
