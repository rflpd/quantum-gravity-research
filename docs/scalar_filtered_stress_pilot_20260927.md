# Filtered Horizon-Sector Stress Pilot

## Result

Completed the previously specified finite-band calculation with 80 radial
jobs and eight worker processes. Eight response settings cover 8/12-node
frequency quadrature, two radial boundary settings, and vacuum/Unruh
horizon occupations. All declared checks pass; two focused unit tests pass.

At the finer frequency grid and outer boundary, the commutators are purely
imaginary. The table gives chi=i*commutator at positive time, in the M=1
normalization of the defined filtered observable:

| State | Pair contribution | Scattering contribution | Total chi |
| --- | --- | --- | --- |
| Vacuum horizon sector | 1.394597289403e-11 | 0 | 1.394597289403e-11 |
| Unruh horizon occupations | 1.416031557471e-11 | 9.232700347621e-13 | 1.508358560948e-11 |

The state changes this filtered response by about 8.16 percent relative to
its vacuum-sector value. This is NOT a fractional change in GR, a ringing
frequency, a detector signal, or the full quantum stress. It is a computed
state effect in a deliberately restricted observable, not new physics.

## Observable And Conventions

Minimal real scalar; mM=0.4; fixed Schwarzschild; horizon-origin modes
with omegaM in [0.12,0.32]; internal angular momenta 1 and 2; projection
onto the unit-sphere axial vector L=2,M=0 of T_tA. Radial endpoints are
r/M=3,4 and time separation t/M=3. Equivalently, first filter the field
to those modes, then form and project its bilinear stress component.

Use KG-normalized radial factors R=u/(r*sqrt(4*pi*omega)). For each
frequency pair, enumerate ell_i=1,ell_j=2 once and mi=+/-1. Pair terms
use mj=-mi, scattering uses mj=mi. Their Hermitian conjugates are already
included by the checked commutator formula. No extra unordered-pair factor
or 1/(2*pi) is added to the dwi*dwj continuum measure with these KG modes.

Vacuum occupations are zero; the selected Unruh horizon sector uses
n=1/expm1(8*pi*omega). The full infinity-origin sector is absent. chi uses
the convention H_int=-J*Q, not a derived metric-source coupling. No
Newton constant, detector sensitivity or gravitational pole enters.

## Numerical Controls

Each normalized mode is obtained at r=3 using the previous two-direction
radial solver. Its solution is continued a short distance to r=4. Boundary
variants are (outer radius, horizon offset)=(90,.003),(120,.001), with
order-six asymptotic data. BLAS/OpenMP threads are limited to one per
worker to avoid oversubscription.

The maximum total-response variation is 1.121e-18; pair and scattering
components separately pass. Thresholds were fixed before the run:
absolute difference < 1e-15 + 1e-4*abs(reference). Every radial mode passes
the prior direction, flux and reflection controls. Combined endpoint/time
reversal gives zero numerical residual. The report retains all modes and
both contributions, including the zero vacuum scattering result.

These are numerical consistency checks using shared code, not independent
physical verification or rigorous remainder bounds. Two nearby quadrature
orders do not guarantee all possible frequency features are resolved.

## Decision And Next Check

Do not broaden the band or claim significance from its nonzero value yet.
Construct the same filtered two-point field function and its time/angular
derivatives, then use Gaussian Wick contraction of the stress at the two
endpoints and direct sphere integration. This provides a different
contraction route to check angular counting, conjugations, occupation
factors and absolute normalization of the current pair/scattering sum.
Use the saved radial samples, with hashes, rather than recomputing the
same ODE grid. First test a small discrete mode set before the quadrature
version. Disagreement must be retained and resolved before extension.

Finite filtering is nonlocal; spacelike commutators need not vanish and
cannot diagnose a violation of microcausality. Contacts, full angular and
frequency support, the other stress components, conservation identities,
background response and gravitational pole continuation are still missing.
The ultimate discovery objective remains unfulfilled.

## Reproduction

```
python3 -m unittest discover -s tests -p test_scalar_filtered_stress_pilot.py -v
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/scalar_filtered_stress_pilot.py
```

Report: `data/derived/scalar-filtered-stress-v1/report.json`.
It stores source receipt, source/script hashes, settings, all 80 radial
samples, eight responses and component-specific tolerances. No full-suite
claim, downloads, package installations, observations or QNM solves.
