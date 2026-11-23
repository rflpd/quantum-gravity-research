# Interior regulator and particular-metric bridge protocol

Freeze before production. Same actual compact source, both reflected caps,
minimal real scalar, G=1, C=3/sqrt(2). Points (.8,.2,0),(1.2,-.15,.1).
Compute decaying R and R' directly from canonical stress integrals using
t=z/v and radial Gauss order32. Independently compute the predicted
gauge-map matrices from F, A=int F/t, B=int(t^2-z^2)F/t using
t=z+u/(1-u), order96. Source grid96x192 throughout.

Predictions: q=C(F-A)I+C Hess B/2 and
q'=C(F_z+F/z)I-C*z*Hess A. Confirm their relative joint-jet difference
from the stress route <1e-7. Compare source64x128, stress radial24,
gauge radial64 and heat4x4 against fine6x6, each with error <1e-7.

Regulator samples (wall,ell): (.04,.04),(.02,.02),(.01,.01),(.02,.04),
(.02,.01),(.02,0),(.04,0),(.01,0),(0,0). The zero-heat implementation
uses the exact interior unsmoothed kernel. Require decreasing errors for
heat removal at fixed wall=.02, subsequent wall removal at ell=0, and
the joint path. Finest wall/joint errors relative to zero reference <.05;
finest heat error <.01. Twelve process workers, BLAS1, fixed ordering.
Check R' independently by centered differences of R at steps .001,.0005;
fine error <1e-6. Omitting the gauge map must leave joint-jet error >1e-3.

Boundary diagnostic at source-free (x,y)=(.2,0): compare gauge-map q at
z=.02,.01,.005 to q0=Cpi/32 integral J[9r_i r_j/r^5-5delta_ij/r^3].
Require errors decrease and finest <.01; q0 norm >1e-5. This nonzero
boundary metric is an obstruction to calling the map boundary-preserving,
not a failure to be fitted away. Verify the two point-source boundary
integrals, normal gauge components and q' formula symbolically.

No uniform wall/QES-endpoint limit or physical boundary equivalence is
inferred from compact-interior convergence. Keep the gauge surface term.
