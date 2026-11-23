# Localized lapse: explicit source variation and reference comparison

At ell=.16 and the existing source, hold scalar J and cap filter fixed.
Use the Euclidean lapse perturbation h_yy=2*F(x,y), h_xx=h_xy=0, with
F=exp(-x^2/(2*.5^2))*exp[-1/(1-(4*y/d)^2)] for |y|<d/4, zero otherwise.
The half-density Laplacian variation is

    delta L=-2*partial_y(F partial_y)-.5*(Delta F).

It is not the conformal variation used in the earlier support example.
For heat time a=ell^2/2, calculate the two explicit heat-leg contributions
to delta Tr(S D), D=sqrt(-Delta), on flat periodic boxes as numerical
approximations to the base covariance. No curved product metric is used
to infer delta D or the physical bulk metric response.

For each ket source b, f_b=chi H_a delta_b and

    delta <f_b,D f_b>
      =2 integral_0^a du <H_(a-u) chi D f_b, delta L H_u delta_b>.

Keep the full actual source quadrature. Bra doubles the ket response
because the probe and background are reflection symmetric. Report both
heat-leg finite-part contribution sqrt(2)*pi*delta Tr(S D) and
reference alternatives; never label this isolated piece total energy.

Baseline: source16x32, box[-3,3]x[-5,5], Nx129 Ny1025, time12.
Refinements: source24x48; Nx193 Ny1537 in the same box; the latter grid
in the enlarged box[-4.5,4.5]x[-7.5,7.5]; time24 on the baseline.
Require each response change relative to baseline <.02 and nonzero
response magnitude >1e-10. These are empirical checks, not uniform
continuum errors. If a gate fails retain it; do not tune the threshold.

At finite radial smear include contact C_contact=2*pi*c_e I separately.
Its covariant identity reference cancels delta Tr(S C_contact) exactly
at fixed c_e for this tangential probe. For C_fp=-2*pi D, compare:
(i) total reference held constant; (ii) fixed scalar bilocal C_ref=C_fp
at the base, transported as U_g C_ref U_g; (iii) prior local UV identity
subtraction plus a base normalization constant. Since W=tr(h)/4=F/2
is supported inside the gap, W chi=0. Prove which reference derivatives
cancel the explicit heat piece and which do not. Do not change the
selected gravitational prescription or equate different off-shell actions.
