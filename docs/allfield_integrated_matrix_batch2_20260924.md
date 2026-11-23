# Integrated matrix continuation: 1,400 entries

## Progress

The checkpoint advanced from350 to1,400 of11,200 entries:12.5 percent of
the frozen two-order grid. Eight complete175-entry node matrices now cover
the first four coarse/order12 proper-time points at both angular nodes.
Every completed matrix passes all three saved direct-probe contractions;
the maximum relative discrepancy across24 comparisons is7.677e-55.
These are numerical reconstruction checks, not independently measured
physics. No fine/order20 node or full proper-time matrix is complete yet.

The previous goal turn was progress (runner, initial matrices and verified
resume). This turn made further numerical progress and separately checked
local Wick phases and a source action-sign convention. The broad goal is
still active; no discovery or completed physical correction is claimed.

## Bounded runs and integrity

The previous checkpoint and source manifest were verified before restarting;
a process check found no existing runner. The frozen source was not changed.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_matrix --max-tasks 1024 --max-seconds 900
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_matrix --max-tasks 26 --max-seconds 60
```

The first invocation added1024 entries in825.228s with32 workers. A small
26-entry invocation completed the remaining angular-node matrix in19.214s
with26 workers. Both exited normally (sessions29105,85912). Total measured
batch time844.442s. All source and existing-prefix checks passed on closing
each invocation. A subsequent process check found no matrix or phase runner.
This is not evidence of unattended work continuing after the batch stopped.

The final checkpoint has1,400 unique records. Manifest19,952bytes,
checkpoint303,907bytes, batch journal12,986bytes:336,845bytes total, plus
an empty advisory-lock file. No final `checks.json` exists yet. The32MiB cap
and100GiB reserve passed. No raw scientific download was added; the prior
ledger remains4,375,978,153bytes.

## Companion phase audit

Read [local Wick phases and action conventions](allfield_wick_phase_results_20260924.md).
The unchanged primitive input tensors obey the full time-index pullback on
two fixtures, the U(1) quotient commutes with profile phases, and a classical
Maxwell second-variation test catches the omitted electric phase. The source
uses Gamma=log Z, opposite to conventional S_E in exp(-S_E); the report
records the corresponding conditional sign mapping. No stored loop value
was flipped and no loop/retarded continuation was asserted. The new derived
phase receipt is5,065bytes; its source checks do not alter matrix provenance.

## Verification

Twenty-four focused tests pass:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_integrated_matrix tests.test_allfield_laguerre tests.test_allfield_propertime_pilot tests.test_allfield_structural_sparsity tests.test_allfield_angular_hessian tests.test_allfield_rank_changing_interchange tests.test_allfield_wick_phases
```

These replay all four completed matrix batch prefixes and their hashes,
reject corrupt inputs, verify manifest consistency, and recompute the eight
completed-node checks. Three new tests cover the phase audit. This does not
rerun every expensive Hessian entry, prove entrywise physical validity, or
constitute a full project-suite run. The much smaller observed discrepancies
are not certified error bounds.

## Next batch

Continue the SAME checkpoint with a target of three more complete pairs
of angular nodes, subject to the submission-time budget:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_matrix --max-tasks 1050 --max-seconds 900
```

Check authoritative process/checkpoint state first. The budget stops new
32-task submissions; it does not terminate in-flight work. If the budget
leaves a partial node, preserve it and resume, never restart completed work.
9,800 entries remain in the total grid. Only complete assembly can supply
the two-order matrix-norm and integrated-probe gates. Matrix-wide u-refinement,
rigorous tail control, full prefactor matching, radial dependence, background
shift, derivative-free sector, constraints/order reduction, continuation,
conserved flux, EFT remainder and novelty remain unresolved. Production NO-GO.
