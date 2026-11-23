# Finite gravitational quadrupole: checked within the local model

Status: FINITE_GG_MODEL_CHECKED. The previously unverified finite gg formula
survives the nonextremal moving-horizon correction and independent numerical
tests. This is not a new theory, an observation or a novelty claim.

## Result and definition

Use the canonical ell2 type-I master fields of the previous batches, fixed
ADM mass/charge, classical Rplus=1, eta=kappa^2 Qm^2/(2Rplus^2),
a=alpha Qm^2/(2Rplus^4), b=beta Qm^2/(2Rplus^4). For a unit gravitational
growing source and zero leading electric source, the first-order r^-2
master coefficient in this fixed basis is

```text
Kgg=-eta/25*[a(60-50eta+18eta^2)-b(120-80eta+24eta^2)].

Dirac b=7a/4: Kgg=a eta(150-90eta+24eta^2)/25.
```

For example, eta=1/4,a=0.01 gives Kgg=-0.0048625 in the S-only model and
+0.0129 for the full Dirac quartic relation. These are dimensionless model
coefficients, NOT observed distortions or a demonstrated instability. The
finite Dirac coefficient is positive in the tested nonextremal cases while
the restricted coefficient is negative. This need not be novel physics.

The [frozen derivation and checks](nled_finite_contract_20260918.md) establish
the horizon displacement dh=a eta/[5(1-eta)] and endpoint formula

```text
p=(r^3-eta^2/r, -sqrt(eta)(r^2-eta))
G=p^T dV p+df p'^T p', B=p^T df p', df=-a eta/(5r^6)
Kgg=-[integral_1^infinity G dr+B(1)]/5
B(1)=-a eta(3+2eta-4eta^2-eta^4)/5.
```

The kinetic and horizon terms cannot be discarded. The true horizon moves;
regularity of the fixed-r first variation makes its Wronskian vanish at the
classical horizon without setting dh to zero. The domain is nonextremal.

## Checks and an actual failed run

Fifteen cases use sqrt(eta)=1/4,1/2,3/4 and five fixed coupling choices.
Exact rational integration agrees with the formula. A separate quadrature
differentiates the FULL potential before integration, not the verified
coefficient table. Perturbed horizon roots and regular slopes independently
check the moving-horizon expansion. Sixty direct radial integrations use
DOP853/Radau, two horizon offsets and radii3,6,10.

The initial fixed-precision infinite-range quadrature FAILED in all12
nonzero-coupling cases, with discrepancies up to4.249e-15 against1e-22.
Exact identities and radial tests passed. Its ledger and exact source code
are retained, not overwritten. The [precision amendment](nled_finite_precision_amendment_20260918.md)
adds radius-dependent working digits to resolve r^-8 corrections beneath
an r^-2 background at very distant quadrature nodes. No tolerance was
relaxed and no coefficient-table integral was substituted.

The amended run passes with maximum absolute discrepancies:

| Check | Maximum |
| --- | --- |
| Full-potential integral vs exact | 9.724e-63 |
| Moving-horizon root/slope derivative | 1.625e-30 |
| Full-potential forcing vs rational series | 1.945e-62 |
| Radial response vs exact, all settings | 3.110e-9 |

The radial tolerance is1e-8. Its Wronskian subtraction scale reaches
250066.655, and the recorded roundoff proxy reaches1.111e-11. These are
diagnostics, not certified error bounds. Omitting the endpoint is rejected
in all9 applicable nonzero-a cases; omitting the far-zone integral tail is
rejected in all12 nonzero-coupling cases. Maxwell is an exact zero control.

Three algebraic formal-extremal conversions reproduce the gg entry of
[Barbosa/Fichet/de Souza AppE E.9](https://arxiv.org/abs/2602.00349v2),
with no fitted factor. They do not establish a controlled fixed-M,Q
extremal solution: that perturbation is nonuniform near eta1. The published
finite/log distinction in Section3.2 and AppE is retained, not bypassed.

## Physical interpretation still open

In the checked static map H=f(r u)', the normalized pure gravitational
source has H~4r^3 and its r^-2 response is -Kgg. An induced regular electric
source contributes its OWN sqrt(eta)eta^2/r^2 metric tail. Subtract its
entire RN source branch first. A fresh coefficient test catches omission
of that subtraction. The resulting fixed-basis metric ratio is -Kgg/4,
or -Rplus^5 Kgg/4 with dimensions.

This is not yet full gauge/worldline/contact matching or a convention-
independent measured susceptibility. The gg log is zero, but the coupled
log matrix is not. Neither its vanishing gg entry nor a finite sign change
establishes an observable. The next target is a [physically normalized
coupled scattering response](nled_scattering_next_gate_20260918.md), with
current primary-source leads and explicit flux/EFT gates. No larger static
grid is justified. Full curvature/derivative/higher-loop remainders,
lifetime, distinguishability from classical operators and sensitivity
remain unresolved. The quantum-gravity discovery goal remains ACTIVE.

## Reproduction and resources

```bash
.venv/bin/python scripts/nled_finite_response.py
.venv/bin/python -m unittest discover -s tests -v
```

Accepted primary:
`data/derived/nled-finite-v1/finite_20260918T220208261867Z.json`,
SHA25669917816b3b1da598e2e3fe1251e428531eb9452995afc7d0250475f6512651f,
118551bytes,5.266582s. Replay:
`data/derived/nled-finite-v1/finite_20260918T220354230110Z.json`,
SHA256d00880ba0b440bb9b269423eb746a968d244f42dc877373a6e92598461303129,
118552bytes,5.355876s. All scientific fields match exactly, excluding only
creation time, elapsed time and worker timings. Fifteen actual single-
native-thread workers were used. Failed initial run10.257559s, also15workers.

Thirteen focused tests passed2.920s, including fresh exact, high-precision
and radial holdouts, source subtraction and retained-failure checks.
The full-suite receipt is `data/verification/discovery_nled_finite_full_tests_20260918.log`;
its final count/time is in the audit. Separate native/ringdown tests were
not rerun. Unit fixtures are not a substitute for the complete replay.
Provenance: `data/index/nled_finite_audit_v1.json`. Checkpoint receipt:
`data/verification/discovery_nled_finite_checkpoint_20260918.log`.

No new source acquisitions; counted total2,180,650,901bytes. About130GiB
free before checkpoint,100GiB reserve. No installs, author-code runs,
observational fits/downloads, paid work, outreach, QNM solves or deletion.
