# RN Numerical Pilot: Baseline And Response Controls Pass

Date: 2026-09-18. The user approved the next recommendation in the
[response-input audit](dirac_response_audit_results_20260918.md).
The [pre-run contract](rn_response_pilot_contract_20260918.md) and
`config/discovery_rn_response_pilot_v1.json` were frozen before mode outputs.

**Result: the bounded numerical pilot passed.** We now have computed
first-order response coefficients for the coupled gravitational/electromagnetic
fundamental mode, in both parities, at two moderate nonzero black-hole charges.
The underlying RN baseline, numerical convergence and specified null controls
passed. This supplies a previously missing numerical input, not a new theory,
observed black hole, proven lifetime bound or violation of GR.

## Approved Tasks

| Task | Delivered | Limit |
| --- | --- | --- |
| 1. Reproduce baseline | 36 cases: Q/M=0,0.3,0.6; two parities; degrees 24,36,48; 35/55 decimal digits | Independent continued-fraction reference at Q=0; charged cases checked against a separately transformed axial equation and parity equality, not a second independent charged-hole solver |
| 2. Evaluate responses | 16 cases: Q/M=0.3,0.6; two parities; degrees 36,48; 35/55 digits; c4 through c8 | Local implementation of published equations; not an independent derivation of the EFT equations |
| 3. Check controls | 201 baseline and 177 response checks pass, including null directions | Finite settings and empirical convergence, not rigorous global error bounds |
| 4. Apply matching | Scalar/Dirac H,A,B response coefficients, with a second c-basis conversion | H, particle mass and charge remain unspecified; no complete EFT-domain or finite-resolvability test |

All jobs finished. No automatic wider scan, near-extremal extension or fit is
running. Original Dirac-plan step 4 still needs the heavy-mass, field-strength,
derivative, loop and discharge validity assessment; steps 5-7 are not complete.

## 1. Known-Physics Baseline

Set geometrical M=1, kappa4^2=2, ell=2, g=2, fixed asymptotic mass and charge,
with exp(-i omega t). Q below is BLACK-HOLE charge; it is not the loop particle's
charge e. The selected mode is continued from the Schwarzschild gravitational
fundamental. It is neither a scalar test-field mode nor an observational fit.

Finest-grid, 55-digit-arithmetic axial results, rounded for display:

| Q/M | Re(M omega) | Im(M omega) |
| --- | --- | --- |
| 0 | 0.373671684418 | -0.088962315689 |
| 0.3 | 0.376196782563 | -0.089212945846 |
| 0.6 | 0.386217469406 | -0.089813674987 |

The installed [qnm implementation](https://qnm.readthedocs.io/en/latest/_autosummary/qnm.schwarzschild.tabulated.html)
was used for a fresh Schwarzschild continued-fraction solve, rather than our
collocation method. It returned 0.37367168441804155 - 0.08896231568893610 i,
estimated continued-fraction residual 5.61e-16, depth 301. This residual is not
itself a rigorous frequency error bound. Maximum local Q=0 disagreement was
8.80e-16. The charged modes were tracked sequentially within each independent
parity/grid/precision chain; no alternative mode was selected for its shift.

Other maximum baseline diagnostics:

| Check | Measured maximum | Frozen ceiling |
| --- | --- | --- |
| Frequency drift, degree 36 to 48 | 9.02e-13 | 1e-7 |
| Frequency drift, 35 to 55 digits at degree 48 | 1.65e-24 | 1e-9 |
| Plus/minus frequency difference, degree 48 | 5.16e-17 | 1e-7 |
| Off-grid relative ODE residual, all grids | 3.79e-8 | 1e-5 |
| Independently transformed axial coefficient identity | 3.81e-35 | 1e-20 |
| Frequency-forcing derivative identity | 6.82e-35 | 1e-20 |

The off-grid points lie between the collocation points. This tests the
interpolant beyond the linear-system rows, but is not a continuum supremum
bound. The high-precision strings in the artifacts preserve arithmetic;
they do NOT imply 55 verified digits of physical accuracy.

## 2. Response Calculation And Controls

The input is the hashed published supplement of
[Boyce-Santos, JHEP12(2025)017](https://doi.org/10.1007/JHEP12(2025)017),
interpreted using Eqs. (2.14)-(2.16), (3.17) and Sec. 4.1. The numerical
method is local Chebyshev-Lobatto collocation and a bordered linear solve,
using NumPy/SciPy for initial eigenvalue seeds and mpmath for refinement.

Only integer arithmetic, whitelisted variables, arithmetic operations and
square roots from the equation files are evaluated. No Mathematica kernel,
notebook, Python eval/exec, author imports or general-purpose author commands
run. This batch newly authorizes mathematical formula evaluation; the earlier
static audit did not. The original raw ZIP is unchanged.

The horizon/infinity factors have already been removed by the published
coordinate/field transformation. Endpoint rows impose the resulting regularity
equations. Y(0)=1 fixes the baseline normalization and zeta(0)=0 fixes the
response ambiguity. At fixed M,Q we solve for the complex derivative
`delta_omega_i = partial omega / partial c_i` at zero EFT coefficients.

Controls evaluated at every response setting:

```text
delta_omega_4 = 0
delta_omega_5 + delta_omega_7/2 - 2 delta_omega_8 = 0
delta_omega_7 - 2 delta_omega_8 = 0   [plus parity only].
```

The first two are field-redefinition nulls in these units; the third is the
known even-parity axion null. Maximum null magnitude: **2.64e-12**. Maximum
response grid drift: **2.63e-12**; precision drift: **2.99e-25**. Maximum
bordered-system relative residual: **9.30e-40**. Every value passes the
predeclared absolute-plus-relative checks; no tolerance was relaxed.

These checks catch implementation and convention errors. Some relations are
already present algebraically in the supplied forcing functions, so they
must not be counted as statistically independent evidence for the physics.
This moderate-charge pilot does not reproduce the paper's n=300, at-least-
100-digit near-extremal calculation or every point in its response curves.

## 3. Scalar Versus Dirac: Concrete Output

Use the earlier matched coefficients, independently cross-checked against
[Cheung-Remmen Eq. (3.8)](https://arxiv.org/abs/1407.7865v4). The previously
recorded printed charge-power discrepancy remains separate; we do not silently
alter the published fermion benchmark or claim its authors confirmed an erratum.

The dimensionless lifetime correction is

```text
rho = |Re(omega0)| delta_tau
delta_tau = Im(delta_omega) / Im(omega0)^2

A = e^2/(2880 pi^2 m^2)
B = e^4/(5760 pi^2 m^4 kappa4^2)
H_X = kappa4^2(c2_X + 4 c3_X),  X=D or S.

rho_D = h H_D + a_D A + b_D B
rho_S = h H_S + a_S A + b_S B.     [M=1]
```

For arbitrary M, use the same dimensionless Q/M and divide H,A,B by M^2.
Particle m and e enter A,B; no values were selected. H_D and H_S remain
independent renormalized gravity inputs, not zero or automatically equal.

Computed coefficients, rounded to eight significant digits:

| Q/M | Parity | h | a_D | b_D | a_S | b_S |
| --- | --- | --- | --- | --- | --- | --- |
| 0.3 | minus | -0.0032317235 | 0.20843987 | -0.082782220 | -0.055744083 | -0.0070847419 |
| 0.6 | minus | -0.065546161 | 2.1193440 | -1.6996734 | -0.076479598 | -0.13335570 |
| 0.3 | plus | -0.00054482072 | -0.12867475 | -0.0087171316 | 0.072509684 | -0.0038137451 |
| 0.6 | plus | -0.019244410 | -0.12743388 | -0.30791056 | 0.35238309 | -0.13471087 |

For example, at Q/M=0.6 the curvature-photon A contribution is negative for
the Dirac loop in plus parity but positive for the scalar loop. In minus
parity those signs reverse. The B contributions are negative at all four
sampled settings. These are computed components of the response, not a
statement that either complete matter theory always increases/decreases the
lifetime. The relative A/B weight and the independent H_X contribution matter.

The second conversion uses the original c4-c8 responses directly:

```text
Dirac A direction:  5 c4 - 26 c5 + 2 c6
Scalar A direction: -2.5 c4 - 2 c5 - c6
Dirac B direction: -20 c7 + 56 c8
Scalar B direction: 2.5 c7 + 2 c8
H direction: c5 (equivalent response after invariant reduction).
```

Here a "direction" means the indicated linear combination of response
derivatives, not adding Wilson coefficients with different dimensions.
The direct and invariant conversions agree within **1.44e-12** over 24
coefficients. Maximum empirical grid drift of a converted coefficient is
8.73e-10; maximum precision drift is 5.41e-23. These small drift estimates
do not cover missing EFT terms, renormalization inputs or equation errors.

**Interpretation:** there is now a concrete numerical scalar/Dirac comparison
in the chosen theoretical laboratory. A universal multiplicity rescaling
would be wrong. No novelty, resolvable conjecture violation or experimental
test is established by this table.

## 4. Reproducibility And Resources

Science run:
`data/derived/rn-response-pilot-v1/run_20260918T131931992807Z/`.

Key files are `inputs.json`, `reference.json`, the 36 `baseline_*_Q*.json`
files, 16 `response_*_Q*.json` files, `baseline_gate.json`,
`response_gate.json`, `matching.json`, `summary.json`, and `artifacts.json`.
The per-case files retain complex modes, eigenvectors, response vectors,
residuals and the input expression hashes. The artifact manifest covers 86
files, 861,069 bytes before the manifest itself.

Offline verification:
`data/derived/rn-response-pilot-v1/verification_20260918T132531866157Z.json`.
It checks all 86 size/hash pairs, exact case coverage, finite numbers, frozen
inputs and run-code hashes, recomputes all 378 gates, and checks the direct
coefficient map. This reuses the gate code; it is not a second QNM solver.
The earlier verification ledger is retained, not overwritten.

Execution used up to **12 worker processes, one inner thread each**. Baseline
continuation is sequential within a chain; independent chains/responses run
concurrently. Wall time **75.801835 s**, aggregate worker wall time including
startup/polling **543.294640 s**, maximum individual-worker peak RSS
**603,582,464 bytes**. This is not simultaneous total RSS. Limits were
1,800 s batch wall, 12,000 s aggregate, 600 s per worker, 50 MB outputs.

The only new retained payload was the **536,198-byte mpmath 1.3.0 wheel**,
copied from pip's cache, hash-verified against PyPI and installed offline
without dependencies. It is pinned in `requirements-rn-pilot.txt` and retained
under `data/raw/physics-bridge-references/rn-pilot-dependency-v1/`.
No new astronomy data or research-paper download occurred. Cumulative counted
acquisition/storage of source payloads is now **2,169,487,159 bytes**. Installed
package expansion and checkpoint copies are additional local storage, not
counted again as source payloads. Free disk after the run was
141,079,629,824 bytes, above the 100 GiB reserve.

Installed numerical versions: numpy 2.5.3, scipy 1.18.1, mpmath 1.3.0,
qnm 0.4.4. The initial unit test mistakenly expected chained integer powers;
that syntax is outside the frozen restricted grammar. The test was corrected,
the initial failure log retained, and no parser restriction or science
tolerance was relaxed. There was one scientific run, no failed science case
and no scientific rerun. The verifier later gained explicit finite-value
checks; the science code and artifacts were unchanged.

All **193 main software tests pass**, including 15 new tests for arithmetic
safety, spectral kernels, frozen inputs, serialization, artifact tampering,
finite-value checks and null-gate sensitivity. Separate ringdown/native suites
were not rerun. Logs: `data/verification/discovery_rn_*20260918.log`.

Recheck without running modes:

```bash
.venv/bin/python scripts/verify_rn_response_pilot.py data/derived/rn-response-pilot-v1/run_20260918T131931992807Z
.venv/bin/python -m unittest discover -s tests -v
```

The numerical entry point is `scripts/rn_response_pilot.py --run`. Do not
automatically repeat this completed batch or enlarge its grid/domain. Freeze
any next scientific changes separately. Local checkpoint scope includes the
dependency wheel, run artifacts, code, tests and documentation; it is a local
snapshot, not an off-machine backup or public research deposit.

## Next Decision

**Proceed to a bounded EFT-validity/error audit, not a broader parameter scan.**
Use these four response settings to determine which combinations of particle
mass, charge and black-hole scale simultaneously satisfy heavy-mass, small
curvature, weak local field, derivative and loop expansions, plus negligible
discharge over the mode lifetime. Keep H_X explicit and account for neglected
operators and the conjecture's finite-resolvability ambiguity.

Before promoting any surprising sign or apparent violation, require an
independent charged-mode/response formulation or a quantitatively matched
published nonzero response benchmark. If no effect can exceed all errors
inside the controlled domain, report that limit rather than chase a larger
uncontrolled signal. This next audit is a recommendation, not executed here.

Parent protocol, validation register, old proposals, audit results and frozen
contracts remain unchanged. No observations, fits, holdouts, MCMC, paid work,
outreach or deletion. The long-term quantum-gravity goal remains unresolved.
