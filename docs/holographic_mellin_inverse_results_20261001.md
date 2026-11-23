# Full static tree-correlator entropy result

Date: 2026-10-01. Goal ACTIVE. The previous turn was progress: it supplied
a checked entropy integral with a missing interacting correlator. This
batch computes that input, evaluates the combined static correction and
independently derives its scalar logarithm. No novel physics is claimed.

## Main result

For the fixed-physical-dimension D=3/2 primary/vacuum mixture in the
specified minimal AdS3 Einstein-scalar EFT, all three tree exchange
pairings are now included. The complete result is integrated through
the existing one-dimensional mixture Hessian. No radial binding input
is used to compute this correlator or to fit the entropy coefficient.

Writing the order-G part of the quadratic relative entropy as
G epsilon^2 Q1(theta/2), we obtain

```text
Q1(theta/2) = theta^4/40 - (9/140)theta^6 log(theta)
             + C theta^6 + higher terms.
```

The logarithmic coefficient is derived analytically from Mellin pole
residues and Barnes/Gauss identities, and agrees with the earlier
independent binding route. C has not been analytically isolated.
The numerical full function, including its nonlogarithmic contribution,
is evaluated, for example:

| Interval width theta | Q1 estimate |
| --- | --- |
| 0.60 | 0.00476616926493 |
| 0.30 | 0.000257269878011 |
| 0.16 | 0.0000183151439789 |
| 0.08 | 0.00000106581355963 |
| 0.04 | 0.0000000648356326758 |

Since the physical endpoint dimension is held fixed, its order-G modular
energy shift vanishes. The corresponding quadratic entropy contribution
is **-G epsilon^2 Q1**. It is not the complete finite-epsilon entropy, a
finite-G error-bounded prediction, or an observational result.

## Checks and limits

The [argument](holographic_mellin_inverse_argument_20261001.md) and
[independent analytic review](holographic_mellin_inverse_review_20261001.md)
record the complete contour and normalization calculation. Important checks:

- The pinching leading pole is retained. Dropping it fails the amplitude.
- Regular exchange terms are retained through exact moment cancellations.
- All three identical-field pairings occur once, with source Wick factors
  already included. Crossing and within-pair interchange pass.
- The full stress Ward coefficient is recovered; the pole alone would
  give the wrong diagonal leading coefficient.
- The direct annihilation contribution to the scalar logarithm is
  independently projected. Its zero at D=3/2 is derived, not assumed.
- Frequency mesh/window, contour, pole count and final entropy nodes are
  varied. Finite-H results approach the derived H=1 limit.
- An analytic integrable majorant controls the fixed-contour limit and
  entropy endpoint. A bound controls omitted Mellin poles, separately
  from the remaining numerical integration errors.

For 512 poles the analytic pole-truncation bound on Q1 is below
1.963e-13 at theta=0.60 and below 8.251e-16 at theta=0.04.
These are bounds on one error component, NOT error bars on the displayed
decimal estimates. Frequency integration, final entropy quadrature and
roundoff are not jointly certified. Further frequency-error bounds are
reviewed analytically but not included in the current numerical output.

The computation uses a published bulk Witten-diagram amplitude and the
holographic correlator/entropy dictionary. It evaluates the COMBINED
replica observable, not the entropy of a separately constructed local
bulk density matrix. A termwise QES/area/matter reconstruction is still
an independent missing check; adding those terms to this combined answer
would double count. The source formula and method are established prior
art; this reproduction and specialization do not establish novelty.

## Reproducibility

- [Implementation](../scripts/holographic_mellin_inverse.py).
- [12 focused tests](../tests/test_holographic_mellin_inverse.py).
- [Frozen report](../data/derived/holographic-mellin-inverse-v1/report.json),
  SHA256 `56bd9be0106dfa03d41cbf3e226e0dd7fde4f14ec9252a197774710d6e493659`.
- Existing source 1404.5625v1 PDF, SHA256
  `fb61b0c72ca1d57078fc5afc541d4e5e1a23bb21b4696b2c53f74748a473dca2`.
  No duplicate source download or historical report overwrite.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_mellin_inverse.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
```

156 holographic + 67 entropy + 10 citation tests pass: 233 total.
Report replay is numerical, not bitwise. The initial replay failure on a
null first log slope is preserved in the argument; the verifier now checks
the null mask separately, with a negative control. No physical tolerance
or frozen value was changed to make it pass.

The independent reviewer is closed and all command sessions are terminal
at this checkpoint. No external review or submission has occurred.

## Next bounded batch

1. Implement and challenge the reviewed numerical error estimates; retain
   the distinction between exact tree coefficient, numerical evaluation,
   higher-epsilon terms and physical higher-G terms.
2. Audit the closest prior calculations of this precise fixed-mass,
   affine-mixture observable. Identify what is reproduction versus any
   genuinely unresolved question; do not infer novelty from our progress.
3. Make an explicit feasibility decision for the original moving quench
   at order G epsilon^2, including its four-leg state preparation and
   off-diagonal cross-ratios. The static formula alone is not that mapping.
4. Retain the independent generalized-entropy comparison and external-review
   readiness assessment. The broader unification ambition remains an
   organizing motivation, not a conclusion of this effective model.

The old statement that the full static F1 is missing is superseded at
this tree order. Finite-G control, full state dependence, time extension
and the original precise current-community-open qualification remain
unfinished; the goal is not complete.
