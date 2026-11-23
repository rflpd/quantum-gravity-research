# Covariance Identification Audit Results

October 4, 2026. Under the user-approved discovery strategy, this batch
tests an assumption connecting our restricted calculation to the published
physical diagram. It does not extend the search for a nonzero value of
the already-cancelled compact functional.

## Decision

The complete frozen Euclidean TT inverse is NOT a homogeneous Einstein
bisolution at separated points. Its literal componentwise identification
with an unmodified homogeneous graviton-mode sum is rejected. This is a
known nonlocal-projector distinction made explicit for our implementation,
not a discovery against GR, quantum mechanics, or the primary paper.

The old compact ordered zero is preserved. No alternative physical kernel
has been adopted, and no physical entropy contribution has been evaluated
by this audit. A constrained propagator or a physical cut completed by
constraint and boundary terms is not excluded by this result.

## Evidence

- [Prospective protocol](holographic_bulk_covariance_protocol_20261004.md).
- [Exact argument and limitations](holographic_bulk_covariance_argument_20261004.md).
- [Internal challenge](holographic_bulk_covariance_review_20261004.md).
- [Frozen numerical report](../data/derived/holographic-bulk-covariance-v1/report.json).
- [Direct tensor calculation](../scripts/holographic_bulk_covariance.py).
- [Seven implementation tests](../tests/test_holographic_bulk_covariance.py)
  and [three independent projector tests](../tests/test_holographic_bulk_covariance_projector.py).

The report evaluates all six source-index legs at three separated
observations, in 55 and 80 decimal digits. Every tested leg has a resolved
nonzero L U. The largest precision difference is 2.99e-55; direct and reduced
covariant operators differ by at most 7.02e-81. Normalized trace and
divergence residuals are at most 1.70e-80. These are arithmetic controls,
not error bars on a physical prediction or certified interval bounds.

Six qualification gates and a fresh saved-report replay pass. The broad
bulk regression run passes 291 tests; the subsequently added independent
projector file passes three more, giving 294 distinct passing tests for
this checkpoint. The historical 548-test checkpoint was not rerun.

More decisively, the primary projector formula specializes to

    n n n n (L U) = (4x-3)/(16 pi x^(5/2) (x-1)^(3/2)) > 0, x>1.

At X=(1,0,0), Y=(3/5,0,0), the coordinate component is exactly
178125/(16384 pi)=3.460629179473127... . Differentiating the full bitensor
agrees with this independent target. All three full geodesic contractions
also agree. The analytic nonzero statement is therefore not inferred from
sampling alone. The primary formula is from the archived
[D'Hoker et al. paper, equations 5.34-5.40](https://arxiv.org/pdf/hep-th/9902042v1).

## What Changes Next

The finalized internal review supplies an additional analytic diagnostic,
SEPARATE from the frozen numerical report. At separated points it derives
E_X E_Y U=(1/8)H_X H_Y G3. The full Landau inverse in the older primary paper
also contains -(1/2)g_X g_Y G3, whose two-leg Einstein response cancels that
expression. Ordinary pure-gauge additions alone cannot do so. This does
not establish the intended field or its physical cut in the selected paper.
The trace addition contracts to zero with our actual pointwise TT vertices
at finite cutoffs, so it does not reverse the compact ordered zero.

Parent review independently read primary equations (5.8)-(5.13), checked
the full Einstein operator on g f (not the TT restriction applied to a
non-TT field), and verified the radial scalar identities symbolically:

```python
import sympy as s
Z, z = s.symbols('Z z', positive=True)
f = z**3/(2*s.pi*Z*(Z**2-z**2))
H = lambda q, v: s.diff(q, v, 2)+s.diff(q, v)/v-q/v**2
Et = lambda q, v: (q/v**2-s.diff(q, v, 2)-s.diff(q, v)/v)/2
target = 4*Z*z*(Z**4+4*Z**2*z**2+z**4)/(s.pi*(Z**2-z**2)**5)
assert s.factor(H(H(f, Z), z)/8-target) == 0
assert s.factor(-Et(Et(f, Z), z)/2+target) == 0
```

Both identities passed. They are not a new direct fourth-derivative test
of the entire tensor covariance. The review also records a separate
first-timelike-branch projector jump; the Euclidean report still correctly
declares that it did not compute a Lorentzian discontinuity. The physical
source-contracted consequence of that jump remains unestablished.

1. Identify the precise constrained or physical field used by the selected
   cut, and its admissible source and boundary domain. Do not equate TT
   gauge with a source-free equation of motion.
2. Track the nonlocal projector through the actual analytic continuation
   and source pairing. A Euclidean residual alone does not establish its
   Lorentzian commutator, or whether it survives the physical quotient.
3. Derive a completed Green or cutting identity with Q=L A and all necessary
   constraint, contact and boundary contributions retained. Do not delete
   the scalar projector branch or add a fitted normalization.
4. Only then identify the physical selected diagram, restore the original
   contour/modular endpoints and surface term, and apply the full goal's
   state-map, same-order-ledger and missing-matter feasibility gates.

The fixed-eta joint spatial limit and physical eta prescription remain
open. They do not by themselves repair the operator mismatch. A genuine
zero for the selected channel remains possible; a nonzero result is not
the acceptance criterion. External specialist review remains a future
validation step; no contact or submission has been made.

## Reproduction and Receipts

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_covariance.py --verify --workers 18
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_covariance*.py'
```

Report SHA256:
`82448563939ed1363b4b48aa325416f0f78f7f2fd1b5cf40a3b189f6eefc0e61`.
Argument SHA256:
`0f029b2c45bdfe427e1199dd973ed87ba68d22f5da0ae9af766998277853f245`.
Independent projector tests SHA256:
`9994d0b20185450a0fcbe826ee928c883b48ced54f1821e21151d3df22398a1b`.

The report preserves eight input receipts and two frozen inverse-primary
receipts. Its modular-Witten primary text receipt remains
`31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7`.
The follow-up argument and three projector tests were added after the
prospective numerical report; their separate receipts above make that
ordering explicit. No earlier report or failed result was overwritten.

Finalized internal review SHA256:
`c3ea12f7f083cb5744f345b6ac02d21da1e62806d100b2f61b0fd5a9bac8f235`.
The reviewer is closed and all parent calculation/test sessions are terminal.
The full goal remains active and incomplete.
