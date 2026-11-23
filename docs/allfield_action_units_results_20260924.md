# Action measure and canonical normalization

## Derivation in the code's coordinates

Let L=r_plus be the reference length, X the dimensionless coordinates and
mu=m*L. The physical metric components in X coordinates are G=L^2*g.
Here L is the classical reference horizon scale. This choice does not hold
the corrected physical horizon fixed or eliminate its shift; the frozen
physical mass, magnetic flux and particle mass remain the matching inputs.
The canonical gauge potential is a one-form with dimensionless components
in these coordinates, so its primitive coordinate arrays remain unchanged
under this constant homothety before charge/mass conversion.

Orthonormal tensors then scale as

```
sqrt(det G) = L^4*sqrt(det g)
F_phys = F_bar/L^2
nabla F_phys = (nabla_bar F_bar)/L^3
nabla nabla F_phys = (nabla_bar nabla_bar F_bar)/L^4
R_phys = R_bar/L^2
```

Consequently the existing kernel inputs are e*F_bar/mu^2,
e*nabla_bar F_bar/mu^3, e*nabla_bar^2 F_bar/mu^4, R_bar/mu^2.
The existing gauge-jet scale e/mu^2 and covariant_jet mass argument mu
produce precisely these tensors. The mass argument alone does not normalize F.

Writing physical proper time as T=t/m^2 gives

```
dT/T^3 = m^4*dt/t^3
sqrt(det G)*m^4 = mu^4*sqrt(det g)
```

Thus the magnitude multiplying the raw dimensionless spinor kernel action
J is C=mu^4/(8*pi^2). The source's negative prefactor and its convention
Gamma=log Z are explicit in section4 and section2 footnote2, respectively.
[Bastianelli et al., primary effective-action source](https://arxiv.org/html/0812.4849v1).
The coordinate/unit conversion above is our derivation for the local code.

## Coordinate Hessian map

Keep the distinction established in the
[phase/sign audit](allfield_wick_phase_results_20260924.md): Gamma_source=-C*J,
while the conventional Euclidean action has S_E=+C*J. If H_J is the completed
raw local quotient Hessian, Q the33x52 jet quotient, S the diagonal gauge-unit
conversion (metric1, electromagnetic e/mu^2), and D the local Wick phases,
the conditional raw local Lorentzian action map is

```
B = D*S*Q
H_L,local = -mu^4/(8*pi^2) * B^T * H_J * B
```

Transpose is not Hermitian conjugation: this is a Taylor bilinear in local
jets, before specifying real-field Fourier pairs. It is not yet a physical
wave operator, gauge/constraint reduction or retarded prescription. No raw
matrix has been numerically converted or relabeled by this audit.

Before1/(8*pi^2), the canonical block magnitudes are:

| Block | Factor | Frozen-model value |
| --- | --- | ---: |
| metric-metric | mu^4 | 1e12 |
| metric-electromagnetic | e*mu^2 | 300000 |
| electromagnetic-electromagnetic | e^2 | 0.09 |

Individual signs also depend on D and H_J. These large or small factors
are unit/basis conversions, not fractional observable changes. Comparing
raw normalized probe values with a canonical classical action would be wrong.

The raw weak coefficient SI is quadratic in the canonical electromagnetic
field and contains either one curvature or two derivatives. Its scaling is

```
SI(kernel inputs) = (e^2/mu^6)*SI(canonical tensors, mass argument1)
mu^4*SI(kernel inputs) = (e^2/mu^2)*SI(canonical tensors, mass argument1)
```

This recovers the expected local heavy-mass coefficient after restoring the
common spinor prefactor. It does not bound the derivative expansion or supply
the full classical-plus-loop response, background shift or conserved flux.

## Numerical checks

Four cases use the two existing six-field fixtures and L=2,5/3, with
m=mu/L and kappa^2=L^2*kappa_bar^2. The source model remains fixed in
dimensionless variables. This algebraic scale/unit check is not a scan
of different observed black holes at fixed physical constants.

- Normalized F,D,H,R match the unit-radius reference to relative7.64e-61
  or better. The measure identity also passes.
- Canonical Maxwell action density is invariant to relative1.47e-61 or
  better. Einstein-Hilbert density magnitude, with scalar_R's mass factors
  restored explicitly, agrees within1.80e-56.
- The independent canonical weak-coefficient scaling agrees within2.97e-60.
- Using e/mu^2 on the rescaled physical primitive instead of e/m^2 gives
  errors0.75 and0.64. A test omitting two powers of mu from the action
  factor also fails its negative control.

All preset1e-40 relative gates pass at60digits. These are homogeneity and
implementation checks; tiny arithmetic discrepancies are not physical
uncertainty estimates or new physics. Scalar curvature was checked on finite
fixtures rather than relying on RN's vanishing scalar curvature.

## Reproduction and provenance

Runner `scripts/allfield_action_units.py`; frozen contract
`docs/allfield_action_units_contract_20260924.md`; receipt
`data/derived/allfield-action-units-v1/checks.json`,7,777bytes.
Four serial cases completed in2.122s. All3 new tests passed in2.519s:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_action_units
```

Tests cover exact Fraction block factors, the proper-time Jacobian, the
missing-power negative control, unresolved-reference rejection, source
hashes, fresh replay of four cases and analytic wrong-scale errors. These
do not independently validate the full published kernel or loop continuation.
An initial invocation failed before writing a receipt because the legacy
mass parser requires a string/rational rather than mp.mpf. Only the new caller
was changed to pass60-digit text; no frozen dependency or result was altered.
The failure is retained here rather than treated as a scientific discrepancy.

All inherited hashes were checked. The matrix job ran separately without
source changes.1MiB cap and100GiB reserve passed. The source was browsed
but not downloaded as a retained raw file; ledger4,375,978,153bytes unchanged.
The dimensional prefactor gap is now narrowed by an explicit audited map;
complete physical-action matching, continuation, boundary/current checks and
all remaining response/observational/novelty gates stay open. Production NO-GO.
