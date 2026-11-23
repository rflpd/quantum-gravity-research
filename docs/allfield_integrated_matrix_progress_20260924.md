# Integrated matrix: initial batch and verified resume

## Authoritative state

The full order12/order20 proper-time matrix comparison has started, but
is NOT complete. Checkpoint contains350 of11,200 task records (3.125 percent),
covering the two angular-node matrices at the first order12 Laguerre point:

```
t = 0.115722117358020675267196428240494223719818052870623749888181
weight = 0.264731371055443190349738892055916223627059727217828014495738
```

Each node matrix includes175 computed upper pairs and386 structurally
excluded zeros. All allowed pairs are retained, including numerical zeros.
The corresponding matrices act on normalized local quotient coordinates;
their entries are K''/(sin(theta)*t^3), not yet integrated or physically
normalized. No `checks.json` final receipt exists or is claimed at this stage.

The benchmark and scientific scope remain the existing r2,eta.5,mu1000,
chi_h1,e.3 real Euclidean retained curvature-sector calculation. No physical
signal, corrected black-hole solution or new physics has been established.

## Actual execution and resume

Frozen runner: `scripts/allfield_integrated_matrix.py`.
Frozen contract: `docs/allfield_integrated_matrix_contract_20260924.md`.
Directory: `data/derived/allfield-integrated-matrix-v1/`.

Two separate invocations completed normally:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_matrix --max-tasks 32 --max-seconds 600
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_matrix --max-tasks 318 --max-seconds 600
```

First invocation:0->32 records,32 workers,25.870 seconds. Second:32->350,
32 workers,254.669 seconds. Sessions75979 and34122 are terminal; no worker
from this batch remains running. The time limit controls submission of
32-task groups; in-flight work is allowed to finish, so it is not a hard
mid-task wall-clock deadline.

Real-resume tests verified the first invocation's byte prefix is unchanged,
its SHA256 matches, task IDs across invocations are disjoint, and each batch's
final checkpoint digest matches the corresponding prefix of the current file.
This is actual two-invocation evidence, not an inferred claim from file size.

The manifest pins source hashes, node design,175 pairs and full task-list
digest. Each record has a separate checksum; resume rejects malformed or
truncated input, duplicate IDs, wrong task specs and nonfinite values rather
than silently discarding them. Changed sources or manifest are rejected.
An advisory exclusive lock prevents concurrent writers. Records are flushed
and fsynced. Checksums detect accidental corruption; they are not an external
authentication mechanism against an adversary rewriting all local files.

## Scientific check on completed nodes

Both complete node matrices were contracted with all three original probe
directions and compared with the saved, directly differentiated, unreduced
52-slot evaluations from the Laguerre batch. The six relative differences
are bounded by1.837e-55, below the frozen1e-25 gate. This checks the quotient
lift, derived mask and local matrix assembly at these two nodes. It does not
certify all remaining nodes, every individual entry via an independent oracle,
or physical correctness of shared kernel code. Mirroring entries to form a
symmetric matrix is not an independent symmetry test.

## Tests and resources

Twenty-one focused tests passed in4.771 seconds:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_integrated_matrix tests.test_allfield_laguerre tests.test_allfield_propertime_pilot tests.test_allfield_structural_sparsity tests.test_allfield_angular_hessian tests.test_allfield_rank_changing_interchange
```

Five new tests cover the11,200-task design; complete-only assembly;
synthetic interrupted/resumed versus one-shot equality; exact constant-kernel
integration; deliberately corrupted matrix values; duplicate, malformed,
wrong-spec and nonfinite records; exclusive writer locking; changed manifest
and source rejection; and real manifest/checkpoint/batch-prefix validation.
An initial synthetic fixture incorrectly serialized a complex display string
as a real number. It failed before the real run; the fixture was corrected
to numeric real/imaginary pairs and the tests rerun. No scientific tolerance
or frozen numerical result was changed. No full project suite was run.

Manifest19,952 bytes, checkpoint75,844 bytes, batch journal2,887 bytes:
98,683 bytes total, plus an empty lock file.32MiB cap and100GiB free reserve
passed. No scientific downloads; ledger remains4,375,978,153 bytes.

## Next execution

Continue the SAME manifest and checkpoint, do not restart or overwrite:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_matrix --max-tasks 1024 --max-seconds 900
```

Inspect the checkpoint and latest batch receipt before deciding the next
action. A terminal batch is intentionally bounded; an observation timeout
on a still-live process is not a reason to launch another writer. A truncated
checkpoint requires explicit preserved-copy recovery, not silent repair.
An existing final receipt is a signal to verify it, not rerun the calculation.

The initial throughput suggests the full two-order job is substantially
larger than a short pilot; do not promise runtime from one proper-time point.
Complete matrix assembly, norm/entry differences and same-order directional
contractions are only emitted after all11,200 tasks are present. The final
gates do not establish matrix-wide internal-u convergence or rigorous tails.
Keep these checks and the full physical reduction in scope: radial dependence,
derivative-free sector, induced background, constraints/order reduction,
continuation, conserved flux, normalization, EFT remainder and novelty.
Production remains NO-GO. The prior turn made progress with three probe
integrals; this turn starts the full matrix and verifies resumable execution.
The broad goal remains active, not completed or blocked.
