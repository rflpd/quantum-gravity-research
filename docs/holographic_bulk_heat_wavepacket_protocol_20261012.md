# Separate continuum wavepacket preparation witness

The initial preparation report used a spatial-zero one-mode channel, not a
normalizable infinite-plane state. This follow-up addresses that limitation
without altering the original report. At leading free-field order, the
unit boundary two-point function is (tau^2+x^2)^-3/2. Use spectral measure
rho(E,k)=sqrt(E^2-k^2)/pi, E>|k|, in dE dk. Its x=0 integral gives1/|tau|^3.

Choose normalized one-particle wavefunction a=sqrt(5) on E in[1,2],
k in[-.1,.1], zero elsewhere. Its norm is one and its energy is finite.
The heat-smeared half-line leg is the integral of a sqrt(rho) times
exp(-ell^2*k^2/2) cos(k*b_x) f_+/-(b_y,E). Actual source support obeys
|b_x|<=coth(.25), so cos(k*b_x)>=cos(.1*coth(.25))>0. All other factors
are positive. This gives a normalizable positive cross-leg witness and a
negative orthogonal density tangent for unrestricted heat at positive
lambda. It is a leading generalized-free scalar result, not interacting
quantum gravity or a claim about the unsmoothed original source.

Before numerical production: ell=.16,.08,.04, source grids96/192 and
128/256 with modes24x24; mode orders16x16 and24x24 with fine source.
Both relative refinements<1e-6; cross integral positive and projected
tangent negative; analytic cosine lower bound positive; exact rectangular
norm1. Also check the spectral x=0 expression via nested Gaussian quadrature
at tau=.7,1.3 with endpoint substitution k=E sin(theta), E mapped from(0,1)
to(0,infinity), orders64/96; relative error<1e-8.
Save separate exclusive report and full replay. Do not infer cap-filter
stress, boundary renormalization or full-state convergence from this witness.
