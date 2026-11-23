# Radially Regulated Actual-Source Metric Contraction

Choose the explicit half-line radial smear w_e(s)=exp(-s/e)/e for s>0,
holding e and radial coordinates fixed under uniform boundary Weyl scaling.
For the Dirichlet scalar and O=sqrt(2pi)partial_s psi, the smeared positive
covariance is C_e(p)=pi/[e(1+ep)^2]. Its contact is pi/e; the subtracted
part is -pi p(2+ep)/(1+ep)^2, tending to -2pi p. Check independently
against the positive radial sine-mode integral before using it.

At gamma=e^(2sigma)delta, the transported covariance is C_e(e^-sigma p).
At fixed scalar O, the explicit source response is heat+2Tr(S C_e),
where heat=-ell partial_ell Tr(S C_e) with C_e fixed. The physical
scalar-coordinate covariance response is Tr S[-p C_e'-2C_e]. The2T
terms cancel only after both pieces are included. The declared covariant
identity-contact reference derivative is (pi/e)*heat_identity, not that
quantity plus another2T. Subtract it once. This is not subtraction of
the whole geometry-dependent covariance.

Use actual source_grid ket weights and cap filter, ell=.16, full plane
Fourier integrals truncated to k in[0,48], q in[0,128], with factor8 for
two caps and the two even momentum folds. Stable Gaussian-tail erfcx
plus short cap transition computes the Fourier profile. Vary ell by
exp(-sigma), sigma=+/-1e-4 for heat derivatives and the independent full
finite-family covariance derivative. Radial widths .08,.04,.02.

Coarse source48, transition128, q band orders16/64/64/64 on0/1/16/48/128,
k orders24/96 on0/1/48; fine source64, transition192, q24/80/80/80,
k32/128. Require relative response change<1e-5, mixed metric derivative
error<1e-6, split cancellation absolute error<1e-9, radial spectral
error<1e-10, and omission of covariance relative error>.01.

Finite q/k cutoff errors are not certified by these refinements. The
radial smear is explicit and distinct from compactly supported radial
smears in older notes. This computes one uniform product-metric direction,
not arbitrary bulk geometry, general boundary forcing or a physical scheme
selection. Additional local UV finite-part subtraction is NOT applied here.
