# Coupled scattering: a checked conditional model contrast

Status: COUPLED_SCATTERING_MODEL_CHECKED. The second electromagnetic
invariant changes physically normalized asymptotic absorption/conversion
probabilities in the specified local matter-loop model. This is not an
observed black hole, a full EFT prediction or a discovery/priority claim.

## Concrete result

The pilot uses magnetic charge parameter eta0.5, g0.3, ell2. chi_h is
defined at the classical horizon radius, not the shifted radius. At
chi_h100 and omega Rplus0.5:

| Model | Gravitational absorption | Reflected gravity-to-electric conversion |
| --- | --- | --- |
| RN baseline | 0.116163249683 | 0.234306223354 |
| S-only, same corrected background as full | 0.116302032336 | 0.234163528581 |
| Full two-invariant Dirac local action | 0.121185261901 | 0.236998061597 |
| Full minus S-only | 0.004883229565 | 0.002834533016 |

Thus absorption changes from about11.63% to12.12%, a difference of0.4883
percentage points, while reflected conversion increases by0.2835 percentage
points. The comparison isolates a response operator: full and S-only have
the SAME background, horizon and A=L_F. They differ in E=L_F-2Fcal L_GG.
The RN baseline already has conversion; the calculation does not discover
conversion itself. No detector sensitivity or source population is assumed.

At the other frozen frequency omega Rplus0.2, full-minus-S-only absorption
is4.377201950e-7 and conversion9.952930459e-6. Both strong-field contrasts
exceed the observed numerical spreads. In the weak chi_h0.01 control,
most contrasts are unresolved. The1.0064e-9 absorption contrast at omega0.5
passes the declared10-times-spread heuristic, but that is not a certified
error bound or an independent physical effect detection; it is not the
headline result. No tolerance or resolution criterion was tuned afterward.

## Why these probabilities have a physical normalization

The [frozen contract](nled_scattering_contract_20260918.md) derives equal
asymptotic energy weights for u and v, not merely a symmetric equation.
Original [Nomura/Yoshida/Soda](https://arxiv.org/abs/2004.07560v2) supplies
the quadratic action3.40 and reconstruction3.43-3.47. Combining its
gravitational master with [Martel/Poisson](https://arxiv.org/abs/gr-qc/0502028v1)
Eqs5.17-5.18 and6.16 gives CPM=2kappa u and, for a normalized real harmonic,

```text
P_g=ell(ell+1)(ell-1)(ell+2) omega^2 |u|^2/4
P_e=ell(ell+1)(ell-1)(ell+2) omega^2 |v|^2/4.
```

The second equality follows separately from the asymptotic Maxwell stress
tensor. Six angular quadratures and nonunit-G tests verify the harmonic
factors. Only radiation-zone relations from Schwarzschild are used; its
interior operator is not substituted for our charged coupled system.
The original NLED action supplies the conserved bulk Noether current.
We did not independently vary the entire4D metric action.

The computed matrices obey Abs=T^dagger T=I-R^dagger R. Gravitational
absorption is Abs_gg; reflected conversion is |R_eg|^2. The total horizon
absorption is meaningful here; individual horizon channel labels are not
asserted to be uniquely separated gravitational/electric energy fluxes.

## Numerical controls

Sixteen fixed cases include RN, full/S-only weak and strong fields,
weak quartic-Dirac calibration and two strong-field profile grids. Sixty-four
radial integrations use DOP853 and real-block Radau, horizon offsets1e-5
and1e-6, extraction radii120/240 and asymptotic Jost orders6/8. There are256
adopted extraction samples. The full proper-time action, NOT the quartic
truncation, is used at chi100. No frequencies were optimized for contrast.

| Diagnostic | Maximum |
| --- | --- |
| Scattering flux closure | 4.857e-11 |
| Reciprocity | 3.137e-13 |
| Probability-matrix solver/offset/radius/order spread | 7.653e-11 |
| Profile-grid change | 1.458e-12 |
| Weak full/quartic change | 1.016e-13 |
| Incoming matrix condition | 54.502 |
| Initial horizon flux defect | 1.757e-8 |
| Jost self-flux defect, all extraction settings | 1.785e-9 |
| Jost self-flux defect, reference extraction | 6.884e-14 |

These pass the frozen1e-7 numerical and1e-6 profile tolerances. The
initial horizon flux was NOT rescaled to force agreement. Flat exact
centrifugal Jost waves, RN constant-basis diagonalization, physical angular
flux and a fresh RN radial holdout also pass. Empirical spreads are not
rigorous error bounds; correlated errors remain possible.

Doubling T deliberately fails flux balance. More importantly, replacing
the Jost basis by finite-radius plane waves STILL passes flux balance yet
shifts probabilities by up to1.124575e-4. This retained negative control
demonstrates why conservation alone does not establish correct scattering.

## Reproducibility and retained failure

The first attempt failed during JSON serialization of a numpy.bool in an
angular-control flag. It wrote no scientific ledger; no result is claimed
from that attempt. The exact original code and traceback are retained.
The [serialization amendment](nled_scattering_serialization_amendment_20260918.md)
fixes only that output conversion, with a regression test. All scientific
settings remain unchanged.

Accepted primary:
`data/derived/nled-scattering-v1/scattering_20260918T222220511549Z.json`,
SHA256f037c1286bbcd131f2005de2c8ff2bf164a356678e127095ca85e4fd12add54a,
1019831bytes,68.737247s. Replay:
`data/derived/nled-scattering-v1/scattering_20260918T222414516155Z.json`,
SHA256169f3f2924dfaf702110e2679d8c5df968728089b4a64ac0f6ce84dfe54fe28e,
1019829bytes,68.026828s. All scientific fields agree exactly; only creation
time, elapsed time and worker timings differ. Both used16 actual worker
processes, one native thread per worker. The parent process has additional
library threads; this is not a claim that the whole process tree has16threads.

Sixteen focused tests passed0.448s; all421 main tests passed71.325s.
Separate native/ringdown suites were not rerun. Fixture tests are not a
substitute for the separate complete replay.

```bash
.venv/bin/python scripts/nled_scattering_response.py
.venv/bin/python -m unittest discover -s tests -v
```

## Prior art, limits and next decision

[Pradhan et al.2607.24982v1](https://arxiv.org/abs/2607.24982v1),
SectionsIII/VIII, already studies canonical coupled NLED scattering in a
different generalized Hayward completion. Its matrix flux convention
agrees with the one independently derived here. Its numerical values
are NOT a reference solution for this Dirac model and were not copied.
The literature review does not establish novelty or external replication.

The [next gate](nled_scattering_validity_next_gate_20260918.md) prioritizes
an independent cross-solution integral and the omitted curvature/gradient/
higher-loop error budget, not more frequency points. The retained
Bastianelli/Davila/Schubert0812.4849v1 Eq4.6 provides a relevant all-field,
leading-curvature/derivative starting point, but has not been reduced or
varied for this observable. mRplus1000 and omega/m<=0.0005 are necessary
scale examples, not a full bound. Lifetime, available magnetic black holes,
measurement reach and discrimination from classical effective operators
remain unresolved. No quantum-gravity discovery is established.

Two new pinned PDFs plus receipts add1,195,914bytes; counted acquisition
total2,181,846,815bytes. Source gate and all provenance are in
`data/index/nled_scattering_audit_v1.json`; checkpoint receipt
`data/verification/discovery_nled_scattering_checkpoint_20260918.log`.
No author-code execution, installs, observations, QNM solves, paid work,
outreach or deletion. Standing goal ACTIVE.
