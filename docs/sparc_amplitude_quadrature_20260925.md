# SPARC Amplitude Reduction

## Result

All three targeted galaxies pass the initial joint-refinement threshold of0.1
in log integral. The known boundary/rare-weight failures are avoided without
changing physical priors. This is a numerical result, not physical validation.

| Galaxy | Finest log integral | First change | Final change |
| --- | ---: | ---: | ---: |
| UGC07089 | -28.3138423 | 0.0001076 | 0.0000291 |
| IC4202 | -394.4551230 | 0.0188824 | 0.0004132 |
| UGC05716 | -50.3571698 | 0.0918411 | 0.0001196 |

The control UGC07089 agrees with prior-Sobol and defensive-mixture integration.
UGC05716 differs from its failed importance estimates; those earlier values
must not be treated as validated references. Do not infer significance from
the magnitude of any absolute, dimensionful-data likelihood integral.

## Exact Reduction

For fixed stellar mass-to-light ratios, write Vpred_j=A*f_j, where f_j is the
nominal-distance RAR velocity and A=sqrt(D/D0)*sin(i)/sin(i0). Let s=sin(i)/sin(i0).
Then D=D0*A^2/s^2 and dD/dA=2*D0*A/s^2 for A>0. The induced prior density is

pA(A) = integral p_i(i)*p_D(D0*A^2/s^2)*2*D0*A/s^2 di.

Both p_i and p_D are the original normalized truncated normal densities. The
inclination integral is evaluated by Gauss-Legendre quadrature over its prior
CDF, which includes the90deg boundary without taking derivatives across it.
M/L priors remain Gaussian in log10 with the original means and0.1dex width.

For Gaussian velocity errors, S=sum(f_j/error_j)^2 and
Ahat=sum(f_j*Vobs_j/error_j^2)/S. The likelihood factorizes exactly:
L(A)=L(Ahat)*exp[-S*(A-Ahat)^2/2]. The amplitude integral becomes
L(Ahat)*sqrt(2*pi/S)*E[pA(Ahat+Z/sqrt(S))], Z standard normal. Set pA(A)=0
for A<=0. This does not profile away A: it integrates its full original prior.

Use Gauss-Hermite quadrature for Z and the one/two stellar log-M/L variables.
Keep signed component forces and condition the prior on positive gbar at all
retained radii, dividing by the quadrature estimate of its prior mass. All
three pilot domain masses are numerically1. Radius/galaxy selection is unchanged.

## Provenance And Tests

- Script: scripts/sparc_amplitude_quadrature.py.
- Results: data/derived/sparc-amplitude-quadrature-v1/results.json.
- All raw hashes checked, sample hash preserved, previous failures retained.
- Orders (M/L,amplitude,inclination): (32,32,32),(64,48,64),(128,64,128).
- Three workers, BLAS/OpenMP threads1. Each no-bulge job took0.12-0.13s;
  the two-stellar-component IC4202 job took7.77s.
- Eighteen SPARC tests pass. Added induced-prior normalization checks including
  edge-on inclination and an exact reduced-versus-direct likelihood identity.
- The analytic Gaussian convolution test and passing-galaxy comparison from
  the preceding batch remain available as numerical controls, not independent
  external scientific review.

## Next Gate

Do not immediately expand to all153 galaxies. Independently double each axis
from (128,64,128), with the others fixed, to identify discretization error:
(256,64,128),(128,128,128),(128,64,256). Require each absolute log-integral
change<0.01 for these same three galaxies. Joint refinement alone could hide
canceling errors or narrow mass missed by related quadrature rules. No threshold
loosening or redefinition of failed historical estimates is allowed.

If this check passes, validate a simulated known-parameter velocity dataset
under the same normalized likelihood before applying the integrator more widely.
After numerical qualification, assess correlated velocity errors, gas calibration
and prior sensitivity before looking for a physical discrepancy. No new gravity
model or quantum-gravity discovery has been established.
