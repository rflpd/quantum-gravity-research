# Actual Two-Leg Slab: Independent Bounded Review

October 9, 2026. Only this NEW review file is owned and written. Parent
implementation, tests, protocols and reports are read only. No production
integration is duplicated. Internal review is not external validation,
novelty assessment or completion of the full reconstruction objective.

STATUS: bounded analytic/code and saved-node numerical review COMPLETE.
The original slab report remains FAILED at seven of nine gates. Its
actual sourced Green balance and actual-field controls pass, while its
single-grid auxiliary descendant/exchange quadratures fail. A SEPARATE,
explicitly post hoc multi-resolution composition passes its ten declared
checks. These are distinct outcomes; the composition does not replace
the original failed report or certify the physical observable.

## Code Decision

No sign, action-normalization, contraction or circular-operator bug was
found in the supplied implementation. The actual inverse-defined A0 and
R0, their independently evaluated operators, both source volumes and all
observation face types are used. Source/probe/stencil variants are applied
to the intended quantities. Initial-current and finite-mismatch signs
agree with the declared future-oriented slice convention.

The implementation's `all_faces` gate counts a dictionary prefilled with
six keys. Alone it would not detect missing face nodes or incorrect
directed weights. The task-generation loop does generate every face;
the reviewer will verify actual saved node counts, coordinates and weights
when the report is available. This is a gate-coverage limitation, not
evidence that a face was omitted. The final saved-node audit below
independently verifies every face, its node count and its signed weights.

Inspected: [slab implementation](../scripts/holographic_bulk_two_leg_slab.py),
[tests](../tests/test_holographic_bulk_two_leg_slab.py), and
[prospective protocol](holographic_bulk_two_leg_slab_protocol_20261009.md).
The [response-jets review](holographic_bulk_response_jets_review_20261009.md)
establishes why seven passing eps=.08 samples do not qualify an entire
slab and why the smaller eps=.04 source-derivative failure must remain.

## Actual Fields and Finite Identity

Use the existing finite cap and D=compact_pair.BOX, with observation slab
V=D and eps=.08. These source and observation regions happen to have the
same coordinates; their integrations and boundary roles remain distinct.
The fields are

```text
A0(X) = integral_cap U_W(Y,X):H[F](Y),
R0(X) = -integral_D U_C^eps(X,Y):H[q_A](Y),
Q_A = L A0,  Q_R = L R0,  L=-Box_tensor-2.
```

The complete cap preparation and full bank-difference tensor are retained.
R0 has no observation-dependent advanced window. All source faces remain
inside its boundary representation. The real source and stationary full
tensor continuation justify the already reviewed +2 Im(lower-bank)
implementation of R0. At fixed positive eps these fields are smooth and
TT in a neighborhood of the observation slab, analytically before
quadrature. No canonical equal-time contact value or exact causal support
is imposed at this regulator.

For TT tensors define

```text
j^a(A,R) = A^{bc} nabla^a R_bc-R^{bc} nabla^a A_bc,
S^{da}(A,R) = A^{df} R^a_f-R^{df} A^a_f,
W^a(A,R) = 2 nabla_d S^{da}-j^a(A,R) = 32piG omega_P^a(A,R).
```

Antisymmetry of S gives div div S=0; differentiating j gives
div j=A:Box R-R:Box A. Hence, without a homogeneous field equation,

```text
div W(A0,R0) = A0:Q_R-R0:Q_A,
I_A = integral_V A0:Q_R,  I_R = integral_V R0:Q_A,
sum_all_faces integral W(A0,R0) = I_A-I_R.
```

Both source terms are essential. In `observables`, the contractions use
the two inverse-metric factors for the two lower tensor slots, with
ordinary complex bilinear products, not conjugation. `green_current`
uses the full five-term P current with the reviewed factor two. Neither
operator is reconstructed from this balance. The reported closure
`abs(face_sum-I_A+I_R)` has the correct sign.

## Face Orientation and Action Factors

In (t,r,Y), g=diag(-N,1/N,r^2), N=r^2-1, and volume density is r.
`fold.domain_nodes` supplies signed face weights: lower -, upper +.
`observables` multiplies by r once; no extra unit-normal, lapse or Wick
factor belongs on these real observation faces.

The future-oriented t=0 current is +integral r W^t dr dY, while its
directed outward contribution to boundary(V) is negative. Therefore

```text
initial_current = -face['0:0'],
initial_descendant = +integral_Sigma0 r W^t(A0,H[q_A]),
initial_mismatch = initial_current-initial_descendant
                 = +integral_Sigma0 r W^t(A0,R0-H[q_A]).
```

The code's subtraction of the directed descendant density is correct.
It evaluates the descendant current independently on the same lower
face. Bilinearity permits a separate saved-jet reconstruction of the
mismatch current before integration. At finite eps and cutoffs this
mismatch is not set to zero by the limiting Cauchy theorem.

With k=3G/sqrt(2), M=kA0, R_f=kR0, alpha=3/(16pi sqrt(2)),

```text
tau_M=alpha Q_A,  tau_Rf=alpha Q_R,
omega_P(M,R_f) = k^2 W(A0,R0)/(32piG) = 9G W/(64pi),
Omega1-Omega0+Phi_side
 = 1/2 integral_V [M:tau_Rf-R_f:tau_M],
D_EL/G = -9 integral_D A0:H[q_A]/(64pi).
```

The code's exchange factor is correct. The current and initial mismatch
are stored in unscaled W units, so the same positive 9G/(64pi) multiplies
them for physical insertion fields. The prepared state variation has
the separately declared opposite sign. The sourced Green identity does
not, by itself, equate the selected exchange with the initial current:
terminal/lateral currents, source terms and the original kernel defect
are still required.

## Implementation and Control Coverage

At observation order8 only the reference fields are computed. At order12
every volume and face node saves A0, nabla A0, Q_A and R0, nabla R0, Q_R,
plus both stencil variants and the R0 source/probe variants. Source and
probe variants leave A0 unchanged, as required. The probe variant also
changes H[q_A] in the exchange and initial-descendant observables;
stencil variants retain the analytic descendant jets and alter A/R
derivatives. This correctly distinguishes source changes from derivative
changes.

`prepare` regenerates cap and source quadrature data before explicit
fork-based worker creation. The reused convolution routines read those
arrays without mutating them. This is deterministic shared input for the
Linux execution path, not reuse of a previously fitted result. The finite
source domain and cap remain fixed at every observation stencil point,
including those that straddle an observation face.

Expected node counts are n^3 volume nodes and n^2 nodes on each of six
faces: 896 total at order8 and 2592 at order12. The three volume-route
spot checks select fine-record indices 0,1728,1872, namely the first
volume node and first lower/upper time-face nodes. They are actual
quadrature nodes chosen without reference to numerical errors, but they
cannot certify the volume route throughout the whole slab.

Nodewise comparisons separately test source integration, probe source,
R stencil and A stencil for value, first jet and operator. TT residuals
are evaluated for every saved field variant at fine nodes and both
reference legs at coarse nodes. Here TT means trace/divergence of A0 or
R0 reconstructed from their values/first jets, not an independent
divergence test of Q_A or Q_R. No third tensor jets for that latter test
are saved or required by this protocol.

Integral refinements include both source volumes, the exchange integral,
face sum, EACH individual face, initial descendant current and initial
mismatch. The initial actual current is also covered by the lower-face
comparison. Source/probe/stencil checks are recomputed in the observables,
not merely reported as local field differences. The independent exchange
comparison uses the earlier high-order finite exchange, with its own
relative scale, and does not fit an action normalization.

The common Green scale is max(abs(I_A),abs(I_R),abs(face_sum),1e-20).
This is appropriate for a sourced balance that may contain cancellations,
but a small residual on this scale is not a relative-precision claim for
a much smaller difference I_A-I_R or individual initial mismatch.
`absolute_face_sum` measures cancellation between integrated faces, not
within each face. Saved node densities permit the stronger diagnostic
sum(abs(weighted node current)) if needed after inspecting the report.
Similarly inspect both absolute volume contributions before interpreting
a small net source difference.

The three focused tests check independent source contractions, detection
of cancelling face errors and complex field serialization. They do not
themselves validate the lower-face sign or the full Green identity; the
analytic checks above address the sign and the forthcoming report must
address the numerical identity. The parent reports these tests passed.
No tests or production were rerun by this reviewer.

## Independent Saved-Node Reconstruction

The reviewer read the [frozen slab report](../data/derived/holographic-bulk-two-leg-slab-v1/report.json),
108129549 bytes, SHA-256
`4306ba9f11397806610d05db0fc07b87c03a8a85f2d3e4f5937d8732f055f4bb`.
All nine immediate provenance entries match. The actual saved node counts
are 896 and 2592. Independently regenerated Gauss-Legendre abscissae and
weights match the saved points/weights for the volume and each directed
face, including lower/upper signs and n^3/n^2 counts. Thus face coverage
was checked from the records, not merely the prefilled summary dictionary.

Read-only vectorized arithmetic reconstructed the full five-term current
from the saved complex field values and covariant first jets, without
calling the parent current, integration, or report-generating routines.
It also reconstructed both source volumes, exchange, every face current,
both initial currents and their difference for all four fine variants
and the coarse reference. The initial mismatch was separately evaluated
as the integral of W(A0,R0-H[q_A]) from the saved jets; it agrees with
the difference of the integrated currents to floating summation precision.

All fine nodewise source/probe/stencil comparisons, all coarse/fine TT
residuals for all saved variants, and the three differentiated volume-route
spot comparisons were independently recalculated. Summaries and refinement
classifications agree with the saved report. Reordered tensor contractions
and summations can shift roundoff-sized comparison digits; they do not
alter any gate classification or the figures below. No production kernel
integral, source convolution or expensive replay was repeated.

## Original Slab Result: Seven of Nine

At observation order12, the two original fields give

```text
I_A = -6.902041332637282e-6 - 8.29484e-20 i,
I_R = -1.114158707998376e-6 - 3.51193e-14 i,
sum faces = -5.787882183056237e-6 + 3.18818e-18 i,
S = max(abs(I_A),abs(I_R),abs(sum faces)) = 6.902041332637282e-6.
```

The Green residual is 6.418053996e-8 on S, approximately 4.42977e-13
absolute. The order8 Green residual also passes at 1.532832861e-5.
The coarser derivative step .002 happens to give a smaller fine-grid
residual, 3.91874607e-9; shrinking the step is not evidence of monotonically
improving precision. Keep the declared reference and its residual.

All actual fine-node controls pass: source-integration maximum
4.25053405e-6, probe-source maximum 6.25767696e-10, R-stencil maximum
2.06482415e-6 and A-stencil maximum 1.41822819e-6. The maximum normalized
TT residual across BOTH grids and ALL variants is 4.98348930e-6, below
1e-5. The largest volume-route spot difference is 9.77321196e-8, below
1e-4. These are observed finite-node controls, not a continuous error bound.

The original combined integral gate and independent exchange check FAIL.
Decomposing the order8/12 comparison on S identifies their origin:

| Quantity | Normalized order8/12 change |
| --- | --- |
| I_A | 2.03846757e-6 |
| I_R | 3.42695096e-8 |
| Actual six-face sum | 1.32600947e-5 |
| Largest actual individual face | 2.65522701e-5 |
| Exchange integral int A0:H[q_A] | .05652434069 |
| Initial descendant current | 3.514729376 |
| Initial actual-minus-descendant mismatch | 3.514702823 |

All actual current faces pass separately; the largest change is the
lower-time face. The actual initial current changes from
2.024759885829171e-5 to 2.024778212315775e-5. In contrast, the auxiliary
initial descendant current changes from .05028838776098167 to
.050312646568405624. The latter drives the combined 3.514729376 failure.

The order12 exchange/G is 2.156863189508508e-5; its discrepancy from the
previous high-resolution exchange is 3.235274510e-4 relative, above 1e-4.
Successful Green closure does not fix either auxiliary quadrature. Both
failed gates remain false in the original report, with every original
node, variant and summary retained. No extra observation orders were run
to change that report's result.

## Cancellation Audit

The sum of moduli of the six actual integrated faces is 7.903172091e-5,
or 13.6547 times the magnitude of their sum. Saved node currents permit
an additional check: summing moduli BEFORE each face integration gives
9.475136820e-5 across all faces, or 16.3706 times the net face sum.
Within-face cancellation is most pronounced on the upper-Y face, where
the ratio is about 6.788. These cancellations are measured, not assumed
absent because the aggregate balance is small.

The absolute weighted-node sums of the source integrands are 2.288964974e-5
for I_A and 1.114158708e-6 for I_R: their ratios to the respective net
integrals are 3.31636 and approximately one. The initial descendant
current's weighted-node absolute sum is .06815837023 against signed
.05031264657 at order12. Its quadrature failure therefore need not arise
from huge sign cancellation: insufficient observation resolution of the
sharply varying descendant jets can matter even at a modest cancellation
ratio. The report diagnoses numerical resolution, not a physical anomaly.

## Separate Post Hoc Composition

After the failure was inspected, the parent supplied a separate
[composition protocol](holographic_bulk_two_leg_composition_protocol_20261009.md),
[implementation](../scripts/holographic_bulk_two_leg_composition.py),
[tests](../tests/test_holographic_bulk_two_leg_composition.py), and
[frozen report](../data/derived/holographic-bulk-two-leg-composition-v1/report.json).
The report's SHA-256 is
`32f5dfd942fedfd4aa2f9e2a35e3871f967ecff2302bc98471068ddb38d8a408`.
Its six immediate provenance entries match, giving fifteen across the
two new reports. Its ten declared composition gates pass.

Reuse is mathematically compatible because the auxiliary functionals
are EXACTLY the same int_D A0:H[q_A] and initial W(A0,H[q_A]) as in the
prior projector computation. The inspected implementations share the
same D, cap, preparation/probe definitions, full A0 kernel, tensor
conventions and physical factors. Both chosen auxiliary rows have cap
10/panel18/prepared96, step .001 and probe1024; the fine row is observation
order40 and the comparison is order28. Probe1536 at order40 supplies a
separate source-rule check. Neither auxiliary functional depends on the
R0 regulator. Reusing their saved integrals does not replace R0 by H[q_A].

The code checks immediate input provenance and the stated orders, cap
configuration and stencil. Its `checked_report` function does not
recursively inspect the provenance INSIDE nested report files. To close
that guard gap for this reviewed batch, the reviewer recursively checked
six input reports and all thirty unique referenced paths; no mismatch
was found. A future arithmetic replay's immediate hash check alone should
not be described as recursively checking every current helper. The
matching shared helpers and the node geometry audit establish compatibility
for the present inputs; assertions of configuration alone would not suffice.

The composition retains actual A0/R0 volumes and currents from order12
and all their independent refinements. Only the under-resolved exchange
and initial descendant are replaced by their separately computed finer
values. This is explicit POST HOC multi-resolution accounting, not a
prospectively all-pass slab production or a fresh independent experiment.
Its embedded `actual_summary` still contains the original failed-grid
auxiliary values; use the separately labeled `values` for the composed
result. Both inherited failed gates are explicitly retained.

## Composition Arithmetic and Sign Correction

Recomputed on the NEW slab scale S, the maximum actual order8/12 source
volume/current-face change is 2.65522701e-5. Actual source/probe/stencil
changes are at most 9.86118352e-7. For the reused auxiliary integrals:

| Comparison | Exchange integral change / S | Initial descendant change / S |
| --- | --- | --- |
| Observation order28/40, probe1024 | 6.42058654e-6 | 3.41912664e-5 |
| Probe1024/1536, order40 | 5.80426403e-12 | 6.58497289e-10 |

The future-oriented descendant current is MINUS the archived directed
lower-time W face. Thus it decreases from .050310819219599325 at order28
to .05031081898360979 at order40, a signed change -2.35989533e-10.
The actual initial current increases by +1.83264866e-10 between orders8
and12. The mismatch changes therefore ADD rather than cancel. The
reviewer's correction to the initially proposed cancellation estimate
was incorporated in the composition's conservative gate:

```text
[abs(delta initial_actual)+abs(delta initial_descendant)] / S
 = 6.074353650768029e-5 < 1e-4.
```

This uses the sum of absolute observed changes, not the accidentally
smaller difference of their magnitudes. It is an empirical refinement
control, not a rigorous total error bound. The source/probe/stencil
changes in the actual initial current remain separately controlled.

The composed values, showing real parts, are

| Quantity | Value |
| --- | --- |
| Initial W(A0,R0) | 2.024778212315775e-5 |
| Initial W(A0,H[q_A]) | .05031081898360979 |
| Initial mismatch W(A0,R0-H[q_A]) | -.05029057120148663 |
| Exchange integral int A0:H[q_A] | -.0004820038028632262 |
| Actual physical initial current/G | 9.063378594979504e-7 |
| Finite insertion exchange/G | 2.157561219790516e-5 |
| Physical initial mismatch/G | -.002251123030583864 |

The full complex values remain in the input/composition reports. The
initial current is plainly not the exchange, and the finite mismatch
is nonzero on the sampled prescriptions. Neither fact identifies the
canonical kernel defect, removes its terminal datum, contradicts an
ordered local Cauchy theorem, or determines the physical entropy.

The new checks address specified observation/source/stencil differences,
not every inherited numerical uncertainty. In particular they do not
promote the earlier grouped cap/preparation checks into a separate error
bound on the much smaller S. For perspective, a historical cap8/14 to
10/18 change of the descendant lower-time face was about 1.99e-8, or
.00288 on this S, at a different probe256/step.002 configuration. That
is not an estimate of the present fine row's error, nor a new gate for
this composition; it shows why inherited controls cannot simply be
reinterpreted as a uniform 1e-4 bound on all composed quantities. Keep
the fixed cap/source prescription and finite-error qualifications explicit.

## Verification and Closeout

The reviewer inspected the [results draft](holographic_bulk_two_leg_slab_results_20261009.md)
and [observable-bridge next steps](holographic_bulk_observable_bridge_next_20261009.md).
They distinguish the failed single-grid report, the post hoc composition
and the unresolved physical source/state/observable map. No need for
another fixed-.08 grid follows from the final composition checks; an
audit of the actual published preparation and modular source is a
different task, not something performed by this review.

The parent reports all twenty-two focused tests passed. Full slab replay
is TERMINAL and matches the frozen report, retaining seven of nine gates
and intentional exit status 1. Composition hash/arithmetic replay is
TERMINAL with ten passing gates and exit status zero. These replay/test
outcomes are parent-reported; the reviewer independently reconstructed
saved-node numerics and provenance rather than rerunning production.
Composition replay does not regenerate its expensive input integrations.
The prior full-suite coarse Ward failure is not converted to a pass.

Final bounded decision: accept the evidence for the fixed-.08 sourced
two-original-leg Green balance under its actual node and refinement
controls, and accept the separately labeled composition as compatible
finite numerical accounting at its declared prescriptions. Do NOT mark
the original slab report all-pass. The eps=.04 derivative failure,
regulator/cutoff limits, original kernel defect and terminal normalization,
actual modular-source extension, physical covariance/surface identification,
matter/reference terms and state map remain outstanding. No entropy,
unification, novelty or full-objective completion is established.
