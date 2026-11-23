# Finite-Mass Separated Stress Response

## Decision

The fixed-state, separated-point control passes. We have an exact-in-mass
quantum stress susceptibility on an exactly solvable curved background,
checked against a second numerical representation and independent scalar
normalization. This is a useful prerequisite, **not a discovery**, new
gravity, observed signal, or a black-hole frequency prediction. It does
not unify GR and quantum mechanics: it treats a quantum matter field on
a prescribed classical geometry.

The previous goal turn made progress on the quartic-sign audit. This turn
is progress on a different, finite-mass operator requirement. The standing
discovery goal remains ACTIVE. No routine permission request is needed.

## What Was Computed

Read the [frozen contract](separated_response_contract_20260918.md),
[full derivation](separated_response_derivation_20260918.md), and source
index `data/index/separated_response_sources_v1.json` first. Minimal real
scalar, Brinkmann H=diag(h,-h), chosen positive-p_v light-front state,
before conjugate points. This is not an Unruh or Hartle-Hawking state.

The two operators are local shear T_xy and (T_xx-T_yy)/2 along the central
timelike geodesic. These are NOT the previous full propagating-graviton
polarizations. With U=tau/sqrt(2), d_1=sqrt(h)U/sin(sqrt(h)U),
d_2=sqrt(h)U/sinh(sqrt(h)U), Delta=d_1*d_2 and flat limits d_i=1,

    C_flat = -m^4 J_2(m tau)Y_2(m tau)/(16pi^2 tau^4)
    C_cross = Delta^2 C_flat
    C_plus = Delta(d_1^2+d_2^2) C_flat/2.

Convention C_R=i theta<[O,O']>. This expression is for nonzero timelike
separation, future response only. It follows from the Gaussian Wick
product of the *unsubtracted* separated Wightman function. Its complex-K
Bessel representation is evaluated independently at50 decimal digits;
SciPy real J/Y functions provide the second implementation.

No absolute astronomical scale is selected. Reported h,m,tau denote
h*ell0^2,m*ell0,tau/ell0 for an arbitrary reference length ell0; response
values are in ell0^-8. They are not telescope measurements or inferred
particle parameters. The formula has no factor G because it is the stress
susceptibility, not the induced metric response.

## Evidence

- All18 frozen point settings pass. Maximum scaled double/50-digit
  comparison error3.239e-16, below the declared1e-11 threshold.
- Scalar Bessel ODE, curved Klein-Gordon equation, derivative identities,
  contour-rotated spacelike mode normalization, and reversal checks pass.
  Maximum reported high-precision residual2.089e-52 (threshold1e-30).
- The scalar commutator agrees with the known massive tail in Harte
  equation36 after dividing his Green function by4pi. That massive tail
  was already published, not discovered here:
  https://arxiv.org/pdf/1309.5020v2 .
- The full observer stress tensor contracted against source shear obeys
  the separated Ward identity at the two declared on-axis controls.
  Maximum residual2.089e-53. All four observer components and both source
  shears are included; derivatives are taken before setting x=y=0.
- Deliberately omitting the observer trace term yields residual0.00363323
  in the curved control. In flat space the same broken control is hidden
  by symmetry and yields zero. Both outcomes are retained. Passing the
  flat test alone would have been insufficient.
- Past retarded and spacelike commutators vanish in the checked controls.
  The massless strictly timelike shear tail vanishes, but the separated
  symmetric fluctuations do not. Light-cone distributions are excluded,
  not declared zero.
- The new unit tests also compare the closed shear formula with the full
  Wick tensor projection and check the response's length^-8 scaling.

For h=1,tau=1 the geometrical factors are cross1.0055776783 and
plus1.0195912686. This is not the earlier local phase ratio11; the
observables differ. The source is not yet integrated against a full
gravitational wave with its required longitudinal component.

## Time-Smearing

Two normalized C-infinity bumps, center separation0.75, half-width0.1
each. Every pair stays timelike separated by0.55 to0.95, away from
coincidence, the light cone and caustics. Fixed quadrature orders24,48,96.

| h | m | Cross, order96 | Plus, order96 |
| --- | --- | --- | --- |
| 0 | 1 | 0.00372414536874 | 0.00372414536874 |
| 1 | 1 | 0.00373036210117 | 0.00374592929427 |
| 0 | 3 | 0.347317992076 | 0.347317992076 |
| 1 | 3 | 0.347881901051 | 0.349293907076 |

Largest last-pair relative change1.014e-10, passing the fixed1e-8 gate.
This is a quadrature convergence diagnostic, not a rigorous full error
bound. These two masses and compact probes are not a low-bandwidth
decoupling study. Do not call the larger m=3 value an observational
amplification or evidence for a new particle.

Local contact/counterterm distributions do not contribute between these
disjoint supports. Their full distributional extension has NOT been
derived. This does not authorize dropping them in a metric convolution.

## Sources and Reproduction

Two versioned PDFs and receipts added716,986 bytes. Counted acquisition
total **2,178,390,914 bytes**. No download failures. Khusnutdinov v2 is
dated2026-03-16; selected Section3.1 provides modes and prescriptions,
not a claimed massive stress-loop answer:
https://arxiv.org/pdf/2508.11558v2 . Harte v2 is dated2013-10-25; selected
normal-neighborhood, world-function, determinant and scalar-tail passages
were checked. Equation36 was visually inspected on a retained page image.
This is not a complete literature, publisher-version or novelty audit.

Primary ledger:
`data/derived/separated-response-v1/response_20260918T192755324037Z.json`
SHA256 `ec9988398a405d1115c9e4a0aa9cf9a32d3ce65375f4b098c11bf5f1812e12cf`.
One worker,38.574340s,24,675-byte ledger, within120s and1MB limits.

```bash
.venv/bin/python scripts/audit_separated_response_sources.py
.venv/bin/python scripts/separated_stress_response.py
.venv/bin/python -m unittest discover -s tests -p 'test_separated_stress_response.py' -v
.venv/bin/python -m unittest discover -s tests -v
```

The first command is offline verification by default; add `--fetch-sources`
only when recovering missing PDFs. Hashes are first-retrieval integrity
receipts, not author authentication. No package installation, author-code
execution, observations, QNM solve, parameter fit, paid work, outreach or
deletion. Twelve new tests passed first run in38.652s. All **309 main tests
pass in55.182s**; separate native/ringdown suites were not rerun. No science,
test or source-acquisition failures occurred in this batch.

Exact replay compares all10 non-timing ledger fields, including the full
result, sources and dependency hashes; it passes. Replay ledger
`response_20260918T193304375180Z.json` SHA256
`af1ef91e2aa2af8aeb8803da527b5c79f0e62732ba87005be2af743057135497`.
Offline source validation passes with zero added acquisition bytes.
Logs are `data/verification/discovery_separated_*20260918.log`.

Artifact SHA256:

| Artifact | Digest |
| --- | --- |
| Script | `cbc6a8a87370a0d8c5f5e5bfabaadfe9d19a2fc5c6366f2165932d6489d919d7` |
| Tests | `0db7fcf1850615ae01a23c408c6819946cf00720317e170d7d066d65da780ae6` |
| Source index | `351f5ae59c2f5a446ce602bdeed4eddf438f8d765ee1d2f6a6bc05391bae02da` |
| Derivation | `debcd5779437514263a9f5222b26f078e046b90d77f3e541856d357d96a943be` |
| Contract | `9a9dc044e92a7ddb683ca5aa0eeb1cd6c7766edfe4129bb261c98a3caa8f488e` |
| Config | `adc06e1dd804af75a20f6636a2ca09cf5e69ed490d128e5d0f9e8acfea9f3e44` |

Checkpoint helper includes the new sources, derivation, code, tests, index,
ledgers and logs. The verified snapshot receipt is recorded in
`data/verification/discovery_separated_checkpoint_20260918.log`; this is a
local snapshot, not an off-machine backup or public research archive.

## Next Gate

Do not extend this worldline grid or interpret it as black-hole data.
The next bounded task must connect the operator to metric response:

1. Construct the full separated stress bitensor from W, retaining both
   endpoint trace/mass terms. Check both endpoint Ward identities at
   non-symmetric separated points and map its normalization to the
   existing scalar-loop tensor convention.
2. Project onto a legitimate external gravitational mode, including its
   longitudinal component. Establish the causal prescription directly
   from the commutator. As a normalization gate, recover the existing
   flat spin2 threshold proportional to beta^5 without fitting a factor.
3. Identify which contact/renormalization and global-state inputs are
   still required before a curved metric convolution. Only then freeze
   a nonlocal observable and decide whether it can improve on published
   calculations. No Schwarzschild/Unruh substitution by analogy.

General covariance of the full distribution, gravitational backreaction,
global black-hole boundary conditions and a genuinely new testable
prediction remain open. The independent local-action sign from the prior
batch stays the reference; the conflicting journal formula remains
preserved and excluded, not silently repaired.
