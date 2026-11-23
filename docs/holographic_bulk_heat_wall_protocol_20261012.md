# Heat-regulated wall source and global compatibility: protocol

Previous turn made verified progress: actual-source local radial metric and
independent derivatives passed. This batch addresses source support and
zero-momentum constraint compatibility, not another local metric grid.

Define g0=zeta^2 gamma, ell>0 fixed in g0 units, H=exp(ell^2 Delta_g0/2).
Candidate source W=lambda/sqrt(2) integral sqrt(g0) J(H O_zeta)^2,
with the same heat operation on the reference subtraction. This defines a
new finite-cutoff prescription whose removal/state map must be checked;
it is not assumed equal to the earlier ring split. Work only to first
order in lambda. It smooths tangential legs but does not settle normal
contacts, all bulk vacuum divergences or interacting renormalization.

Derive interior kernel Fourier transform sqrt(2*pi*z) exp[-|k|(z-zeta)]
exp[-ell^2 k^2/2], canonical wall stress and its zeroth/first spatial moments.
Tangential smoothing commutes with the interior scalar equation. Approach
the wall only after smoothing the interior kernel; do not set its pointwise
unsmoothed wall value to zero before taking the distributional limit.

Checks fixed before production:
1. Gaussian/Parseval closed integrated normal stress and flux first moment
   versus independent real-space quadrature at zeta=.04, ell=.16,.08,.04.
   Radial compactification r=ell*t/(1-t), Gauss orders128/256;
   relative error and refinement <1e-7.
2. Zero-momentum gravitational compatibility tau0=32*pi*M, tau0=-16*pi*
   zeta*integral Tzz, M=integral x T_zx. Relative residual <1e-7.
   This is necessary compatibility, not the full global physical solution.
3. Actual compact source and both reflections: Jtotal quadrature192/384
   versus256/512, plus full wall stress at (.2,0) and
   (-.30361186526521566,-.7464844613185884), including a point on source
   support. At all three ell, relative tensor/source differences <1e-7.
4. Covariant heat metric variation: noncommuting 7x7 periodic-grid
   half-density Laplacian, smooth nonconstant symmetric metric perturbation,
   Duhamel/Frechet derivative versus finite differences1e-4,5e-5.
   Relative heat derivative and source-functional derivative error <1e-6;
   error decreases or both are <1e-8. Omitting heat variation must change
   the derivative by relative >1e-3. This is a finite-dimensional algebra
   control, not a continuum UV or quantum-reference calculation.

Store exclusive-create report with immediate provenance, all targets and
refinements; run full fresh replay. No gate changes after production.
Keep the minimal canonical stress, radial contacts, source measures and
reference metric variation. Do not equate a passed moment test to global
regularity, physical boundary selection, entropy or discovery.
