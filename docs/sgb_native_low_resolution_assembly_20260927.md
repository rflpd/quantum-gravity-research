# Lower-resolution paired assembly and checks

Subsequent update: [full replay and manufactured fits](sgb_native_low_resolution_fit_20260927.md)
have now completed. The pending statements below record this assembly batch's
original stopping point, not the latest project state.

## Purpose

Continue the frozen resolution study at n=22, L=26. This is a manufactured
known-answer numerical benchmark for the spinning scalar-Gauss-Bonnet
calculation, not a physical-source result or evidence for new physics.
The previous conversation turn was a status explanation, not research progress.
This batch revalidated live assembly session 81289 rather than restarting it.

## Fixed Inputs

- Protocol: `docs/sgb_native_resolution_protocol.json`.
- Same 2313 training points, manufactured source, weights, and component order.
- 1127 free columns; raw and horizon-corrected matrices each 18504 x 1127.
- Six full-grid pilot columns previously built and replayed; resume computes
  the remaining 1121 columns with 32 worker processes at 100-digit precision.
- No adjustment to gates or selection of a preferred resolution.
- Reserved physical validation points remain untouched.

## Commands

Prefix each command with `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`.
These environment variables are settings, not measured BLAS thread counts.

```sh
python3 scripts/sgb_native_resolution_design.py --level low --resume
python3 scripts/sgb_native_resolution_structure_check.py --level low
python3 scripts/sgb_native_resolution_structure_check.py --level low --verify
python3 scripts/sgb_native_resolution_action_check.py --level low
python3 scripts/sgb_native_resolution_action_check.py --level low --verify
```

## Verification Scope

The structural checker validates all column and input hashes, finite full
matrices, positive column norms, unit-column squared-norm error below 1e-12,
and exact equality of the source RHS with the earlier benchmark. It also
checks that points, component norms, and selected indices are unchanged.

The action checker uses the six frozen columns at 19 fixed points in both
arms. It evaluates original field jets and fresh geometry at 100/120 digits,
requires agreement of 40-digit action strings, operator closure below 1e-60,
and exact-ratio reconstruction of stored longdouble values within 1e-17.
This is a selected-column check, not independent all-column validation.

## Status

Assembly completed with observed exit 0 (session 81289): all 1127 column
pairs and both full matrices saved. Array SHA256:
`13fc309764de7bca935c1ad816b627108aa542fe4ca41876eaf93202cc34d52e`.

Structural check and exact report replay both exited 0 (sessions 20777,
5306). All column/input hashes pass; source RHS exactly matches the earlier
benchmark. Points, norms, and selected indices are unchanged. Maximum
squared-unit-column norm errors: raw 2.938187887435717e-17, corrected
2.4557179206796675e-17, both below the fixed 1e-12 gate.

Fresh action check and exact report replay both exited 0 (sessions 55704,
63307). All 19 points x 6 columns x 2 arms pass, including 100/120-digit
agreement of saved 40-digit direct actions. Maximum operator closure error
is 2.63810415364604e-71 (gate 1e-60); maximum relative stored-value error is
5.201258921806157e-20 (gate 1e-17). These numbers measure agreement between
implementations/storage, NOT error in a fitted physical solution.

Artifacts:

- `data/derived/sgb-native-resolution-design-v1/low/{manifest.json,report.json,design.npz}`
- `data/derived/sgb-native-resolution-structure-check-v1/low/report.json`
- `data/derived/sgb-native-resolution-action-check-v1/low/report.json`

Full numerical assembly replay is a separate pending step:
`python3 scripts/sgb_native_resolution_design.py --level low --verify`.
No full assembly replay receipt has been written or claimed for this level.
Next complete that replay and the high-resolution assembly/replay/audits,
then fixed-cutoff paired fits, parameter recovery, and frozen known-answer
diagnostics. High resolution still has only six pilot columns. No convergence,
physical-source qualification, or new physics is established by this batch.
