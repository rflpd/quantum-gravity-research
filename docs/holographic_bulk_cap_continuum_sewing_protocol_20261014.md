# Continuum Conditional/Join Response Check

Use the same Q1024 even-y metric probe and fixed zero Dirichlet scalar
on time join y=0. Reflection gives conditional extension
P(f_minus-f_plus) restricted to a half-cap. Summing the half-cap action
variations equals the full-domain form of this odd field per ket center.

With source transform h and ket weights sw, form independently:

    W_total=2 Re[(h*sw) h^dagger],
    W_D=4 (Im h*sw)(Im h)^T,
    W_join=2 Re[(h*sw)h^T].

W_total=W_D+W_join, but assemble each directly to check the factors.
All three use the established -2 integral_k>0 Gaussian and both q
measures. No additional cap factor. W_join is not required positive.

Run base and jointly finer momentum grids with source64,transition128,
eta multiplier1, radial192. Gate covariance and response reconstruction
at1e-10 relative scale and channel refinement at0.001. Compare full
responses against the completed component-refinement report at1e-8.

R_D contributes -R_D/sqrt2 to the conditional normalization variation
under the declared fixed-reference prescription. R_total-R_D combines
extension and join-covariance variations with a TWO-CAP Q; it does not
separate them or give gravitational momentum. This is one continuum
sewing check, not arbitrary-join-metric or full-state identification.
