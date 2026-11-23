# Full two-invariant finite-boundary response

**Decision: conditional model response checked; no discovery.** This batch
advances beyond a local coefficient check: it solves the coupled static
gravitational/electromagnetic master equations outside a hypothetical
magnetically charged black hole. Keeping the known second electromagnetic
invariant changes that model's response by much more than the observed
numerical discrepancies. It does not establish a measurable quantum-gravity
effect, an astrophysical black-hole candidate or a new theory.

Read the [derivation and limitations](nled_boundary_derivation_20260918.md),
[frozen contract](nled_boundary_contract_20260918.md) and
`data/index/nled_boundary_audit_v1.json` before reusing these numbers.

## Calculation and result

Fixed g=0.3, eta=0.5, ell=2; chi_h=100 with weak control chi_h=0.01.
Here chi_h is the field at classical rplus=1. The strong case's corrected
outer horizon is 1.0009301522855354. Full and S-only runs use the same
background and A; only the missing L_GG response changes. Boundary values
are those of the canonical master fields, not yet physical laboratory or
asymptotic tidal sources.

For `Delta Y=Y_full-Y_S`, the fine-grid integral-identity estimates of
the dimensionless matrix `R Delta Y` are:

| R | gravitational diagonal | off diagonal | electromagnetic diagonal |
| --- | ---: | ---: | ---: |
| 3 | -2.9650823343e-4 | 1.0023384296e-3 | -9.6395284337e-3 |
| 10 | -4.4266858825e-6 | 3.0347660585e-5 | -6.6923638165e-4 |
| 30 | -4.3207245843e-8 | 4.7857366637e-7 | -1.8119730880e-5 |

The off-diagonal entries agree within the recorded numerical checks; both
unrounded entries remain in the ledger. The decreasing finite-radius
contrast is NOT itself an asymptotic Love coefficient. In particular, no
large-radius fit or growing/decaying mode subtraction was done.

## Verification

Two coefficient grids257/513, two horizon offsets1e-5/1e-6, independent
DOP853 fundamental and Radau Riccati formulations, quadrature96/192 and
the exact RN regular solution supply distinct numerical controls.

| Check | Maximum observed discrepancy |
| --- | ---: |
| Coefficient quadrature vs high precision, relative | 8.972e-15 |
| Coarse/fine response Y | 7.816e-13 |
| Solver and horizon-offset spread in Y | 1.018e-12 |
| Exact RN response Y | 3.331e-15 |
| Compact vs expanded source potential | 1.777e-15 |
| Response symmetry | 3.179e-15 |
| Normalized self-Wronskian | 2.289e-16 |
| Cross-solution Green identity | 3.310e-15 |
| Green quadrature-order change | 1.182e-15 |
| Fixed-geometry action reduction, 45 digits | 7.007e-46 |

These are observed discrepancies, not certified upper error bounds.
Coefficient interpolation errors at the three high-precision controls reach
3.842e-6 relative on the coarse grid and1.649e-7 on the fine grid. Maximum
fundamental-matrix condition number is51.01. Positive sampled constitutive
and potential diagnostics are not a global stability proof. The weak
chi_h0.01 direct response difference at R30 is near1e-15: retain that
precision limit instead of claiming every tiny matrix component is resolved.

Primary ledger:
`data/derived/nled-boundary-v1/boundary_20260918T210009657446Z.json`,
SHA256 `eae63c0111beb2709f137461e1e7ff2c9e86e2b5a67fed3fbfa4e455fecc1237`.
322,871 bytes,36.999862s,8 actual coefficient workers and5 solver workers.
There are36 radial integrations across the five jobs. Replay:
`data/derived/nled-boundary-v1/boundary_20260918T210309225842Z.json`,
SHA256 `8dff4e4a0bdd39471d85735e969c03fdbc1384c48ee95ed4087d75731c750491`,
36.663356s. All fields match exactly except timestamps and worker timings.
This is same-code reproducibility, not external independent replication.

All **371 main tests pass in65.592s**. The13 new tests first passed in1.190s;
they combine an immutable ledger fixture with fresh off-grid coefficient,
action, RN and domain checks. They do not rerun the whole batch; the separate
replay does. Native/ringdown suites were not rerun. Logs use prefix
`data/verification/discovery_nled_boundary_`.

## Limits and next action

No full independent metric second variation, physical-source boundary map,
asymptotic Love matrix, full EFT remainder, lifetime or observational
sensitivity has been established. Those entries remain false/null, not
estimated from numerical precision. No attribution of an error to an author:
the restricted S-only model is legitimate but differs from full Dirac QED.

The [next gate](nled_observable_next_gate_20260918.md) is a static physical-
source and asymptotic matching audit, not a larger scan. Higher-loop and
derivative primary-source leads are recorded as metadata-only; their formulas
were not adopted. No new source acquisitions, installs, fits, observations,
QNM calculations, author-code execution, paid work, outreach or deletion.
Cumulative counted acquisitions remain2,179,819,443 bytes. Local checkpoint
receipt: `data/verification/discovery_nled_boundary_checkpoint_20260918.log`.
The standing research goal remains active.
