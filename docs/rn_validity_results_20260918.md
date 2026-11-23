# RN Validity Audit: Small Known Effect, Full Error Bound Unresolved

Date: 2026-09-18. Approved continuation of the completed RN response pilot.
The manifest and [contract](rn_validity_contract_20260918.md) were frozen
before this arithmetic. This is explicitly unblinded, post-pilot work.

**Decision: do not expand these four settings into a parameter search for an
order-one positive leading-matter lifetime shift.** Under the declared
heavy-mass/weak-loop screens, the largest padded positive envelope for that
specified contribution is **1.177414e-6** in rho=|Re(omega0)| delta_tau.
This is NOT a bound on the complete EFT or an observational sensitivity limit.
Unknown gravity coefficients, omitted terms and independent equation checks
remain unresolved. No new physics, novel theorem or GR violation established.

## Delivered Scope

1. Restored canonical charge conventions and computed mass, curvature, loop,
   field, wavelength and gravity-scale screens.
2. Derived the conditional positive envelope for eight model/setting pairs.
3. Evaluated exactly two diagnostic recipes at four saved mode settings,
   derived two pure-field density ratios, and audited a conditional discharge
   model without treating missing rates or coefficients as zero.
4. Recorded the stop decision, provenance, tests and
   [research-method shortlist](research_inspiration_shortlist_20260918.md).

No new QNM solution, parameter scan, observation, fit, holdout or MCMC was
used. The scalar/Dirac distinction is the particle in the loop; both parities
are coupled gravitational/electromagnetic perturbations, not scalar test waves.
The broader original plan is not complete: a full error-controlled validity
domain and independent RN response replication are still absent.

## Conventions And Algebra

Use the earlier ell=2, g=2 fundamental, fixed asymptotic M,Q and exp(-i omega t).
In units hbar=c=1 let kappa4^2=8 pi G, q=|Q|/M, R=1+sqrt(1-q^2),
u=mM, lambda=e^2/(16 pi^2), z=|e|/(kappa4 m), and rplus=M R.
M,Q are geometrical lengths; e is the dimensionless particle charge.
Canonical Maxwell normalization gives E=sqrt(2)|Q|/(kappa4 r^2) and
|Q_flux|=4 pi sqrt(2)|Q|/kappa4. The paper uses kappa4^2=2.

```text
A/M^2 = lambda/(180 u^2)
B/A = z^2/2
epsilon_E = |e| E(rplus)/m^2 = sqrt(2) z q/(u R^2)
B/M^2 = lambda epsilon_E^2 R^4/(720 q^2)

H_X = kappa4^2(c2_X+4c3_X), X=D or S
rho_X = h H_X/M^2 + lambda/(180 u^2) [a_X+b_X z^2/2]
rho = |Re(omega0)| delta_tau
tau0 = -1/Im(omega0), delta_tau = Im(delta_omega)/Im(omega0)^2
```

H_D and H_S are independent unknown renormalized inputs. They are not set
to zero, and rho is not the fractional lifetime change delta_tau/tau0.
All eight b_X are negative even after an outward 1e-8 coefficient padding.
Consequently the specified matter contribution satisfies, conditionally,

```text
rho_matter <= lambda max(a_X+1e-8,0)/(180 u^2).
```

For u>=10 and lambda<=0.01 the following envelopes follow directly; no
optimization or particle-parameter sampling was used:

| q | Parity | Dirac upper envelope | Scalar upper envelope |
| --- | --- | --- | --- |
| 0.3 | minus | 1.1579994e-7 | 0 |
| 0.6 | minus | 1.1774134e-6 | 0 |
| 0.3 | plus | 0 | 4.0283164e-8 |
| 0.6 | plus | 0 | 1.9576839e-7 |

Zero is an upper bound on the positive part, not a prediction of zero shift.
Even the most favourable row would require lambda/u^2 >=84.93194 for
rho_matter>=1, whereas these screens allow at most 0.0001. Increasing z only
makes the negative B contribution larger. Additional validity restrictions
cannot enlarge an envelope already taken over a larger necessary-domain set.

The 1e-8 padding exceeds observed grid/map discrepancies, but is NOT a rigorous
numerical enclosure. This is an algebraic consequence of saved coefficients,
conditional on that padding covering their errors. We have not proved its
novelty or extended it to unsampled charges, overtones, spins or angular modes.

The full expression is `rho_total = h H_X/M^2 + rho_matter + Delta_omitted`.
No finite bound on H_X or Delta_omitted was obtained. In particular, pure
gravity operators can matter at the same inverse-mass order: "omitted" does
not mean every such contribution is parametrically below every retained term.

## Screens And Diagnostics

The frozen screens are u>=10, lambda<=0.01, epsilon_E<=0.01,
sqrt(K)/m^2<=0.01, |omega|/m<=0.1, sqrt(6)/(m rplus)<=0.2,
kappa4/M<=0.1, kappa4 m<=1. These are selected power-counting diagnostics,
not universal thresholds or a proof of perturbation theory's validity.

For RN, `K=48M^2/r^6-96MQ^2/r^7+56Q^4/r^8`. Its derivative is
`-32(9M^2 r^2-21M Q^2 r+14Q^4)/r^9`. The quadratic discriminant factor is
-63, so K decreases outside the horizon; checking its horizon value bounds
this scalar there. It does not bound all derivatives of the QNM fields.
In particular, a coordinate frequency divided by sqrt(f) is not a covariant
derivative estimate at the horizon.

Recipe 1 fixes u=100, lambda=0.001, z=1. Recipe 2 fixes u=1000,
lambda=0.001, epsilon_E=0.01 and derives z at each q, without fitting.
Parity changes the saved frequency slightly but not the background geometry.

| Recipe, q | z | epsilon_E | sqrt(K)/m^2 | LCFA chi | e Phi_H/m |
| --- | --- | --- | --- | --- | --- |
| 1, 0.3 | 1 | 0.00111126 | 8.86120e-5 | 4.60548 | 0.217133 |
| 1, 0.6 | 1 | 0.00261891 | 9.55308e-5 | 2.12132 | 0.471405 |
| 2, 0.3 | 89.9883 | 0.01 | 8.86120e-7 | 0.0511787 | 19.5394 |
| 2, 0.6 | 38.1838 | 0.01 | 9.55308e-7 | 0.0555556 | 18 |

All four recipe-1 settings pass the eight power-counting screens but fail
the extra horizon local-constant-field (LCFA) diagnostic chi=1/(u epsilon_E R)
<=0.1. Their discharge estimates are null, NOT zero. All four recipe-2
settings pass those nine screens, but are NOT certified fully EFT-valid.
Recipe 2's leading-matter rho is negative for both models at all settings.
The JSON retains all component values and each pass/fail flag.

## Omitted Terms And Discharge

The proper-time expansions in Bastianelli et al., Eqs. (1.1)-(1.5), give for
a pure electric field at one loop:

```text
Dirac: L4=e^4 E^4/(360 pi^2 m^4), L6=e^6 E^6/(630 pi^2 m^8)
Scalar: L4=7e^4 E^4/(5760 pi^2 m^4), L6=31e^6 E^6/(40320 pi^2 m^8)
L6/L4: (4/7) epsilon_E^2 [Dirac], (31/49) epsilon_E^2 [scalar].
```

Exact Fraction arithmetic verifies the ratios from the cot/csc coefficients
and Gamma(4)=6. At epsilon_E=0.01 these are 5.71429e-5 and 6.32653e-5.
These are density ratios in an asymptotic expansion, not bounds on all omitted
QNM shifts. No observable remainder was calculated for RF^4, R^2F^2,
derivative terms, pure-gravity R^3, higher loops, nonlinear background/mode
response or massless nonlocal photon/graviton contributions. Independent
gravity coefficients and equation/solver replication are also unresolved.

For the conditional discharge model, start with the flat constant-field
Dirac vacuum-decay expression `2 Im L=(eE)^2/(4 pi^3) sum_n exp(-n pi/epsilon)/n^2`.
Set C=sqrt(2)|Q|/kappa4 and integrate over exterior RN four-volume per
asymptotic time. Replacing the sum by a geometric envelope and its exponent
by its horizon value gives
`Ndot <= e^2 C^2 exp(-pi/epsilon_H)/(pi^2 rplus (1-exp(-pi/epsilon_H)))`.
Assuming dilute pair production and at most one unit e discharged per pair,
the fractional charge loss in tau0 is bounded WITHIN THIS MODEL by

```text
F_D <= [4 lambda epsilon_H u^2 R/(pi gamma)]
       exp(-pi/epsilon_H)/(1-exp(-pi/epsilon_H)), gamma=|Im(M omega0)|.
F_S <= half the same absolute-sum envelope.
```

For recipe 2, log10(F_D envelope) is -133.99224 at q=0.3 and -134.03080
at q=0.6; the scalar values are lower by log10(2). These are conditional
model numbers, NOT curved-space pair-flux or black-hole stationarity bounds.
The chi check is only at the horizon and does not prove a uniform exterior
LCFA; it actually worsens with radius. Small field strength alone is insufficient.
Vacuum persistence is not generally an exact particle-number rate in curved
spacetime; Bastianelli Sec. 6 explicitly flags that limitation. Curved-space
production, transport, other species, charged Hawking emission and environmental
accretion remain outside the estimate. TH/m is small, but e Phi_H/m is 18-19.5
in recipe 2, so low temperature alone cannot exclude charged emission.
Total stationarity and full curved-space charge loss remain null everywhere.

## Resolvability And Interpretation

Melville Eqs. (3.31)-(3.33) formulate a QNM lifetime/causality criterion with
an order-one resolvability ambiguity and use a 2pi lifetime convention. Our
amplitude lifetime follows the prior RN work. Such a factor cannot promote
the calculated 1e-6 contribution to order one. This is a conjectural EFT
criterion, NOT a universal detector-noise floor or proof that no experiment
could ever measure a smaller shift. No observational detectability forecast
was made here. Positivity alone would not be a resolvable violation.

Retain this calculation as a calibration and scope-limiting result. Do not
increase the same scan's thread count, widen grids, or jump to near extremality
as an automatic response. A new proposal needs a distinct measurable mechanism,
an explicit missing coefficient/response and a credible error budget first.

## Provenance And Verification

- Config SHA256: `d29b38d623ca4f2d0ce938ec177360dbd4dca0971f5d1b3f8d5ccc4bee51758f`.
- Contract SHA256: `f0a128b07a1b6307ddef2a18a7b74fe8e8c5bf5be6c8703eafb23f39fe6dc1fe`.
- Script: `scripts/audit_rn_validity.py`, SHA256 `31b30cb12ba8622b4806e0e44f037ad62060edf508a9409d7e984e4634fa14cf`.
- Ledger: `data/derived/rn-validity-v1/audit_20260918T144923588072Z.json`.
- Ledger SHA256: `9c7f229543f9f0043ea66924578fbbbfe0d07d9c3b741ea432c1e9367ebba48d`.
- All 86 source artifact sizes/hashes rechecked, alongside frozen dependency
  hashes. Eight recipe/setting combinations, eight model/setting envelopes,
  40 normalization identities. One arithmetic run, no new QNM solves.
- Audit elapsed 0.032525 s excluding interpreter/import startup, one worker,
  mpmath 1.3.0 at 65 decimal digits; JSON 30,737 bytes. Long strings preserve
  arithmetic, not certified physical accuracy. Budgets: 30 s, 1 MB outputs.
- **206 main tests pass in 1.044 s**, including 13 new validity tests. The
  separate ringdown/native suites were not rerun. An initial scalar log-ratio
  test differed by 8.01e-65 after subtraction of O(100) logs. The test now
  reserves five guard digits with a 1e-60 absolute comparison. Original
  failure log retained; science code, inputs and results did not change.
- Offline re-evaluation exactly reproduces all nine saved result fields and
  the script/ledger hashes. This reuses the arithmetic, not independent physics.
- Logs: `data/verification/discovery_rn_validity_*20260918.log`.
- No retained source acquisitions, packages, paid services, outreach or
  deletion. Browser metadata/HTML consulted for the shortlist; its network
  traffic is not included in retained-payload accounting. Cumulative counted
  source acquisition remains 2,169,487,159 bytes. Free disk at audit was
  141,017,133,056 bytes, above the 100 GiB reserve.
- Prior frozen papers, pilot code/results, protocol and validation register
  unchanged. Checkpoint scope extended to this ledger. Local snapshots are
  not off-machine backups or public deposits. No background search remains.

Reproduce arithmetic (writes a new small ledger, no QNM solves):

```bash
.venv/bin/python scripts/audit_rn_validity.py --run
.venv/bin/python -m unittest discover -s tests -v
```

Sources reused from the pinned local PDFs: [Boyce-Santos, JHEP12(2025)017](https://doi.org/10.1007/JHEP12(2025)017)
for the response framework; [Bastianelli et al., 0812.4849v1](https://arxiv.org/abs/0812.4849v1)
for proper-time expansions, curvature corrections and the particle-production
caveat; [Melville, 2401.05524v1](https://arxiv.org/abs/2401.05524v1) for the
conjectural finite-resolvability criterion. The envelope and the simplified
exterior rate bound above are our algebraic applications, not claims made
verbatim by those authors. See the manifest for every cached source hash.
