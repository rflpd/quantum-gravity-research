# Continuous Spatial Fourier Protocol

Implement the previously reviewed Fourier argument with T=8 and radial
integration R=10. Base (my,korder,K,radial,source,projection) is
(256,96,48,192,64,768). Independently raise korder128, cutoffK64,
my320, radial256, source80, projection1024. Require each relative
response change below0.001. Keep full y covariance and bra parity.

Precompute bump matrices and radial nodes but otherwise retain the same
weighted form. Check this against the original matrix implementation
with its radial factor replaced by exp(-Ez). Check Fourier measure and
Gaussian normalization independently, including the factor from k<0.
Report analytic radial and Fourier tail bounds separately from empirical
quadrature changes. Compare finite L=6,T=8 as a diagnostic, not a gate.
This calculation removes x and radial walls only, not the y wall or the
full gravitational-entropy/state-matching requirements.
