# Exchange cross-check and matched entropy target

Date: 2026-10-01. Goal ACTIVE; no discovery of new physics claimed.
The [argument](holographic_exchange_argument_20261001.md) records all
conventions, derivations, independent checks and scope restrictions.

## Result

The covariant metric-stress calculation reproduces both channels of
the previous radial tree interaction. Full linearized Einstein equations,
stress conservation and a pure-gauge cancellation have independent
checks. At scalar h=3/4 the connected binding is -4.5G, with zero
integrated pair contribution, under the stated model assumptions.

A [bounded primary-source search](holographic_binding_prior_art_20261001.md)
located a published full graviton-exchange Mellin amplitude. Our derived
d-to-2 limit reproduces the number channel: a pinching-pole contribution
-9G plus the regular exchange contribution +4.5G. Omitting the latter
leaves the earlier vacuum-block-only value. This resolves the number-
channel discrepancy through an existing exchange term, not a fitted new
interaction. Another agent checked the limiting proof and channel scope.

The complete identical-real-scalar boundary channel sum is not yet
projected. Matching at h=3/4, where the bulk pair integral happens to
vanish, does not establish that missing calculation at general h.
No arbitrary propagator, full interacting entropy, or novelty is claimed.

## Renormalization decision

For the next matched diagnostic hold physical Delta_phi=1.5 fixed,
explicitly setting the one-body shift M1=0 as a renormalization condition.
Then the candidate scalar logarithmic entropy coefficient is 9/140,
multiplying G epsilon^2 theta^6 log(theta), with the prior replica and
operator-gap assumptions. The old fixed-bare-mass semiclassical branch
and its conditional 9/70 remain separately documented and unchanged.
This choice is not a computed one-loop mass correction or bulk entropy.

## Reproducibility

- [Covariant script](../scripts/holographic_covariant_exchange.py),
  [9 tests](../tests/test_holographic_covariant_exchange.py),
  [report](../data/derived/holographic-covariant-exchange-v1/report.json).
  SHA256: `daab29315589f14d0b3b44f4a427f2ba1e7adab6d73f802e0c75f04d1f130b75`.
- [Mellin script](../scripts/holographic_mellin_number.py),
  [7 tests](../tests/test_holographic_mellin_number.py),
  [report](../data/derived/holographic-mellin-number-v1/report.json).
  SHA256: `8ddf496249ef47a1390b4a4b3c12bf365199e40b7258c52b05295a6770b8825b`.
- [Source archiver](../scripts/holographic_exchange_sources.py),
  [PDF](../data/raw/holographic-exchange-audit-v1/1404.5625v1.pdf),
  1071735 bytes, PDF SHA256
  `fb61b0c72ca1d57078fc5afc541d4e5e1a23bb21b4696b2c53f74748a473dca2`.
  Receipt and extracted-text hash verify; extraction stderr empty.
  Parent checked selected equations in extracted text, not every page.

```bash
python3 scripts/holographic_exchange_sources.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_covariant_exchange.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_mellin_number.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
```

134 holographic + 67 entropy + 10 citation tests pass: 211 total.
Both new reports replay numerically, not bitwise. Finite Mellin pole sums
are diagnostics, not certified truncation-error bounds. The analytic
limiting argument is separately documented and challenged.
Both agents closed and all command sessions terminal at this checkpoint.
No external contact or submission occurred; historical records remain.

## Next bounded batch

1. Complete the identical-real-scalar boundary channel projection, keeping
   the regular exchange term and normalization explicit. A narrow side
   check, not a replacement for the entropy task.
2. Set up the order-G, order-epsilon-squared bulk replica/relative-entropy
   calculation in the fixed-physical-mass branch. Identify the gravitational
   dressing, counterterms and metric/shape terms that must be combined.
3. Evaluate its theta^6 logarithm independently of the boundary value.
   If the available machinery cannot compute the required combined term,
   document that feasibility failure instead of fitting the missing part.
4. Challenge the matched result and finish the precise current-prior-art
   qualification before claiming novelty or preparing external review.

The time-dependent extension remains NO-GO until the static interacting
entropy calculation is controlled. The overall goal is not complete.
