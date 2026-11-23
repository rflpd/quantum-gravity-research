# Geometry Bridge: First Milestone

Date: 2026-09-15. Status: **COMPLETE, STEPS 1-3 ONLY** of the approved
[ten-step programme](geometry_bridge_research_plan_20260915.md).
Evidence class: analytic reproduction and synthetic numerical controls.
No new physics, astronomical discovery or violation of GR is established.

## Result

We reproduced the known relation between the universal entropy of one vacuum
interval in a two-dimensional conformal field theory and a regulated geodesic
in a specified three-dimensional anti-de Sitter geometry, under the assumed
holographic dictionary. The result checks our mathematics and implementation;
it does not derive the dictionary or demonstrate that it describes our universe.
[Ryu and Takayanagi](https://arxiv.org/abs/hep-th/0603001v2).

- Step 1: [object and map dictionary](geometry_bridge_dictionary_20260915.md).
- Step 2: [pinned source and assumption ledger](geometry_bridge_assumptions_20260915.md).
- Step 3: analytic derivation below, 48 numerical cases, nine passing gate
  categories and 14 new regression tests.
- Steps 4-10: NOT EXECUTED. In particular no new gravitational equation,
  causal spacetime reconstruction or observational prediction was obtained.

## Analytic Bulk Calculation

Use natural units and the prescribed metric

```text
ds^2 = (L^2/z^2)(-dt^2 + dx^2 + dz^2).
```

On an equal-time curve z(x), the length functional is

```text
D = L integral sqrt(1 + z'(x)^2) / z dx.
```

Because the integrand has no explicit x dependence, its Beltrami first
integral fixes `1/[z sqrt(1 + z'^2)]` to a constant. Integrating gives a
semicircle `(x - x0)^2 + z^2 = R^2`. With `x - x0 = R cos(theta)` and
`z = R sin(theta)`, its metric line element is `L dtheta / sin(theta)`.
The numerical code integrates this line element from the cutoff to the turning
point and doubles the answer. It does not numerically solve for the geodesic
or prove a general extremal-surface theorem. This reproduces the path used in
[RT, equations 2.10-2.11](https://arxiv.org/pdf/hep-th/0603001v2).

The endpoint definitions determine two different exact answers:

| Convention | What ell fixes | Circle radius R | Regulated length |
| --- | --- | --- | --- |
| A: `boundary_anchored` | Asymptotic boundary endpoints at x = +/-ell/2, z = 0 | ell/2 | D_A = 2L acosh(ell/(2 epsilon)) |
| B: `cutoff_endpoints` | Actual endpoints at x = +/-ell/2, z = epsilon | sqrt((ell/2)^2 + epsilon^2) | D_B = 2L asinh(ell/(2 epsilon)) |

Convention A requires `0 < epsilon < ell/2`; its actual cutoff endpoint
separation is `sqrt(ell^2 - 4 epsilon^2)`, not ell. In B, the asymptotic boundary
width of the extended semicircle is `2R`, not ell. Therefore D_A and D_B at the
same numeric ell and epsilon do not describe the same finite-cutoff endpoints.
Both satisfy the independent endpoint-distance identity
`D = 2L asinh(actual_endpoint_separation/(2 epsilon))`.

With `r = epsilon/ell`, both have leading term `D_0 = 2L log(ell/epsilon)`:

```text
D_A - D_0 = -2L r^2 - 3L r^4 + O(r^6)
D_B - D_0 = +2L r^2 - 3L r^4 + O(r^6).
```

The code uses a rationalized `log1p` expression for these small differences
to avoid subtracting nearly equal lengths. Opposite correction signs are
regulator effects, not quantum-gravity corrections. At r = 0.2, incorrectly
equating D_A and D_B creates a 5.133517% relative mismatch, with D_A as
denominator. This is an intentionally constructed negative control, not an
unexplained residual in observational data.

## Boundary Entropy And The Assumed Dictionary

The single-interval replica result has the form

```text
Tr(rho_A^n) = C_n (ell/a)^[-(c_CFT/6)(n - 1/n)],  C_1 = 1
S_A = -d_n log Tr(rho_A^n)|_(n=1)
    = (c_CFT/3) log(ell/a) - d_n log C_n|_(n=1).
```

The final term is a nonuniversal normalization contribution. We differentiate
only the universal logarithmic term, analytically and by a complex-step check;
we have not calculated a microscopic density matrix or determined C_n.
[Calabrese and Cardy, section III A, equation 16](https://arxiv.org/pdf/hep-th/0405152v3).

Assume `a = epsilon`, `c_CFT = 3L/(2G3)` and `S_bulk = D/(4G3)`. Then

```text
S_bulk,leading = (L/(2G3)) log(ell/epsilon)
               = (c_CFT/3) log(ell/epsilon).
```

This agreement is a conditional consequence of the inputs. It neither fixes
an independently unknown Newton constant nor verifies holography by observation.
The exact regulated lengths should not be compared to the leading boundary
expression as though its finite-cutoff and normalization terms were known.
The source's published multiple-interval correction is recorded in the ledger;
no multiple-interval result is used here.

## Executed Checks

Final run:
`data/derived/geometry-bridge-v1/benchmark_20260915T130132991305Z/`.

| Quantity | Measured local result |
| --- | --- |
| Numerical grid | 2 radii x 2 central charges x 6 cutoff ratios x 2 conventions = 48 cases |
| Largest absolute quadrature-minus-exact length | 7.105427357601002e-15 in the chosen coordinate units |
| Largest relative length residual | 3.779162846740501e-16 |
| Length acceptance | absolute residual <= 1e-10 L + 1e-9 abs(D_exact) |
| Replica derivative acceptance | relative residual <= 1e-9 |
| Cutoff doubling, convention A | correction ratio 4.000018000173002 |
| Cutoff doubling, convention B | correction ratio 3.999982000172998 |
| Wrong entropy normalization D/G3 | rejected, about 300% relative error |
| Mismatched endpoint conventions at r = 0.2 | rejected, about 5.13% relative error |
| Numerical wall time | 0.005196684 seconds, excludes imports, plotting and source acquisition |
| Numerical workers / inner threads | 1 / 1; 32-way dispatch would dominate this small workload |
| Full main-environment test suite | 87 passing, including 14 new tests |

Quadrature error estimates are diagnostics, not rigorous error bounds. The
very small residual is floating-point agreement for these formulas, not the
precision of a physical measurement. The grid reuses analytic structure;
48 cases are not 48 independent physical experiments. Ringdown/native suites
were not rerun for this batch; their numerical code was unchanged.

![Known correspondence and finite-cutoff controls](../data/derived/geometry-bridge-v1/benchmark_20260915T130132991305Z/benchmark.png)

The lines join the six sampled cutoff values; crosses show quadrature.
"Specified interval length" means the convention-dependent ell defined above.
The second panel subtracts only the universal leading CFT term, not a complete
finite-cutoff field-theory prediction. Large-cutoff points stress the exact
geometric calculation, outside a good leading-log approximation.

## Reproduction And Provenance

From `/home/rfl/jwst`, using the existing `.venv`:

```bash
.venv/bin/python -m unittest discover -s tests -p 'test_geometry_bridge_benchmark.py' -v
.venv/bin/python scripts/geometry_bridge_benchmark.py
```

Default execution is offline and checks the four pinned PDF receipts before
creating a fresh timestamped output directory. For an empty source cache only,
`--fetch-sources` retrieves the allowlisted versioned PDFs and exits without
running the calculation. Do not remove existing receipts to accept changed
content: resolve a hash mismatch explicitly. Restore a missing payload against
its recorded hash; a changed source must be separately versioned and reviewed.

Each output directory contains `cases.csv`, `benchmark.png`, `summary.json`,
snapshots of the configuration and runner, and `SHA256SUMS`. Verify with
`sha256sum -c SHA256SUMS` from that output directory. The runnable entry point
is the workspace script, not its archived snapshot, whose ROOT is contextual.
The summary records Python, NumPy, SciPy, source hashes and assumptions.

Frozen configuration SHA-256:
`82d5d39b6e97d9d330ce24090206cb393edc1a05fd1538e2e6a38d9fdd743e28`.
Final runner SHA-256:
`4c60374be74729367dae6d22e95ea1d6ae59cfd45955c56bfa50e2eed8799c27`.

The original run `benchmark_20260915T125706592973Z/` is retained. Its axis label
incorrectly called ell a boundary interval length for both conventions. The
only runner change was the plot-label correction, followed by a full rerun;
the CSV files are byte-identical. No formulas, thresholds or config changed.
This was a plotting clarification, not tuning a failed numerical result.

Verification logs are in `data/verification/`:

- `geometry_bridge_benchmark_20260915.log`: original run.
- `geometry_bridge_benchmark_label_fix_20260915.log`: final run.
- `geometry_bridge_main_tests_20260915.log`: first full main-suite check.
- `geometry_bridge_final_tests_20260915.log`: post-label-edit full suite.

The parent protocol and validation register remain unchanged:

```text
config/physics_bridge_protocol_v1.json
ad3b5b3b23b043369e072920ee943b2cc84a2bda12965df975f77fadac0dfc8e
data/index/physics_bridge_validation_register_v1.json
cee397ec29c77138b0ae8bc1dcb6709e64fac9bc362fcc217d367dad7c669655
```

The checkpoint script now includes the geometry source cache, configuration
and derived results as well as documentation and tests. Its archive verifies
every selected member and writes a digest sidecar. Everything remains local;
this is not a durable public archive or an off-machine backup.

## Next Decision

Proceed next to step 4's bounded derivation audit: entanglement first law to
linearized gravitational equations in a specified holographic setting. Extract
which constraints require all boundary balls, a vacuum background, a modular
Hamiltonian, the entropy functional and the boundary dictionary. Then step 5
should test nonuniqueness before introducing a new model. A correct static
entropy match alone cannot select the final theory.

The proposed published-result posterior audit, longer ringdown samplers and
all held-out evidence remain untouched. No extra fitted theory family was
introduced. All numerical jobs for this milestone have finished.
