# Cap constraint source-boundary protocol

Test the Euclidean source-boundary behavior of the particular conformal
response, not the selected physical metric. Recover the actual plane
source J=Omega*j/(2*pi) by inverse conformal coordinates, including both
reflected caps. Verify the Jacobian against source_grid weights in a
focused test. For S0=-sqrt(2) integral J K^2, use polar compactification
r=z*sqrt(v/(1-v)), giving
z*S0=-sqrt(2)/(4*pi) integral_0^1 (1-v)dv integral_0^2pi J(X+r*n)dtheta.

At X=(0,-.5),(.1,-.5), use radial/angular order128 and independently
order192; z=.01,.005,.0025. Require refinement absolute error relative
to |-sqrt(2)J(X)/4| below 1e-4, and finest limit error below .01 and
smaller than coarsest. Retain the sign and actual source normalization.

At fixed ell=.12, use the analytic Gaussian supremum bound
|S_ell| <= sqrt(2)*z*M/(2*pi*ell^4), M=integral_caps |J|.
Record the resulting bound on z*S_ell using mass source64x128 and
refine mass to96x192 at relative 1e-6. Numerical mass estimates are
not interval-certified bounds. The analytic inequality uses exact M.

Passing these tests supports the boundary coefficient of psi_delta,
not existence, uniqueness or rejection of a full physical inverse.
