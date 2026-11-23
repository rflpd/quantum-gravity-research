# Targeted overlap audit and next-order static benchmark

Date: 2026-10-01. Goal ACTIVE, unchanged. The previous turn was progress:
it completed recorded abstract screening and independent-agent proof review.
This batch inspects three selected overlap results, defines the next-order
accounting, and independently reproduces one known static backreaction term.
It does not establish novelty, a full quantum correction, or a final theory.

## Scientific result

The [static radial derivation](holographic_static_frequency_argument_20261001.md)
recovers the published scalar frequency shift from the first-order metric,
without fitting the coefficient or using the published corrected mode.
At h=3/4 (bare m^2=-3/4), it yields

```text
omega = 1.5 - 4.5 G + O(G^2).
```

This is the frequency of the scalar mode in the sourced geometry, not
the total gravitational energy. The published ADM-energy coefficient is
half as large. We have not independently reproduced that ADM coefficient.
This distinction and the bare-mass convention are essential before any
boundary entropy comparison. The [report](../data/derived/holographic-static-frequency-v1/report.json)
keeps both quantities explicitly labeled.

Report SHA256:
`15d133d53a7b0423758a78879e3e3ea90ac6024e2f3e6c9d95e5e0f2c8ef4325`.

## Feasibility decision

The [next-order ledger](holographic_next_order_ledger_20261001.md) derives
the metric, shape and matter terms that must be combined and records the
unresolved counterterm and gravitational contributions. It also derives
the static shape completion `C_shape=-2<F,H^(-1)F>` under its explicitly
stated differentiability, endpoint and positivity assumptions. This is
quadratic variational accounting, not an independently novel theorem.

The approved computational gate was limited to the static mode benchmark.
Full order-G entropy and time-dependent order-G extensions remain no-go
until their missing inputs are supplied. The G^0 continuum result remains
in force within its existing assumptions; the new calculation does not
upgrade it to a finite-G accuracy certificate.

## Prior-art result

The [selected-section comparison](holographic_overlap_comparison_20261001.md)
addresses 2503.08698v2, 2509.18464v2 and the longer author manuscript for
INSPIRE 2143045. The inspected results do not provide the exact continuum
relative-L4 remainder we need. They also do not establish that our result
is new. The other escalated records remain to be compared; the original
open-question qualification is still incomplete.

Three PDFs total 1772867 bytes. URL, retrieval time, byte checksum and text
checksum are preserved in `data/raw/holographic-overlap-audit-v1/`.
The Gauvin PDF emitted a font-type warning; the relevant text was checked
against HTML and the warning is retained rather than suppressed.

## Independent challenge and failure record

Another agent derived the radial coefficients and frequency shift from
the source metric, checked G versus 1/c conversion, and confirmed the
formal shape-elimination factors. It found no physics/algebra error in
the stated scope. This was not external human review or formal proof.

The reviewer also independently observed the original finite-difference
test failure at h=0.6. Parent and reviewer rechecked the repaired test:
quadrature tolerance tightened from 1e-12 to 5e-14, original assertion
tolerance unchanged, and two differentiation steps tested. All seven
focused tests pass. The maximum relative discrepancy across eight
tested h/step combinations is about 7.22e-10. The
[argument's failure section](holographic_static_frequency_argument_20261001.md#numerical-limitation-and-preserved-failure)
retains the failed value and diagnostic evidence. Neither this stability
check nor a SciPy error estimate is a certified numerical enclosure.

## Verification

```bash
python3 scripts/holographic_overlap_sources.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_static_frequency.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
python3 scripts/holographic_citation_review.py --verify
python3 scripts/holographic_abstract_screening.py --verify
```

Results: 82 holographic, 67 entropy and 10 citation tests passed, 159 total.
The new report replays numerically, source receipts verify, and the two
frozen registers replay exactly. Their unchanged novelty flags remain false.
The older register's pending-abstract flag is historical, superseded only
for that coverage by the newer screening register. All command sessions
finished and the reviewer was closed; no background run remains.

## Next bounded batch

1. Inspect the closest remaining ordinary-entropy expansion results,
   especially 1812.01135 and 1904.01584, for actual remainder hypotheses.
   Do not infer novelty from their titles or a missing keyword.
2. Reproduce the static ADM correction using the second-order
   Einstein/matter system, rather than merely halving the frequency result.
   Check state normalization, fixed boundary time and vacuum subtraction.
3. Decide whether a target-mixture entropy response can be computed in
   the same mass/UV scheme. If not yet, identify the specific missing
   matrix element or counterterm instead of promoting a partial sum.
4. Keep novelty assessment, review suitability and the original model's
   scope separate from benchmark success. A full finite-G prediction still
   requires the full ledger, not only additional decimal agreement.
