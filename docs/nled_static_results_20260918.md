# Static physical-field map and far-zone logarithm

**Decision: conditional reconstruction checked; no discovery.** We can now
state what the finite static master solutions mean as metric and electric
fields. Direct physical equations reproduce their radial response, and the
missing-invariant far-zone log coefficient is obtained without numerical
fitting. This is progress within known-action physics, not a new theory,
astronomical detection or complete QED+gravity prediction.

Read the [derivation](nled_static_derivation_20260918.md),
[frozen contract](nled_static_contract_20260918.md), and
`data/index/nled_static_audit_v1.json` for conventions and evidence.

## What changed

The1/omega master definition has a regular static reconstruction when the
master field is finite: h1 vanishes, but h0 remains finite. The electric
potential includes a metric term that must not be dropped. Keeping it gives
an explicit boundary ensemble H=h0/kappa, B=-delta A_t/(s Y_lm), s=sqrt(2)
for ell2. This differs from holding the canonical master variables fixed.

For the same g0.3,eta0.5,chi_h100 model, the full-minus-S-only field-gradient
contrast R DeltaD_phys is:

| R | H,H | H,B | B,H | B,B |
| --- | ---: | ---: | ---: | ---: |
| 3 | 1.83899349e-4 | 1.81968518e-3 | -8.10661524e-4 | -7.00765911e-3 |
| 10 | 1.12900048e-6 | 5.82432705e-5 | -2.25073298e-6 | -5.06037626e-5 |
| 30 | 8.51172341e-9 | -6.81328032e-7 | -6.39225582e-9 | 3.99514058e-6 |

Sign changes relative to the previous canonical response are not a new
instability: the fixed boundary data and the response definition differ.
The equation-normalized flux matrix, not this raw gradient matrix, obeys
reciprocity. Weakchi_h0.01 contrasts, particularly at R30, compete with
numerical subtraction errors and are not claimed resolved in every entry.

There is also an exact log DIFFERENCE for ell2, with growing canonical
source normalized to r^3 I:

```text
Delta Clog = -3c/10 [[0,4sqrt(eta)],[4sqrt(eta),6(1+eta)]]
c=7lambda chi_h^2/15, lambda=g^2/(12pi^2).
```

This changes the mixed and electric log coefficients, but not the leading
gg coefficient. It does not determine either complete model matrix or its
finite, scale-dependent tidal constants. Known logarithmic-response methods
already exist; the complete convention/prior-art comparison is still open.

## Checks and resources

Six45-digit state-map checks give maximum residual2.243e-44 and symplectic
error1.402e-45. Deliberately removing the metric term fails in every case,
with residuals0.874 to45.713. Three rational-charge log recurrences have
exactly zero residual. Four physical cases, two offsets and two physical
solvers give16 direct integrations plus8 fresh master integrations.

Maximum scaled discrepancy across all numerical controls is2.827e-12;
direct/master gradient discrepancy1.776e-12; flux-symmetry discrepancy
4.118e-13. Maximum physical-source matrix condition is391.447. These are
observed checks, not guaranteed physical error bounds. The raw equations
and master equations share a published derivation and horizon series; there
is no external independent replication or full independent4D metric variation.

Primary:
`data/derived/nled-static-v1/static_20260918T212223689667Z.json`,
SHA256 `fe98fd819ce61cb60f7132308a2b72f0faa18a9bc6b656dfe11be210f2b84f4f`,
124442bytes,4.948253s, four actual one-thread workers.
Replay:
`data/derived/nled-static-v1/static_20260918T212253364254Z.json`,
SHA256 `a5685f081ab038abefda0f9f38a48aa0e5453c9022a8ba0c4e68bd883de40c8d`,
5.051991s, exact comparison excluding time/worker records.

All **381 main tests pass in66.019s**. Ten new tests pass in0.698s,
including fresh analytic checks and a direct physical RN solve at eta0.25.
The numerical ledger is a hash-guarded fixture, not silently regenerated
by unit tests; complete replay is separate. Native/ringdown suites not rerun.

One pinned PDF plus receipt adds831458bytes; cumulative counted source
acquisitions2,180,650,901bytes. Source retrieval log and numerical/test logs
use `data/verification/discovery_nled_static_`. No other retained sources, installs,
observations, QNM solves, fits, author-code runs, paid work, outreach or
deletion. Free disk remained131GiB, above the100GiB reserve.

## Still missing

Full physical Einstein boundary-action normalization/contact terms,
complete far-zone matrix, finite tidal constants, full EFT error control,
lifetime and observational sensitivity remain unestablished. A known model
correction is not an author-confirmed error or a discovery. Next:
[complete logarithm and matching gate](nled_love_matching_next_gate_20260918.md).
Local checkpoint receipt:
`data/verification/discovery_nled_static_checkpoint_20260918.log`.
Standing research goal ACTIVE.
