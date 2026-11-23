# Fourier reconstruction convention

Date: 2026-09-26. Previous circular batch was progress. This batch resolves
transform bookkeeping only; it is not evidence for black-hole or quantum physics.

## Definitions checked against primary equations

Retained arXiv:2608.17943v1 Eqs.56,59,64,65,68 distinguish:

```
raw_Z(omega) = integral dt exp(i*omega*t) C(omega,t)
Psi(u) = integral d_omega raw_Z(omega) O(omega) exp(-i*omega*u)
O(omega) = S_polar(theta)*exp(i*m*phi)/sqrt(2*pi)
```

For the standard inverse transform with measure d_omega/(2*pi), define
`canonical_Z=2*pi*raw_Z`. The paper explicitly includes `N_F=2*pi` in its
kernel definition. This is not an empirical amplitude fit.

For C(t)=C0*exp(-i*omega0*t), the raw transform is
`2*pi*C0*delta(omega-omega0)`, and the paper's reconstructed harmonic
coefficient is `2*pi*C0`. The previous circular comparison found the library
harmonic coefficient `-2*pi*C0`. Thus the2*pi is accounted for by transform
bookkeeping; the remaining sign is a separate source/field convention issue.
Fourier algebra does not prove that sign's physical origin or establish a
cross-paper, all-mode mapping. Keep it explicit; do not fit it away.

## Executed control

Script `scripts/direct_wave_fourier_conventions.py`; immutable report:
`data/derived/direct-wave-fourier-conventions-v1/report.json`.

Synthetic signal:
`f(t)=(.7+.2i)*exp[-(t-3)^2/(2*7^2)]*exp(-.37i*t)`.
Analytic transform uses positive-sign forward phase. FFT plus explicit time
origin tested at4096/8192 points on[-80,80). Forward relative L2 error<2.5e-15;
inverse error<3.8e-16. Separate direct quadrature of the analytic transform at
three times verifies equivalence of the raw paper reconstruction and the
converted canonical reconstruction to<3.6e-16 relative. Deliberately inserting
1/(2*pi) without converting the spectrum gives relative amplitude error.840845.
This expected failure helps catch a transform-factor regression.

Executed `.tools/pybhpt/bin/python scripts/direct_wave_fourier_conventions.py`;
all assertions pass. This is a synthetic Gaussian-carrier test, not a physical
finite-duration circular stress-energy calculation or an independent source
normalization proof. No new unit-test file. Saved plunge arrays unchanged.

## Next action

Continue in the paper's explicitly labeled raw convention, applying2*pi only
when a canonical inverse is used. There is no need to resolve an overall
external sign before testing internal spectral convergence. Next evaluate a
small set of additional real plunge frequencies with fresh angular and radial
checks, overlap-W consistency and sampling/cutoff controls. Include a negative
frequency rather than assuming the complex m=2 mode has real-signal symmetry.
Do not infer a full spectrum or any theory violation from one converged point.

All commands terminal. No discovery; broad goal incomplete.
