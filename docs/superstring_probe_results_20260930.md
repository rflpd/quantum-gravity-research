# Superstring Probe Acceptance Results

September 30, 2026. The candidate asymptotic tensor sector passes the
specified mass-shell and geometric scattering checks. It does NOT justify
transferring the previous bosonic equilibrium information forecast to a
stable superstring experiment. This is a reproduced consistency check and
a calibration constraint, not new physics or evidence for many-worlds.

The preceding conversational turn answered goal-management instructions;
it made no research progress. This continuation re-read the frozen protocol,
implemented and ran its checks, archived the sources, and replayed the result.
No blocked condition or live calculation remains at this handover.

## Evidence and Scope

[Kutasov and Sahakyan](https://arxiv.org/pdf/hep-th/0012258v2), equations
2.7-2.11 and 4.4, supplies the product background, level conventions and
coset weights. Its equations 1.4-1.5 give the high-energy one-loop entropy
correction with negative specific heat. Our selected flat-polarization
tensor is not their localized winding vertex.

[Sugawara](https://arxiv.org/pdf/1208.3534v2), equations 2.8-2.10 and
sections 4.2-4.3, distinguishes the massive asymptotic no-winding sector
from localized thermal excitations. Section 6 also warns against reading
the localized Euclidean massless contribution as an ordinary Lorentzian
single-string state. We do not use it to evade the propagation gap.

[Ben-Israel et al.](https://arxiv.org/pdf/1512.01554v1), equations 3.6-3.7,
provides the exact supersymmetric reflection factor. Its geometric part
is checked here by an independent differential-equation integration; the
string factor is imported, not derived from that local wave equation.

The two new PDFs total 502704 bytes. Versioned URL, download time, length
and SHA256 are retained in `data/raw/superstring-probe-v1/`. Extracted
texts and the report are in `data/derived/superstring-probe-v1/`.

## Physical Sector

The matter central charges add exactly to 15. A no-winding NS-NS tensor
with two transverse flat-brane fermions has the required NS parity and
weight 1/2 on each side when

```text
E^2 = 1+p^2,   p=2P,   j=-1/2+iP.
```

Here E and p are dimensionless; proper energy is E/sqrt(alpha'*k).
The continuum requires E>1. The bosonic bands [0.1,0.5] and [0.3,1] are
therefore unavailable to this probe, while [0.8,1.8] straddles its gap.
Choosing E=p instead leaves an uncancelled conformal weight 1/(4k).
These checks qualify a candidate sector, not a full global BRST construction.

Independently, the radial equation with dilaton measure transforms to

```text
u_xx + [E^2-V(x)]u = 0,
V=2f-f^2, f=exp(2x)/(1+exp(2x)), x=log(sinh r).
```

SymPy verifies the complete change of dependent and independent variables.
The limiting potential is 0 at the horizon and 1 at infinity, agreeing
with the worldsheet mass shell. This is a geometric quadratic probe check;
the complete interacting string action is not reconstructed.

## Scattering Results

For exp(-iEt) and a future-ingoing horizon, the analytic coefficients in
the frozen protocol agree with direct DOP853 solutions. Eight integrations
cover four energies and two boundary/tolerance settings. The maximum
complex amplitude discrepancy is 2.005e-11; maximum flux-closure error is
1.314e-10; maximum refinement difference is 1.961e-11. All are below the
predeclared tolerances.

| E | Reflected flux fraction | Fine complex amplitude error |
|---|---:|---:|
| 1.05 | 0.1578607815 | 4.754e-13 |
| 1.2 | 0.02163149237 | 5.140e-13 |
| 2 | 3.845008263e-5 | 1.103e-13 |
| 4 | 7.542619693e-11 | 2.683e-15 |

The dimensionless geometric equation is k-independent; it was not rerun
twelve times merely to increase a job count. Shell and exact-factor modulus
checks cover k=2,4,8 at all four energies. The modest jobs use one numerical
thread each.

The convention matching the future horizon has ell=-iE, s=p/2, nu=1 in
the source reflection formula and string factor
Gamma(1+ip/k)/Gamma(1-ip/k). A conjugated phase cannot be distinguished by
reflected power alone. The prior bosonic packet report used the opposite
complex phase convention; its phase-squared information is invariant under
simultaneous conjugation, but its complex amplitude should not be described
as independently calibrated to this future-horizon convention. No frozen
bosonic result has been overwritten.

## Calibration Constraint

Constant phase, time origin, and radial origin supply the three nuisance
functions (1,E,p(E)). Unlike a massless probe, p is not proportional to E.
On three distinct energies the rank is three: arbitrary phase samples can
be absorbed. Our gamma-phase residual norm is 2.941e-16; an arbitrary
three-sample control leaves 7.545e-15.

Adding E=4 to E=(1.05,1.2,2), at k=4, leaves unweighted phase residual
norm 0.03159849559 radians against those three nuisances. Column-normalized
design condition numbers are 84.51 and 55.09 for the three/four-point
fixtures. Adding an explicit reference phase changes residuals by at most
8.050e-16.

This is NOT information per incident quantum, an optimized packet, or a
detectability forecast. In particular E=4 has extremely small reflected
flux. An unrestricted unknown detector phase could still absorb the full
signal. A fourth sample is necessary for this restricted calibration problem,
not sufficient for a physical experiment or new-physics inference.

## Thermal State Decision

The ratios T_Hawking/T_Hagedorn,free-gas are 0.86603, 0.66144, 0.48412 at
k=2,4,8. This algebraic comparison is not a proof of near-tip stability,
especially not a replacement for the source's large-k discussion. The LST
Hagedorn scale is instead the Hawking scale.

For the sourced high-energy entropy S(U)=beta_H*U+alpha*log(U), SymPy gives
C=(U*beta_H+alpha)^2/alpha. With alpha<0 and positive inverse temperature,
C<0. This warns against claiming a stable arbitrary-duration canonical
equilibrium experiment. It gives no dynamical growth time and does not
exclude every finite scattering preparation.

Acceptance is therefore split: candidate asymptotic sector allowed at the
checked level; geometric reflection verified; exact string phase imported;
global equilibrium unestablished; interacting channel unconstructed. Passing
the numerical tests does not change those last three qualifications.

## Reproduction

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/superstring_probe_gate.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_superstring_probe_gate.py -v
```

Initial archival run used `--fetch-sources` without `--verify`. Outputs are
exclusive-create. Replay is exact with NumPy 1.26.4, SciPy 1.11.4, SymPy 1.12.
Six new tests pass; six existing cigar-packet tests also pass. This is not a
claim that the complete project test suite was run.

Report SHA256:
`4865e6cca97d5c45e2eaf28471d39479bc386956bdf67f0be2f12083d757f881`.
The report also pins the executed script and pre-execution protocol hashes.
New source hashes:

- hep-th/0012258v2: `5beec38e350d5ca1272a5d8b76ce38bd0396a45d2c614037482d07719f99076b`
- 1208.3534v2: `8b7d85a0bcb702d9e3e5bfcb70004c7d668f5ff34e67c427e791b47a072309bf`

## Next Scientific Decision

Close further mass-shell and ODE refinement. Next derive what the quadratic
probe action, conserved symplectic flux and specified initial states actually
fix about a finite scattering channel. Explicitly distinguish the geometric
free-field channel from inserting the exact string reflection factor; an
elastic amplitude alone does not determine environmental noise or an
interacting quantum channel. Seek a reference-invariant relation among
phase measurements and determine whether it can constrain correlations,
rather than producing another unconstrained sensitivity grid. If the
interacting extension is not justified, retain only a conditional bound and
record the missing physical input. The broad goal remains open.
