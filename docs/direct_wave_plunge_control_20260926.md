# Fixed-spin plunge implementation control

Date: 2026-09-26. Previous turn: progress (model applicability correction).
This batch implements the published geodesic/source equations and checks
their numerical realization. Not a new physical result or waveform fit.

## Method

`scripts/direct_wave_plunge.py` uses the supplement S21-S25 already visually
checked, with spin0.672509, unit remnant mass, equatorial prograde ISCO energy
and angular momentum. It computes proper-time tdot, rdot and phidot, then
beta=-[(r^2+a^2)/Delta]*rdot/tdot for the inward branch and
udot=tdot*(1+beta). Integration in observer time evolves r and the real and
imaginary integrals of omega_G. Screened complex strain is constructed as
(omega_G-omega_H)*exp[-i*integral omega_G du].

The arbitrary observer origin is r=(r_ISCO+r_plus)/2=2.62852595, not an NR
strain or full-norm peak. This follows a finite section of the same constant-
energy ISCO plunge, rather than integrating the very long initial segment
from r_ISCO-1e-5. Earlier evolution adds integration constants to time, phase
and normalization; none is fitted here. Intervalu[0,40] is an implementation
control and has no claimed correspondence to the paper's[-7,20] peak window.

DOP853 via scipy.solve_ivp,rtol1e-11,atol1e-13,max_step0.25; dense output
sampled at0.1,0.05,0.025. No downloads, parameter/spin search, or pole changes.

## Results

Executed:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/direct-wave/bin/python -m unittest tests.test_direct_wave_plunge tests.test_direct_wave_time_control
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/direct-wave/bin/python -m scripts.direct_wave_plunge

Five tests passed: Schwarzschild ISCO constants; recovered energy/angular
momentum and general Kerr radial potential versus specialized radial equation;
near-horizon omega_G limit; earlier time-filter quadrature and zero controls.
The radial-potential check uses100 radii, avoiding cancellation at the ISCO.
It is an algebraically different same-physics check, not an independent solver.

Constants:r_ISCO3.51696296,E0.900245806,Lz2.635942917,
r_plus1.740088944,Omega_H0.193239835,kappa0.212658366.
At radial gaps1e-3,1e-5,1e-7, omega_G real/(2Omega_H) approaches unity as
1.00092693,1.00000929,1.000000093; damping/kappa approaches unity as
0.998357974,0.999983565,0.999999836. These are source-frequency limits,
NOT limits of the screened waveform's logarithmic derivative.

On observeru[2,38], the maximum absolute discrepancy between numerical
i*h'/h and omega_G+i*omega_G'/(omega_G-omega_H) is
3.22329e-4,8.05815e-5,2.01453e-5 at the three steps. Approximate fourfold
reduction supports the expected finite-difference truncation behavior.
No confidence interval or detector accuracy claim follows from these values.

Outputs: `data/derived/direct-wave-plunge-v1/report.json` and `waveform.npz`.
Report contains supplement SHA256 and waveform SHA256. Waveform retains
observer time,radius,omega_G,screened strain and measured complex frequency.

## Next

Reconcile this implementation with the released analysis template before
fitting either NR case: resolve time origin, normalization, frequency-domain
versus time-domain treatment, and the exact rational-filter operation.
The53MB authors' code/product release is now a justified bounded acquisition
for this purpose; it is not new observational evidence. Inspect notebooks
without executing arbitrary embedded code. Independent integrator/tolerance
checks remain necessary before precision comparisons. Keep the earlier27%
result restricted to its simplified, out-of-demonstrated-domain diagnostic.
All jobs terminal; no discovery; ultimate goal remains incomplete.
