# Phase-Preset Basis Review

Status: **UNSENT**, local software finding, no external review. Not a new
physical effect or a demonstrated error in published IceCube results.

## Finding

Selected nuSQuIDS v1.13.3 commit
`104914da5a25cb0d1548d19dd9f3161c693ce153`,
`examples/Decoherence/nuSQUIDSDecoh.cpp` lines151-160, constructs the named
RandomizePhase diagonal with zeros0,3,8 and passes it without standard-basis
conversion. Its mapping function instead maps standard zeros0,3,8 to native
zeros0,4,8. This was independently checked against SQuIDS conversion code at
`6dc69ab474782fc394e8683fb704c90dffeaad1a`.

Sources:
https://github.com/arguelles/nuSQuIDS/tree/104914da5a25cb0d1548d19dd9f3161c693ce153/examples/Decoherence
https://github.com/jsalvado/SQuIDS/tree/6dc69ab474782fc394e8683fb704c90dffeaad1a/include/SQuIDS/SU_inc

The SQuIDS MatrixToSU3 and SUToMatrix3 formulas put the first-two-state
population difference at4 and the imaginary01 coherence at3. Both agree with
the example's mapping. Four source files totalling31753bytes were pinned with
SHA256 in `data/raw/squids-basis-v1/receipts.json`. This independently checks
the ordering; it does not establish which dependency commit any paper used.

## Executed Control

`native/squids_basis_control.cpp` includes the inspected upstream conversion
fragments unchanged. A minimal GSL-shaped matrix setter stores their output;
no GSL or full SQuIDS installation is involved. The harness applies exact
diagonal decay exp(-gamma*t) at gamma*t=1, with no Hamiltonian/interactions.
It reproduces the preset's diagonal, not the full nuSQuIDS preset method.

For input diag(1,0,0):

- Properly mapped phase diagonal preserves the state within5.56e-17.
- Preset diagonal gives populations[.6839397205857212,.3160602794142788,0]
  up to5.56e-17 roundoff in the last entry.
- An imaginary01 superposition remains unchanged under the preset diagonal,
  whereas the mapped control damps its off-diagonal entry by exp(-1).
- Matrix/component round trips agree within5.56e-17.

An independent analytic calculation gives the preset population transfer as
(1-exp(-1))/2=.3160602794: its native4 component decays instead of being
protected. Tiny negative roundoff in the third population is not a positivity
violation. This finding concerns the wrong dephasing basis, not a proof that
the resulting diagonal generator fails complete positivity.

Runner: `.venv/bin/python scripts/squids_basis_control.py` (immutable outputs).
Evidence: `data/derived/squids-basis-control-v1/report.json` and `build.log`.
GCC13.3 C++17 build and runtime controls exited0. Source/harness/binary hashes
are recorded. No full solver, matter propagation, basis evolution, detector
response or likelihood was run.

## Scope And Suggested Remedy

For a future upstream review, ask whether the preset should use standard
conversion or native zeros0,4,8; verify this with actual library vacuum tests
and a pinned supported dependency build. Do not patch archived sources.
General off-diagonal dissipators and interaction-basis evolution need their
own validation. The accompanying main.cpp uses RandomizeState, which is
invariant under the tested permutation. We have not established that the
problematic preset was used in the IceCube publication.

No issue, email, pull request or public correction has been sent. The finding
has not been confirmed by the authors. Close this bounded software audit
with the reproducible note; do not run additional counterexample grids or
claim it achieves the quantum-gravity objective. Reopen only for full-library
validation tied to an executable analysis or independent external review.

The empirical IceCube route remains stopped pending actual data/MC/systematic
inputs. Next research selection must not treat more library debugging as new
physics. All processes terminal; no discovery route is qualified here.
