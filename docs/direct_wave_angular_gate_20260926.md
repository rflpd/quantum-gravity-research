# Real-frequency angular source check

Date: 2026-09-26. Previous batch was progress: an explicit source operator was
implemented and tested. This batch validates angular inputs for a restricted
mode, not a waveform, new physics, or a complete normalization mapping.

## Implementation

`scripts/direct_wave_angular_gate.py` uses installed qnm 0.4.4's spectral
matrix for s=-2, l=m=2. The real symmetric matrix is diagonalized with eigh;
the lowest eigenstate is chosen and its l=2 coefficient made positive.
Only real |a*omega| <= 1.8 is supported. Complex-frequency continuation is
explicitly outside scope. No package installation or network acquisition.

The polar spherical basis is evaluated with SciPy Jacobi polynomials:

```
Y_L(x) = sqrt((2L+1)/2) * ((1+x)/2)^2 * P_(L-2)^(0,4)(x)
x = cos(theta)
```

This fixes integral |S|^2 dx = 1; a full-sphere-normalized harmonic instead
has an additional 1/sqrt(2*pi). Both x derivatives are analytic. At the
equator the theta derivative is minus the x derivative.

The installed matrix returns A. The radial source receives
lambda=A+c^2-4c, c=a*omega, for m=2. This matches Eq.6 of the retained
arXiv:2608.17943v1 PDF (page2 visually checked). The angular differential
equation was checked from its full HTML equations. This does not resolve
all cross-paper Fourier, angular, radial or amplitude conventions.

Installed `qnm/angular.py` SHA256:
`6748a40c589d86fd0ae9c991eb82936102a9c428ace9570d8a9df7912d465564`.

## Evidence

Immutable report: `data/derived/direct-wave-angular-gate-v1/report.json`.
Seven c values: -1.8,-.9,-.35,0,.35,.9,1.8. Cutoffs: Lmax=12,18,24.
240-point Gauss-Legendre integration checks norm and differential residual.

- Maximum change in A,lambda,S0,S1 from cutoff18 to24: below 5e-16.
- Cutoff24 differential-equation residual L2: below 1.8e-15.
- Integrated normalization error: below 4.7e-14.
- Cutoff12 residual at c=-1.8 is 6.2e-8: retained as a finite-basis limitation.
- At c=0, A=lambda=4, S0=sqrt(5/2)/4, S1=-sqrt(5/2)/2.

These are numerical checks at selected real frequencies, not uniform error
bounds on the entire allowed interval. The differential residual uses the
same physics equation but a separately evaluated differential form, not an
independent physics model or external solver.

Four new unit tests pass: spherical limit, finite-difference theta derivative,
source-coefficient cutoff agreement using physical angular inputs at spin .7,
omega .5,r=2.2, and out-of-scope rejection. No physical radial solution is
used by that source-coefficient test.

Executed with single BLAS/OMP threads:

```
.tools/direct-wave/bin/python scripts/direct_wave_angular_gate.py
.tools/direct-wave/bin/python -m unittest discover -s tests -p test_direct_wave_angular_gate.py
```

## Next gate

The angular component is available within its tested scope. Next obtain one
ingoing radial solution, derivative and incident amplitude from an existing
solver; check boundary normalization and assemble a fixed-point physical
source. Do not start a waveform-frequency grid, complex contour integration
or event fit until that radial gate passes. The arbitrary-amplitude source
tests from earlier batches do not replace it.

No radial solve or waveform integration completed. All commands terminal;
no background computation. Broad research objective remains incomplete.
