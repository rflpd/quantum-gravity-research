# Geometry Bridge: Nonuniqueness Audit

Date: 2026-09-17. Status: **PASS_KNOWN_NONUNIQUENESS_AUDIT**.
Bounded step 5 of the [geometry programme](geometry_bridge_research_plan_20260915.md)
is complete. This is a known theoretical reproduction, not a discovery, a
microscopic quantum theory, an astronomical fit or proof of quantum gravity.

## Question And Result

Can different gravitational actions give the same background geometry and
normalized linear response? In the restricted Einstein/Gauss-Bonnet (GB)
comparison below, yes. A second quantity, the sphere-entropy logarithmic
coefficient, distinguishes them. Matching one response is insufficient to
identify the dynamics.

We deliberately move to **AdS5/CFT4**, five bulk spacetime dimensions and four
boundary dimensions. This is not the preceding AdS3 example continued in place,
and not a direct model of our four-dimensional astronomical spacetime. The
ordinary GB density is topological in four bulk dimensions; it cannot supply
this local dynamical comparison there.

For a concrete constructed example, hold the effective radius and `c = 100`
fixed. Einstein gravity has `a = 100`. Choosing GB coupling `lambda = 0.05`
and retuning the bare radius and Planck normalization gives
`a/c = 0.7639320225`, so `a = 76.39320225`. The universal sphere-log
coefficient changes from `-400` to approximately `-305.572809`.
Its magnitude is **23.6068% smaller**, despite matched linear normalization.
This percentage is chosen-model arithmetic, not a measured effect in nature.

## Sourced Inputs And Local Derivation

Conventions follow [Buchel et al., pinned v2](https://arxiv.org/abs/0911.4257v2)
and [Myers and Sinha, pinned v2](https://arxiv.org/abs/1011.5819v2).
The [source ledger](geometry_bridge_nonuniqueness_sources_20260917.md) identifies
which inputs were read, which calculations were checked and which claims were
not independently proved. Set hbar, light speed and Boltzmann's constant to one.

```text
I = 1/(2 ellP^3) integral sqrt(-g) [12/L_bare^2 + R + lambda L_bare^2 X4/2]
X4 = R_abcd R^abcd - 4 R_ab R^ab + R^2
ellP^3 = 8 pi G5
f = L_bare^2/ell^2
1 - f + lambda f^2 = 0
f = 2/(1 + sqrt(1 - 4 lambda))
kappa = 1 - 2 lambda f = sqrt(1 - 4 lambda)
```

`ell` is the effective AdS radius. We use only the nondegenerate
Einstein-connected branch, `lambda < 1/4`, and a positive Planck normalization.
The sourced linearized operator is the Einstein operator times `kappa` on
this background. We check coefficients, not its full tensor derivation for
arbitrary perturbations. With `N = pi^2 ell^3/ellP^3` and `x = lambda f`, the
sourced central-charge dictionary is

```text
c = N (1 - 2x)
a = N (1 - 6x)
C_T = 40 c/pi^4
```

Here `C_T` normalizes the boundary stress-tensor two-point function; `a` fixes
the sphere's universal entropy logarithm. They are dimensionless; both radii
have length units and `ellP^3` has length cubed units. Algebraic matching gives

```text
ellP^3 = pi^2 ell^3 kappa/c_target
L_bare = ell sqrt(f)
kappa/ellP^3 = c_target/(pi^2 ell^3)
a/c = 3 - 2/sqrt(1 - 4 lambda)
lambda = 1/4 - 1/(3 - a/c)^2
```

Thus fixed `ell` and `c` leave a continuous ambiguity. Measuring `a/c` would
resolve this restricted coupling ambiguity, not identify an arbitrary action.
The inverse is algebra, not a parameter fit. For parameters `(N,x)` and outputs
`(c,a)`, our Jacobian is

```text
J = [[1 - 2x, -2N], [1 - 6x, -6N]]
det(J) = -4N
```

The `c`-only row has rank one; both rows have rank two for positive `N`.
Complex-step numerical derivatives check this result. No observational errors
or theoretical truncation errors have been propagated into an inference.

## Independent Numerical Controls

**Constant curvature.** We construct the Lorentzian orthonormal metric and
`R_abcd = k (g_ac g_bd - g_ad g_bc)`, with `k = -1/ell^2`, then contract the
Ricci tensor, GB density and GB field tensor directly. The analytic targets are

```text
X4 = D(D-1)(D-2)(D-3) k^2
H_ab = -(D-1)(D-2)(D-3)(D-4) k^2 g_ab/2
```

In D=5, the vacuum residual is
`G_ab - 6 g_ab/L_bare^2 + lambda L_bare^2 H_ab/2`.
Its largest absolute component is `1.021405182655144e-14` in the chosen units.
D=3 and D=4 controls give vanishing local GB tensors on these backgrounds.
These finite tensor checks are not a proof of topological behavior for all metrics.

**Sphere logarithm.** The vacuum hemisphere `z^2 + rho^2 = R_ball^2` has
intrinsic curvature scalar `-6/ell^2`. The stationary GB entropy density gives
a bulk/bifurcation contribution `S = 8 a I(r)`, with `r = epsilon/R_ball` and

```text
I(r) = integral_r^1 sqrt(1-t^2)/t^3 dt
     = sqrt(1-r^2)/(2r^2) - acosh(1/r)/2
I_sub(r) = I(r) - 1/(2r^2)
         = -1/2 + log(r)/2
           + integral_r^1 -t/[2(1+sqrt(1-t^2))^2] dt
S_sub = -4 a log(R_ball/epsilon) + constant + O(r^2)
```

Quadrature uses the stable subtracted integrand. Its prefactor is evaluated
from the intrinsic entropy density and radii, then compared with the separate
`a` expression. Adjacent cutoff slopes approach `-4a`; their maximum relative
error is `1.3525688692311636e-5`, below the frozen `1e-4` gate. This remaining
drift is finite-cutoff behavior. We do not reconstruct the full regulated
entropy, boundary terms or a microscopic density matrix. Both routes assume
the same holographic dictionary; their agreement is not independent evidence
that the dictionary describes our universe.

**Necessary screens.** In this GB family `t4 = 0` and
`t2 = 24x/kappa = 6(1-a/c)`. The tensor, vector and scalar energy-flux factors
are `1-t2/3`, `1+t2/6` and `1+t2/3`. Nonnegative factors require
`-7/36 <= lambda <= 9/100`. This is a necessary screen, not a certificate of
UV completion, all-background stability or general causality.
`t2` derived from `a/c` is not another independent piece of evidence.

Negative controls reject the untuned Planck normalization, the other vacuum
root's negative kinetic coefficient at lambda=0.05, and lambda=-0.25 and 0.12:
both latter cases have positive kinetic coefficients but negative energy flux
in a channel. Endpoints of the accepted grid test saturation, not robustness.

## Execution And Provenance

Final output:
`data/derived/geometry-bridge-v1/nonuniqueness_20260917T084443898350Z/`.
All **21 gate categories** pass across 28 matched models, 84 entropy slopes and
eight dimension controls. The grid has seven couplings, two radii, two target
central charges and four cutoffs. This is synthetic control work.

All **118 main-environment tests pass**, including 16 new tests. Separate
ringdown/native suites were not rerun. Plot inspected and labels legible.
One worker, one inner numerical thread and one HTTP transfer at a time were
used. The numerical batch took 0.04660 seconds, excluding Python startup,
plotting, reading and documentation; 32 workers would not help this tiny batch.

Four PDFs total 2,690,124 bytes, or **2,691,615 including receipts**.
Adding these retained source bytes to the prior counted 2,112,306,200 gives
**2,114,997,815 bytes**. This is the acquisition ledger, not the entire
workspace size or total network traffic. The 10,000,000-byte PDF allowance and
10 GiB cumulative acquisition envelope remain respected. No raw data deleted,
astronomical downloads, MCMC, held-out inspections or additional fitted theory
families. Parent protocol, predecessor and validation-register hashes remain
unchanged. No benchmark rerun was needed.

```text
config SHA256: ab2ca9c167b9cacab5da868e05913de9c31fad328eb5256ca2db3a55c5ab3a65
runner SHA256: 671259ae6945d5184e2e5a88945caffc8d20d7c2c83a4dd0bbc6735badcfc65f
```

The config was frozen before downloads and execution. A draft dependency-hash
typo was corrected before those actions, not after seeing numerical results.
The output contains script/config/dependency snapshots and `SHA256SUMS`.
Source receipts use first-retrieval hashes, not publisher attestation.

```bash
.venv/bin/python scripts/geometry_bridge_nonuniqueness.py --fetch-sources
.venv/bin/python scripts/geometry_bridge_nonuniqueness.py
.venv/bin/python -m unittest discover -s tests -v
```

The first command verifies the cached PDFs or acquires them when absent;
the second is offline and creates a new timestamped result directory. Logs:
`data/verification/geometry_nonuniqueness_sources_20260917.log`,
`geometry_nonuniqueness_initial_tests_20260917.log`,
`geometry_nonuniqueness_benchmark_20260917.log` and
`geometry_nonuniqueness_full_tests_20260917.log` in the same verification directory.
Checkpoint scope includes the new source cache, code, tests, results and notes.
Local archives are not an off-machine backup or a published research record.

## What Remains Open

Steps 1-5 have bounded completed milestones; **steps 6-10 remain open**.
The next step is Lorentzian time/causality and the information absent from
equal-time entropy. The flux screen here does not finish that step. Our toy
discriminator also does not finish step 8's physical prediction/uncertainty
work. No mapping to Mercury, JWST or GW250114 exists for this benchmark.

The user's challenge about model capability is important: ambitious research
and honest uncertainty must coexist. We have not shown that our approach can
solve unification, nor that it cannot. Test counts and known reproductions do
not measure distance to a final theory. A worthwhile new result would require
a new derivation, a previously unrecognized obstruction or an independently
testable prediction, followed by adversarial and external checks. Do not label
the constructed percentage difference above a discovery or promise success on
the basis of a model's capabilities.
