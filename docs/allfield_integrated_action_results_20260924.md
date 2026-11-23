# Independent integrated-action comparison

Date: 2026-09-24. Status: completed; all frozen numerical checks pass.
Frozen contract:
`allfield_integrated_action_contract_20260924.md`.

## What is being compared

The original scalar kernel supplies mixed Hessian coefficients with respect
to g00 derivatives and A_y derivatives. Their canonical higher-derivative
boundary combination is integrated over proper time. This route does not
evaluate the covariant metric or electromagnetic boundary potentials.

Its target is the previously saved integrated covariant current. The routes
share geometry, scalar kernel conventions and quadrature infrastructure;
this is not independent external replication or a check against observations.
The physical loop prefactor and units are not applied.

Structural zeros C13=C22=C23 and their spatial derivatives reduce the
calculation from19 to11 coefficient derivatives per node on THIS family.
The preflight reconstructs all slots from saved numeric real/imaginary pairs
and compares the reduced expression with tolerance1e-40. It does not parse a
rounded display string. Separate simple coefficient fixtures check the
third-gauge-derivative and second-metric-derivative Leibniz signs.

## Numerical results

32 worker processes, OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1; 50digit
arithmetic, u order12. Five t panels [0,.1,1,5,20,60], orders6/10;
tail panel60..90 order8. Total88 nodes and968 coefficient tasks.

The completed coarse grid gives

    I_coarse = -0.0382432853171257018998698272784.

The final fine-grid value and previous covariant result are

    I_action = -0.03824351180413118222632015539498181912286,
    I_cov    = -0.03824351243395838363250833537945458415881.

All errors below use max(1,abs(I_action),abs(I_cov)) normalization, which
equals1 here. They are absolute-scale checks, not relative precision claims.

| Check | Measured | Frozen requirement |
| --- | --- | --- |
| t order6/10 change | 2.2648700548e-7 | <1e-5 |
| Independent route difference | 6.2982720141e-10 | <1e-5 |
| Sampled60..90 tail | 6.7113035721e-31 | <1e-16 |
| Imaginary part | 0 | <1e-30 |
| Omit C03 and its derivatives | 0.02068766422 | >1e-7 |

All968 tasks finished in1211.577seconds (20.2minutes),32 worker processes.
A live process inspection confirmed32 active workers with one native thread
each. This is not968 independent physical experiments or a discovery.

Each coefficient is checkpointed in
`data/derived/allfield-integrated-action-v1/coefficients.jsonl`.
The final `checks.json` contains complete sorted coverage and recorded source
hashes. Offline replay verified968 coefficient tasks,88 nodes, exact agreement
with the checkpoint, matching hashes and identical decision reconstruction.
Never overwrite either file to hide a failure. The two files total769,551bytes,
below the2MiB derived budget.

Environment inspected: Python3.12.3, mpmath1.3.0, NumPy2.5.3, SciPy1.18.1.
This records installed versions, not a new clean-environment reproduction.
Free space at launch about120GiB, above100GiB reserve; derived budget2MiB.

## Scope and next decision

u order is not independently refined on the action-Hessian route. Earlier
covariant u12/20 agreement does not bound this route's quadrature error.
The60..90 tail sample is not a rigorous bound on90..infinity. The local
interchange argument establishes existence of an integrable majorant in its
restricted family, not a computed numerical remainder certificate.

All profiles are off-shell Euclidean calibrations, not black-hole modes.
Read `allfield_physical_extension_assessment_20260924.md` for the explicit
Maxwell residual and the existing spherical-mode implementation. A pass here
must lead to that physical applicability decision, not an expanded grid of
the same polynomial current. Production remains NO-GO; no discovery.

## Reproduction

Production command (refuses an existing receipt/checkpoint):

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_integrated_action

Run focused algebra, coverage, checkpoint, source-hash and
decision-replay tests:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_integrated_action tests.test_allfield_integrated_current tests.test_allfield_physical_scope -v

The full focused invocation additionally included
`tests.test_allfield_interchange_domain`, `tests.test_allfield_mixed_current`
and `tests.test_allfield_current_divergence`:12 methods passed in0.467seconds.
That includes deliberately corrupting a discarded Hessian coefficient and
confirming preflight rejection. No full repository suite was run.

No new retained scientific sources, installs or deletion. The documented
acquisition total remains4,375,978,153bytes; new artifacts are derived output.
No physical data analysis or novelty claim is made by this calculation.
The computation exited normally; no batch job remains running.
