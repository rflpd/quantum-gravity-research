# Prior-Partition Control Results

## Decision

The frozen two-dimensional bookkeeping control passes both repetitions.
Evidence recombination uses prior-region masses correctly, and the strict
likelihood wrapper stops without overshoot during both sampling and initialization.
This supports a bounded conditional DDO154 design; it does not validate the
five-dimensional galaxy posterior or erase earlier sampler failures.

## Numerical Results

Prior-region masses: [.26666667,.17777778,.33333333,.22222222].
Exact full logZ=-.00155322969814. Exact posterior region probabilities are
[.34951723,.0000181812,.00000155253,.65046303].

| Base seed | Full logZ | Recombined logZ | Recombined main-region probabilities |
|---|---:|---:|---|
| 10301 | -.03039995 | -.06790982 | .34021805 / .65975886 |
| 10302 | .05162768 | -.04908596 | .36120121 / .63878201 |

All ten full/conditional runs pass stopping, reported-error, ESS and exact-logZ
checks. Maximum conditional absolute logZ error is .212943, below frozen .3.
Within each repetition the full/partitioned logZ difference is below .3 and
all four region-weight errors are below .06. Completed runs used20203to30383
likelihood calls each; weight ESS ranged787.7to989.1.

The two low-probability regions were retained, not dropped. Their conditional
evidence comparisons pass, but the .06absolute posterior-mass gate is far too
loose to certify their relative weights on its own. Two repetitions do not
calibrate uncertainty coverage or certify missed-mode probability. The fixture
has separable Gaussian components and is easier than a real GP likelihood.

## Strict Budget

The deliberate64-live test stopped at exactly251actual likelihood calls with
status `budget_exhausted`. Its completed dead points and live arrays were saved
as explicitly partial diagnostics, with NO final evidence/posterior summary.
These arrays are not a complete resumable checkpoint. Dynesty printed the caught
budget exception; the controller handled it and exited successfully.

A separate unit test exhausted the budget during initialization at exactly one
call: no initialized sampler, no partial archive, no final logZ. Repeated calls
after exhaustion never invoke the underlying likelihood. The cap counts attempted
underlying likelihood evaluations, including initialization, and bounds likelihood
work only; it is not a wall-time or memory watchdog.

## Provenance And Tests

Protocol: `sparc_partition_control_protocol_20260925.md`.
Runner: `scripts/sparc_partition_control.py`.
Artifacts: `data/derived/sparc-partition-control-v1/`, including frozen source and
protocol hashes, package inventory, exact answers, ten completed weighted archives,
one partial archive, per-run receipts and aggregate comparison gates.
All eleven archive SHA256 hashes reverified; saved arrays finite apart from
allowed historical early logZ-error entries; final errors finite. Source/protocol
hashes verified after execution. Total calls253468including the intentional stop.

Isolated environment:76SPARC tests discovered,74pass,2mpmath-dependent tests skip.
New tests cover exact prior partition identity, detection of incorrect unweighted
evidence addition, budget accounting/initialization and invalid mass vectors.
No new downloads or astronomical fits, no externally reviewed finding. All jobs
finished. Existing raw samples, source files and failures remain unchanged.

## Next Bounded Design

Move from bookkeeping controls to a predeclared conditional DDO154 pilot, not
another open-ended calibration loop. Partition the unchanged independent uniform
priors at log GP variance0 and loglength1, yielding the same prior-region masses.
Both pISO means still need checking; partitioning does not choose a physical model.

Before launching, freeze per-region live counts, strict evaluation caps, seeds,
completion gates and full recombined quantile/region-weight repeatability checks.
Keep repetitions separate. Recombined sample weights must be conditional sample
weights multiplied by each region's inferred posterior probability. A failed
region blocks the full recombination; never omit it or renormalize survivors.
Retain partial failures and do not automatically increase budgets. No new galaxy
targets, model-odds claims or promotion of the unresolved formula-impact result.
