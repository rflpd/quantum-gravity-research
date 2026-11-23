# Integrated matrix continuation: 2,450 entries

## State and checks

The same frozen checkpoint advanced from1,400 to2,450 of11,200 entries
(21.875 percent). Fourteen complete node matrices cover both angular nodes
at the first seven coarse/order12 proper-time points. All42 saved direct-probe
contractions pass; the largest relative discrepancy is1.192e-54. This is
reconstruction evidence using shared kernel inputs, not a certified physical
error bound or an independent measurement.

The coarse matrix integral is still incomplete and no fine/order20 node has
been computed yet. No matrix-wide order-convergence result or final
`checks.json` exists.8,750 entries remain. The ultimate research goal is
unfinished; no discovery or completed black-hole response is claimed.

## Execution and integrity

Before execution, the real manifest/batch-prefix test passed and the process
check found no existing runner. Command:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_matrix --max-tasks 1050 --max-seconds 900
```

Session7615 completed normally:1,050 new records,32 workers,887.283s including
the closing checks. The budget stops new32-task submissions and permits
in-flight work to finish. This invocation completed its whole requested task
count. Source hashes and the existing byte prefix remained unchanged.
A subsequent process check found no matrix or action-unit runner.

Manifest19,952bytes, checkpoint533,490bytes and five-batch journal23,114bytes
total576,556bytes, plus an empty lock file.32MiB cap and100GiB reserve passed.
No raw downloads; source-acquisition ledger remains4,375,978,153bytes.

## Parallel unit audit

The separate [action-unit audit](allfield_action_units_results_20260924.md)
derives and checks the measure factor mu^4/(8*pi^2), where mu=m*r_plus and
r_plus is the classical reference length. Canonical block magnitudes before
1/(8*pi^2) are mu^4,e*mu^2,e^2. Four small homothety fixtures reproduce
normalized tensors, Maxwell and Einstein-Hilbert density magnitudes, and
the e^2/mu^2 canonical weak coefficient. Wrong gauge scale and missing mass
powers fail negative controls. Its frozen receipt is7,777bytes.

This narrows the dimensional-normalization gap. It does not apply a numerical
conversion to an unfinished matrix or supply physical operator matching,
retarded continuation or a flux. The fixed reference scale does not remove
the shifted physical horizon. The current six-profile perturbation matrix
also lacks the independent static g00/grr variations needed for the background
source: one cannot extract that missing calculation simply by relabeling it.

The unit audit's first attempt failed before writing a receipt because the
legacy mass parser rejected mp.mpf. The new caller was corrected to pass a
60-digit string; frozen dependencies and matrix work were untouched. This
failure and the successful rerun are recorded in the unit-audit report.

## Verification and next batch

All27 focused tests pass in6.112s:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_integrated_matrix tests.test_allfield_laguerre tests.test_allfield_propertime_pilot tests.test_allfield_structural_sparsity tests.test_allfield_angular_hessian tests.test_allfield_rank_changing_interchange tests.test_allfield_wick_phases tests.test_allfield_action_units
```

The tests replay all five matrix batch prefixes/hashes and the14 complete
node checks, along with prior integration, phase and new unit controls. They
do not rerun every matrix entry or constitute a full project-suite run.

Next, revalidate authoritative process/checkpoint state and continue the
SAME runner and files with another --max-tasks1050 --max-seconds900 batch.
That targets3,500 records if time permits, with complete angular-node pairs.
Preserve a partial node if the submission budget expires; do not restart
or overwrite previous work. No jobs currently remain active.

Full matrix integration/comparison, internal-u convergence, tail bounds,
radial dependence, derivative-free sector, background shift, constraints,
order reduction, loop continuation, conserved current/flux, EFT remainder
and novelty/discriminator checks remain open. Production remains NO-GO.
The preceding goal turn made progress at1,400 entries with a phase audit;
this turn adds1,050 matrix entries and an audited dimensional prefactor.
The broad goal remains active, neither completed nor blocked.
