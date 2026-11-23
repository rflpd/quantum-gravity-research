# Complete quartic electromagnetic logarithm: checked model result

Status: COMPLETE_QUARTIC_NLED_LOG_CHECKED. This is conditional progress in
an established local action, not a quantum-gravity discovery, an observation
or a claim of priority. Standing goal ACTIVE.

## What changed

The previous batch obtained the difference caused by the second field
invariant. This batch obtains the entire ell2, type-I logarithmic response
matrix, with both quartic electromagnetic operators retained. In the
canonical master basis with growing source r^3 I,

```text
L=Fcal-alpha Fcal^2-beta Gcal^2
a=alpha Qm^2/(2Rplus^4), b=beta Qm^2/(2Rplus^4)
eta=kappa^2 Qm^2/(2Rplus^2), mu=1+eta
Psi1=U/r+[Clog log(r/Lscale)+Kfinite(Lscale)]/r^2+...

Clog=[[0, (24/5)sqrt(eta)(a-b)],
      [(24/5)sqrt(eta)(a-b), (18/5)mu(3a-2b)]].
```

The known Dirac quartic relation b=7a/4 gives mixed and electric diagonal
entries respectively -3/4 and -1/6 of the restricted b=0 result, using
the same a and conventions. Both gravitational diagonal logs vanish;
their ratio is undefined, not zero. A pure beta operator changes this
response without changing the magnetic background. The quartic Born-Infeld
relation b=a cancels the mixed log.

This demonstrates why a background-only truncation cannot supply the full
Dirac response. The restricted theory is nevertheless a legitimate model;
this result does not establish an author error. A log sign reversal does
not establish a sign reversal of the total response or an instability.

## Independent checks

The [derivation](nled_log_derivation_20260918.md) and
[frozen contract](nled_log_contract_20260918.md) record the conventions.

- Twenty fixed cases: four charges times Maxwell, S-only, dual-only,
  Born-Infeld-quartic and Dirac-quartic couplings.
- Exact rational far-zone recurrence and independent Green-integral
  residue agree, retaining the background kinetic contribution.
- Compact and expanded full potentials have the same x^6,x^7,x^8 Taylor
  coefficients. Maximum discrepancy at 75 digits: 6.909e-77.
- Independent finite-radius amplitude derivatives agree to 2.160e-78.
- Eight full-potential Green quadratures on r=2..10 agree with the exact
  antiderivative to 1.056e-75, below the frozen 1e-60 tolerance.
- Twelve charge/unit conversions reproduce the restricted magnetic
  Eq5.13 of [Barbosa/Fichet/de Souza](https://arxiv.org/abs/2602.00349v2).
  Three formal extremal electric comparisons reproduce AppE EqE.10.
  No normalization factor was fitted. These are coefficient checks, not
  integrations at an extremal horizon.

The full-potential checks use the independently published equations in
[Nomura/Yoshida](https://arxiv.org/abs/2111.06273v2). Both versioned PDFs
were already retained locally. The official arXiv version page was checked;
no new PDF or data acquisition was needed. This is internal independent
method verification, not external replication or an exhaustive novelty audit.

## Reproduction

```bash
.venv/bin/python scripts/nled_log_response.py
.venv/bin/python -m unittest discover -s tests -v
```

Primary ledger:
`data/derived/nled-log-v1/log_20260918T214003881200Z.json`,
SHA256 `1a8fc89fd3ff08b983a798151432e4b355905e81495bb3e0df017ece8463c110`.
Four actual single-native-thread worker processes; 14.883360 seconds;
93,977 bytes. Independent replay:
`data/derived/nled-log-v1/log_20260918T214315640304Z.json`,
SHA256 `f0ca9a2d0dff994cd450493e160add101471853388cbb3cbc56f8d2fde99f0ab`;
15.008935 seconds; 93,977 bytes. All fields agree exactly except creation
time, elapsed time and worker timings. Comparison receipt:
`data/verification/discovery_nled_log_comparison_20260918.log`.

Eleven focused tests passed in 0.098 seconds. All 392 main tests passed in
66.011 seconds. Focused tests include fresh rational and numerical holdouts,
source-unit changes, domain errors and saved-batch checks. Unit tests do
not rerun every numerical case; the separate full replay does. The native
and separate ringdown suites were not rerun. Provenance is collected in
`data/index/nled_log_audit_v1.json`; checkpoint receipt:
`data/verification/discovery_nled_log_checkpoint_20260918.log`.

## Limits and next calculation

No finite asymptotic Love constants, complete worldline normalization,
full gravitational EFT remainder, lifetime or observational sensitivity
have been established. Curvature, derivative and higher-loop terms are
not supplied by this local quartic electromagnetic calculation. Its weak
truncation must not be extended through a strong-field horizon.

Since the gg log is zero, the next directly gravitational quantity is the
finite gg response. The [next gate](nled_finite_gravity_next_gate_20260918.md)
records an UNCHECKED closed-form lead and the required moving-horizon,
endpoint and independent radial-solver tests. It is not an accepted result.

New counted acquisition: zero bytes. Cumulative counted source acquisition:
2,180,650,901 bytes. Disk reserve remains 100 GiB; approximately 131 GiB
free before checkpoint. No installations, observation downloads, fits,
author-code execution, QNM solves, paid work, outreach or deletion.
