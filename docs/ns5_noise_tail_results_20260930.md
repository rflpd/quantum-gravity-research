# NS5 Geometric Noise Continuum Tail Audit

September30,2026. The failed high-frequency gate has been investigated with
continuum methods, without another box scan or a changed receiver. The
leading traveling-wave calculation gives a tail of4.36496424epsilon^2
above pair frequency160. It is supported by30 direct radial calculations
and analytic Fourier bounds on the leading expression. All new audit gates
pass and the report replays exactly.

This is about1.10% of the previous provisional total, not the required
negligible0.1%. The original gate remains FAILED. The continuum result
supports a real contribution within the effective-field model, rather than
an entirely numerical artifact, while also indicating residual lattice
error in the old tail. It is not new physics, a complete exact tail bound,
an entanglement prediction, or a full string-theory result.

## Reproducibility

- Frozen protocol: `docs/ns5_noise_tail_protocol_20260930.md`.
- Implementation: `scripts/ns5_noise_tail.py`.
- Tests: `tests/test_ns5_noise_tail.py`.
- Report and compact radial samples: `data/derived/ns5-noise-tail-v1/report.json`.
- Parent: unchanged failed `data/derived/ns5-geometric-noise-v1/report.json`.

Report SHA256:
`83b28e33552949ff7f49e2101240e3b97b929a1c1011ddd0088298dce8d3da14`.
Script SHA256:
`80ed298fa80722e19e4a2dabf31aa2a78ef8ba598bf3c50ae9251876d6e2438b`.
Protocol SHA256:
`dd112d4f7a9d479e7be88565cbb773ca13fc7d00612e613c28b5909a7e256046`.

Executed30independent radial jobs in a32-worker pool with one numerical
thread per worker, totaling6,238,125ODE right-hand-side evaluations per
report run. Compact local samples, not full trajectories, are retained.
The report is1,493,370bytes. No new PDF or astronomical data downloaded.
NumPy1.26.4, SciPy1.11.4, SymPy1.12. Parent/source hash checks pass.
Six new tests and59selected NS5 tests pass. The previous pairing warning
remains visible and independently audited upstream. Exact whole-report
replay passes; all launched processes are terminal.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_noise_tail.py --workers 32 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py'
```

## Continuum Normalization

Use the same dimensionless L=1 operator H=-d_x^2+2f-f^2 with
f=expit(2x), X=1+exp(2x). For E>1, p=sqrt(E^2-1), integrate a solution
y with y~exp(-iEx) on the horizon side. At infinity extract

```text
y = Ain exp(-ipx)+Aout exp(ipx)
psi_I = y/Ain
psi_H = y* - (Aout*/Ain)y.
```

psi_I has unit incoming amplitude from infinity; psi_H has unit incoming
amplitude from the horizon and no incoming infinity component. The latter
statement follows directly by inserting the infinity expansion of y and
y*. The Wronskian identity is |Ain|^2-|Aout|^2=E/p.

Per unit dE, normalized positive-frequency q modes are

```text
h_I = psi_I/sqrt(4pi p X)
h_H = psi_H/sqrt(4pi E X)
q_E,c(t,x) = sqrt(epsilon) h_c(E,x) exp(-iEt).
```

These are continuum normalizations, not the finite-box1/sqrt(2omega)
normalization used previously. Derivatives include the X rescaling. All
four pairs HH,HI,IH,II enter the quadratic geometric source. Interference
within each spatial vertex is kept before its absolute square is taken.

For the same normalized receiver a(t)b(x), Z=integral f a b, write

```text
J_cd(E,E') = integral dx b(x)[h_c'(E)h_d'(E')+EE'h_c(E)h_d(E')]
dV/(dOmega ddelta) = |a_hat(Omega)|^2 sum_cd |J_cd/(2Z)|^2
Omega=E+E', delta=E-E'.
```

Two Wick contractions and the change-of-variables Jacobian1/2 cancel in
this last expression. The equation refers to the continuum pair measure,
not a density per individual mode index.

## Leading Tail and Analytic Bounds

At high constituent energies, h_+/-~exp(+/-iEx)/sqrt(4pi E X).
For opposite directions, the leading spatial derivative and time derivative
terms add; for equal directions their leading E*E' parts cancel. Thus

```text
bX_hat(delta) = integral dx [b(x)/X(x)] exp(i delta x)
K(Omega,delta) = (Omega^2-delta^2)|bX_hat(delta)|^2/(32pi^2 Z^2)
dV_lead/dOmega = |a_hat(Omega)|^2 integral_-Omega^Omega K ddelta.
```

The normalization was derived and symbolically checked, not adjusted to
the box output. This is a leading two-derivative traveling-wave estimate,
not an exact finite-k world-sheet formula.

Define M0=2pi*||b/X||_2^2 and M2=2pi*||(b/X)'||_2^2. Fourier Parseval
identities give, with S the inner delta integral before its prefactor,

```text
max(0,Omega^2 M0-M2) <= S(Omega) <= Omega^2 M0.
```

The lower bound follows because extending the delta integral beyond
|delta|=Omega adds a negative integrand; the upper follows by dropping
-delta^2 and extending the remaining nonnegative integral. For Omega>=160
the lower polynomial is positive here. Temporal Parseval similarly gives

```text
I0 = integral_160^infinity |a_hat|^2
   = pi*||a||_2^2 - integral_0^160 |a_hat|^2
I2 = integral_160^infinity Omega^2 |a_hat|^2
   = pi*||a'||_2^2 - integral_0^160 Omega^2 |a_hat|^2
(M0 I2-M2 I0)/(32pi^2 Z^2) <= V_lead_tail
                           <= M0 I2/(32pi^2 Z^2).
```

Numerical evaluation of these analytic bounds gives

```text
4.36493179250 <= V_lead_tail <= 4.38788171557.
```

An independent composite integral from160to3200 yields4.36496423584.
For the unintegrated leading remainder, weighted Parseval bounds
integral_3200^infinity Omega^2|a_hat|^2 by
pi*||a''''||_2^2/3200^6. Consequently

```text
V_lead_above3200 <= M0*||a''''||_2^2/(32pi Z^2*3200^6)
                 = 2.10004691e-6.
```

That is4.81e-7 of the computed leading tail. The inequalities are analytic;
the derivative norms and prefix integrals are numerically evaluated,
crosschecked at two orders, not certified with interval arithmetic. More
importantly, these bounds apply ONLY to V_lead, not to its difference from
the exact interacting theory or even the exact full two-channel covariance.

| Pair-frequency band | Leading variance divided by epsilon^2 |
|---|---|
| 160-256 | 3.60871039460 |
| 256-400 | .685043490018 |
| 400-800 | .0708065748862 |
| 800-1600 | .000403547643068 |
| 1600-3200 | 2.286860835e-7 |

Outer/inner quadrature refinement changes the total by7.67e-12 relatively.
Norm refinement differs by at most4.84e-14; transform/interpolation errors
pass all frozen gates. These are reproducibility and quadrature checks,
not decimal precision claims for the physical covariance.

## Direct Radial Challenge

Use pair frequencies160,224,320 and energy differences0,16,40. These give
15unique constituent energies60through180. Each is solved at B12 and B16
with DOP853 rtol1e-11,atol1e-13,maxstep.05. Spatial Gauss64/96 compares
the pair vertices. The continuum ODE does not use lattice eigenfunctions.

Maximum incoming-channel flux error is6.19e-10. Maximum local current
error is3.34e-10. B12/16 density change is at most1.17e-10 relatively;
spatial64/96 change is at most7.65e-11.

| Omega | Delta | Exact ODE spatial density | Leading density |
|---|---|---|---|
| 160 | 0 | 111.548588295 | 111.544904132 |
| 160 | 16 | 60.073243558 | 60.072505026 |
| 160 | 40 | .1216195002 | .1216990871 |
| 224 | 0 | 218.631696096 | 218.628012099 |
| 224 | 16 | 118.325359578 | 118.324631111 |
| 224 | 40 | .2462392438 | .2463189523 |
| 320 | 0 | 446.183300464 | 446.179616529 |
| 320 | 16 | 242.111122232 | 242.110399043 |
| 320 | 40 | .5110564229 | .5111361658 |

These densities exclude the common |a_hat(Omega)|^2 factor to avoid a
misleading comparison at temporal Fourier zeros. Maximum error normalized
to the central leading density at each Omega is0.003303%, below0.5%.
The maximum point-relative error is0.06540% at a small spatial density;
it is retained, not hidden by the scaled acceptance measure. Same-direction
pairs contribute at most4.21e-7 of total density at these fixtures.

Nine pair fixtures support the approximation in this overlap region. They
do not prove a uniform error estimate over the whole energy plane. The
leading integral's corners with min(E,E')<16 contribute2.81685e-5, or
6.45e-6 of its tail, but the approximation is least justified there.
That number is NOT a bound on the exact corner contribution. Subgap and
near-threshold modes must be handled with their actual continuum solutions.

## Interpretation and Next Action

The finest old box tail4.681209993 is7.25% above the leading continuum
tail4.364964236. The prior lattice tail changed24.54% under refinement;
the new audit gives an independent explanation for part of that instability.
The continuum estimate remains approximately1.103% of the old provisional
total395.67846. This ratio combines a leading continuum numerator with an
unqualified finite-box denominator and is only a scale diagnostic.

The evidence rejects the approximation that this receiver's contribution
above Omega160 can be ignored at0.1% accuracy. It does NOT establish a
physical ultraviolet divergence or a breakdown of the underlying theory.
Do not force the old gate to pass by enlarging its cutoff or changing its
receiver. A complete observable may instead include this nonzero tail
explicitly, after its approximation error is controlled; that would be a
new calculation, not a retroactive pass for the old simplification.

The source setup is the same previously archived
[NS5 supergravity model](https://arxiv.org/pdf/hep-th/0107111v2).
That source distinguishes a supergravity regime from the full little-string
description. Our high E is measured in curvature-radius units, not string
units: local alpha' omega^2=E^2/(k f). A high-frequency asymptotic of the
two-derivative equation is not automatically valid at finite k, and none of
the above bounds applies to omitted string corrections. The quantum state
and centered geometric observable retain all upstream limitations.

Next calculate the continuum contribution below Omega160, including the
subgap horizon channel and both above-threshold channels, and the exact
unequal-energy tail corners. Match to this asymptotic only in a qualified
overlap region, preserving the original receiver. Derive or bound the
remaining correction to the full variance rather than producing more
asymptotic sample points or box grids. Then evaluate whether the resulting
controlled geometric correlation distinguishes quantum-information content
or merely ordinary state-dependent stress fluctuations. Noise alone is not
an entanglement witness, and this audit has not supplied one.

The full research goal remains open. No discovery or theory-of-everything
claim follows from this successful audit of a known-model calculation.
