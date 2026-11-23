# Actual Two Leg Finite Accounting

October 9, 2026. The previous turn was progress: independently reproduced
source-derivative failures determined this experiment. The full objective
remains ACTIVE. This batch computes both original finite inverse legs,
not a replacement of the second leg by its limiting descendant field.

## Original Slab Computation

The [slab protocol](holographic_bulk_two_leg_slab_protocol_20261009.md),
[implementation](../scripts/holographic_bulk_two_leg_slab.py) and
[frozen report](../data/derived/holographic-bulk-two-leg-slab-v1/report.json)
use actual A0=int_cap U_W:H[F], R0=-int_D U_C^eps:H[q_A], eps=.08,
V=D=compact_pair.BOX. Q_A=L A0 and Q_R=L R0 are independently
differentiated. All source and observation faces are retained. No
advanced window or homogeneous replacement is introduced.

The report saves896 order8 and2592 order12 observation nodes, including
field values, covariant first derivatives, both operators and all required
source/probe/stencil variants. It is approximately104 MiB. The saved
data permit reconstruction of each source contraction and current.

The original report passes SEVEN of nine gates. Integrated Green closure,
all node controls, the independent volume-route spots and face coverage
pass. Combined integral refinement and the exchange comparison FAIL.
No failed row, criterion or original report has been replaced.

At order12, real parts of the dimensionless quantities are:

| Quantity | Value |
| --- | ---: |
| I_A=int A0:Q_R | -6.902041332637282e-6 |
| I_R=int R0:Q_A | -1.1141587079983762e-6 |
| Sum of six W(A0,R0) faces | -5.7878821830562374e-6 |
| Green residual on common scale | 6.418053995698745e-8 |
| Absolute sum of integrated current faces | 7.903172090732522e-5 |

The common scale S=max(abs(I_A),abs(I_R),abs(sum faces)) is
6.902041332637282e-6. All complex values and residuals are retained.
The finer stencil has visible roundoff: step.002 gives Green residual
3.91874607e-9, smaller than the reference. Smaller steps are not assumed
automatically better.

Maximum actual-node source-integration, probe-source, R0-stencil and
A0-stencil changes are4.25053405e-6,6.25767696e-10,2.06482415e-6 and
1.41822819e-6. Maximum normalized TT residual across coarse and fine
nodes and variants is4.98348930e-6. Three independently differentiated
source-volume checks at actual quadrature nodes agree with the source-face
route to9.77321196e-8 or better. These are numerical controls, not uniform
or rigorous error bounds.

## Why the Single Grid Failed

The actual two-leg volumes and each of its six currents change by at
most2.65522701e-5 on S between observation orders8 and12. However the
same grid is inadequate for the auxiliary H[q_A] integrals:

- The exchange/G is2.1568631895085083e-5, differing from the earlier
  qualified finer value by3.23527451e-4 relative, above1e-4.
- The initial descendant current changes from .05028838776098167 to
  .050312646568405624. Its change divided by S is3.51472938.

Consequently the combined refinement gate genuinely fails even though
the original two-leg balance itself converges. Increasing the source
probe order on the same observation grid does not resolve this. No new
grid was launched to erase the failure.

## Transparent Multi Resolution Composition

The [composition protocol](holographic_bulk_two_leg_composition_protocol_20261009.md)
was declared AFTER inspecting the failure. This is explicitly post hoc
reuse, not an independent new production experiment or a changed gate.
The [separate report](../data/derived/holographic-bulk-two-leg-composition-v1/report.json)
retains both failed slab gates and passes its TEN composition checks.

It uses only actual two-leg terms from the slab computation. The exchange
and initial W(A0,H[q_A]) come from the prior projector order40/probe1024
report, with order28/probe1024 and order40/probe1536 controls. The cap,
preparation, source, physical region, derivative step, tensor kernel and
current normalization match; these auxiliary integrals do not depend on
the R0 regulator. All input hashes are checked. No fitting or offset occurs.

On the NEW common scale S, the reused exchange and initial-current
observation changes are6.42058654e-6 and3.41912664e-5; their independent
probe changes are5.80426403e-12 and6.58497289e-10. The initial-mismatch
control uses the SUM of the absolute changes of its two terms, not a
cancellation:6.07435365e-5, below1e-4. Actual-source/probe/stencil integral
changes remain below9.87e-7 on S. All these are observed differences,
not certified error bounds.

Composed finite values (real parts):

| Quantity | Value |
| --- | ---: |
| Initial W(A0,R0) | 2.0247782123157754e-5 |
| Initial W(A0,H[q_A]) | .05031081898360979 |
| Initial W(A0,R0-H[q_A]) | -.05029057120148663 |
| Actual physical initial current/G | 9.063378594979504e-7 |
| Finite insertion exchange/G | 2.157561219790516e-5 |
| Physical initial mismatch/G | -.002251123030583864 |

The physical current/G factor is9/(64pi); the exchange/G factor is
-9/(64pi) times int A0:H[q_A]. The initial current is minus the directed
lower-time face. These are finite compact-region values at eps=.08,
NOT physical entropy coefficients. In particular the initial current
alone is not the exchange. The original kernel defect, terminal datum
and lateral/source terms cannot be assumed away. The large finite
descendant mismatch does not contradict an ordered local Cauchy limit.

## Verification

All22 focused tests run in this batch pass (three slab, two composition,
seven response and ten projector tests). The whole bulk suite was not
rerun; its previous438/439 run retained the known coarse Ward failure.
All15 top-level provenance entries across the two new reports match.
The slab full replay regenerates all source/cap data and node fields,
matches the saved report and retains7/9 gates with intentional exit1.
The composition hash/arithmetic replay passes10/10 and exits0; it does
NOT regenerate the expensive input integrations. Those have separate
completed production replays.
The [completed bounded review](holographic_bulk_two_leg_slab_review_20261009.md)
has now independently reconstructed every saved source/current integral,
node control, face geometry and signed weight, as well as the composition.
The reviewer was read and closed; all batch computations are terminal.
It accepts the finite identity and compatible composition within their
declared scope, not either failed original gate or physical entropy.

The composition replay checks immediate input provenance, not recursively
every nested helper. For this batch the reviewer additionally checked six
input reports and all30 unique referenced paths recursively; no mismatch.
Future arithmetic replays must not be described as recursive source audits.

Inherited cap/preparation controls remain an important limitation. They
were grouped checks at other settings and do NOT establish a separate
1e-4 error bound on the smaller two-leg scale S. The review notes a
historical lower-time descendant-face cap change of about1.99e-8, or
.00288 on S, at probe256/step.002. This is not a bound on the present
fine row, but rules out treating the ten composition checks as a complete
accuracy certificate for all continuum inputs. No such claim is made.

Review SHA256:
65cd02fc7e635e24324ac9563edc2b7fe0eff93a31fdcc3392231754da626626

```text
slab report SHA256
4306ba9f11397806610d05db0fc07b87c03a8a85f2d3e4f5937d8732f055f4bb
composition report SHA256
32f5dfd942fedfd4aa2f9e2a35e3871f967ecff2302bc98471068ddb38d8a408
```

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_two_leg_slab.py --verify --workers 32
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_two_leg_composition.py --verify
```

The smaller eps=.04 derivative failure remains unresolved. This batch
does not take a causal or spatial-cutoff limit, identify a physical
graviton covariance, implement the actual final modular source, compute
the physical surface contribution, complete a state map or matter/reference
ledger, or compare a full unfitted sum with the replica result. No novelty,
external validation or unification is claimed.
