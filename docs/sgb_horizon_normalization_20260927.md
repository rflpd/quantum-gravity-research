# Horizon Functional Normalization

Previous goal turn: progress, completing six-angle physical pilot boundary
checks and replay. This batch audits the meaning of the boundary functionals.
No new physics, independent rotating solution or physical error bound.

## Metric Derivation

New script `scripts/sgb_horizon_normalization.py` derives, symbolically from
the four-function metric ansatz,

```text
N^2 = g_tphi^2/g_phiphi - g_tt
N0^2 = Sigma*Delta/A
N1^2 = -H1 + K*(2H2-H4)
A = (r^2+a^2)*Sigma + 2*a^2*r*(1-u^2)
K = 4*a^2*r^2*(1-u^2)/(Sigma*A)
```

Subscript1 here denotes the coefficient of the perturbation parameter zeta,
not a squared perturbation. At true R=1+sqrt(1-a^2), the calculation reduces
rational expressions modulo a^2=R*(2-R), retaining the algebraic horizon.

For a smooth fixed horizon and a constant horizon-generator angular velocity,
the lapse form of surface gravity gives

```text
kappa = (1/2)*sqrt(N^2_r*Delta_r/[Sigma*(1+zeta*H3)]) at R
kappa0 = (R-1)/(2R)
kappa1 = kappa0/2 * [N1^2_r/N0^2_r - H3] at R
Omega0 = a/(2R)
Omega1 = Omega0*(H2-H4) at R
```

These use M=1 and unchanged asymptotic time normalization. For a constant
generator chi=partial_t+Omega_H*partial_phi,
chi^2=-N^2+g_phiphi*(Omega_H+g_tphi/g_phiphi)^2. At a smooth horizon the
squared term has zero first radial derivative, which justifies using the
lapse slope. This does not establish that a fitted field satisfies all
smoothness/field-equation requirements. Axis values are understood by smooth
limits, not literal division by vanishing g_phiphi.

The symbolic first-order kappa agrees with the native function's expression.
Thus its stored kappa is the additive coefficient; stored omega=H2-H4 is
fractional and needs multiplication by Omega0. These are different conventions.

## Executed Controls

- Zero perturbation recovers the Kerr background normalization.
- A radial-metric-only perturbation gives kappa1=-kappa0/2 and rejects a
  missing factor of two.
- An expression omitting the Omega0 prefactor is rejected symbolically.
- The saved exact static solution gives kappa1=73/480, both symbolically and
  through the actual native routine at100digits (difference below1e-95).
- Generic rational rotating jets at a=3/5,R=9/5,u=2/7 agree between the
  derived expression and actual native routine below1e-95. This algebraic
  control need not itself solve the horizon boundary conditions.

Build77067 and full replay40959 exited0. This is a separate symbolic route to
the same metric functionals with known controls, not an independent rotating
physical solution. Old hashed scripts were not edited. Reserved24 untouched.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_horizon_normalization.py --verify
```

Initial command omitted `--verify`; output directory is create-only.
Script SHA256: `9fd2205ac48747b8ae0f73a051c4487de1155a02464aff641232805f0738f3b7`.
Report SHA256: `fac1a08225b77d6c0649b0d41fd19a7f986c0e26e51a68ffe0f1c053c48dd5e4`.
Report contains static input/native/ansatz script hashes and SymPy version.

## Next Evidence-Led Batch

The remaining issue is error amplification, not this normalization. Inspect
the least-constrained directions of the current corrected baseline design and
their effect on the horizon outputs before any change to resolution or weights.
Use a QR/SVD of the frozen matrix rather than normal equations. Retain singular
pair residuals, all selected directions, input hashes and the stated coordinate
norm. Then recover these directions through the same map and evaluate their
native horizon/field response. A small singular value is not automatically an
admissible physical mode, a gauge mode, or a continuum error bound.

Re-read the retained refinement failure: better frozen-design stationarity
previously did not guarantee better physical diagnostics. Do not blindly repeat
refinement or tune a cutoff based on a desired output. Any sensitivity result
must be separated from an actual bound on source/assembly/truncation errors.
The ultimate GR/quantum objective remains active and unachieved; the closed
heavy-field reach result remains unchanged.
