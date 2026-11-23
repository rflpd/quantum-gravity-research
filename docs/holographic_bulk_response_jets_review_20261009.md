# Fixed Response Jets: Independent Bounded Review

October 9, 2026. Internal saved-data/code review, not a production rerun,
external validation or novelty assessment. Only this NEW review file is
owned and written. Earlier implementations, protocols, reports and reviews
were read only. The bounded review is complete.

## Decision

The frozen derivative-control report genuinely FAILS its source-integration
gate: eleven first-jet/operator comparisons at six observation points
exceed 1e-4, all at eps=.04. Its other five gates pass. The failure is not
hidden by the successful value, TT, stencil or volume/face checks and must
remain a failure. The supplied code correctly separates those controls;
no new sign, tensor-index or circular-operator construction issue was found.

At eps=.08 and .12, all declared controls pass at the seven sampled
observations. A prospective ACTUAL two-leg test at fixed eps=.08 is a
reasonable next action provided it controls the fields and derivatives
on its actual volume and face nodes. This is not qualification of eps=.04,
a uniform slab estimate, or extrapolation to the causal limit. For .04,
the supported next diagnostic is localized source integration with saved
source-face derivative contributions, not another blind global-order
increase or a looser threshold.

Inspected: [implementation](../scripts/holographic_bulk_response_jets.py),
[prospective protocol](holographic_bulk_response_jets_protocol_20261009.md),
[tests](../tests/test_holographic_bulk_response_jets.py),
[frozen report](../data/derived/holographic-bulk-response-jets-v1/report.json),
[results draft](holographic_bulk_response_jets_results_20261009.md), and
[next slab protocol](holographic_bulk_two_leg_slab_protocol_20261009.md).
The [fixed-response review](holographic_bulk_fixed_response_review_20261009.md)
supplies the already checked bank sign, complex Killing-time continuation,
source Stokes and finite equal-time contact qualifications.

## What Was Actually Compared

R0=-integral_D U_C^eps:H[q_A] retains D=compact_pair.BOX, the actual real
probe, all six directed source faces and the complete continued tensor
geometry. Observation derivatives keep D fixed and introduce no advanced
window. Q_R=L R0 is still independently differentiated, never inferred
from a desired Green residual. The five configurations at each point are:

| Route | D-integration order | Probe-source order | Derivative step |
| --- | --- | --- | --- |
| Six-face reference | 28 | 1024 | .001 |
| Six-face source-integration change | 20 | 1024 | .001 |
| Six-face probe-source change | 28 | 768 | .001 |
| Six-face stencil change | 28 | 1024 | .002 |
| Independent source volume | 28 | 1024 | .001 |

Each saves R0, nabla R0 and Q_R. The first jet's indices are (derivative,
first tensor slot, second tensor slot); it is a covariant derivative,
not an ordinary derivative. Source-integration order changes quadrature
over D's faces; probe-source order changes the underlying compact boundary
source integration. These must not be conflated as one "source order."

The seven observations are the center of D and the centers of its six
faces. They are neither source-face diagnostics nor observations at all
corners, edges or eventual slab quadrature nodes. Face labels refer to
where X is sampled. Their failure does not identify which SOURCE face is
responsible for the error in R0(X).

Comparisons use each reference FIELD'S own coordinate Frobenius norm,
with floor 1e-20. Thus a small value discrepancy cannot conceal a larger
first-jet or Q_R discrepancy. These are fixed-chart numerical controls,
not invariant tensor error bounds or directly estimated errors in an
integrated Einstein current. At an observation face, the real centered
stencil extends into a neighborhood on both sides; this is legitimate
for the smooth finite-eps field and must not be clipped to the slab.

## Independent Reconstruction

Report SHA-256:
`d229586ad157fa8d23c86c5fd80befb3355f4c003c97b0b447ad2ea7cb68cfec`.
All SIX report provenance entries match. All NINE entries inherited
through the frozen fixed-response report also match. No production module
was called to regenerate the rows during this review.

From the saved arrays, the reviewer checked all 105 row shapes, finite
entries, configuration assignments and point groupings; recomputed all
252 field/jet/operator comparisons; and reconstructed all 42 reference
trace/divergence residuals. For g^{-1}=diag(-1/N,N,1/r^2), the latter are

```text
trace = abs(sum_a g^{aa} R0_aa)/max(norm(R0),1e-20),
divergence = norm(sum_a g^{aa} (nabla_a R0)_ab)
             /max(norm(R0),1e-20).
```

Unlike the previous fixed-response report, the saved first jets here make
independent divergence reconstruction possible. Every saved check, maximum,
gate and the overall `all_gates_pass=False` matched. The maximum residuals
are:

| Check | Recomputed maximum | Threshold | Outcome |
| --- | --- | --- | --- |
| D-source integration 20/28 | 4.384983012e-4 | 1e-4 | FAIL |
| Boundary probe source 768/1024 | 3.996391255e-10 | 1e-4 | pass |
| Stencil .002/.001 | 1.303232345e-5 | 1e-4 | pass |
| Differentiated volume/six-face routes | 3.645213413e-6 | 1e-4 | pass |
| Reference trace | 2.403065756e-14 | 1e-5 | pass |
| Reference divergence | 1.842552334e-6 | 1e-5 | pass |

Maxima separated by regulator clarify what is and is not qualified:

| eps | D-source integration | Probe source | Stencil | Volume/face | Divergence |
| --- | --- | --- | --- | --- | --- |
| .12 | 4.11938343e-7 | 3.99639126e-10 | 1.94816400e-7 | 4.11048796e-7 | 1.84350203e-8 |
| .08 | 4.74540800e-7 | 2.44942586e-10 | 6.43677878e-7 | 7.78421831e-7 | 8.60380681e-8 |
| .04 | 4.38498301e-4 | 1.48073134e-10 | 1.30323235e-5 | 3.64521341e-6 | 1.84255233e-6 |

The first four columns maximize over value, first jet and operator at
the seven observations. No maximum over a continuous slab is available.

## Failed Comparisons and Attribution

All eps=.04 source-integration comparisons are retained below; the fixed
1e-4 criterion determines each outcome:

| Observation | Value | First jet | Operator |
| --- | --- | --- | --- |
| Center | 2.65795090e-6 | 1.88300883e-4 | 4.38498301e-4 |
| Lower t face center | 9.14282330e-8 | 2.31135402e-5 | 1.85648217e-5 |
| Upper t face center | 8.90788341e-6 | 3.80258367e-4 | 3.11516648e-4 |
| Lower r face center | 2.64465736e-6 | 3.06439185e-4 | 2.71864772e-4 |
| Upper r face center | 9.61179744e-7 | 3.75647353e-5 | 1.52169341e-4 |
| Lower Y face center | 4.28133671e-6 | 1.98830072e-4 | 2.83965959e-4 |
| Upper Y face center | 3.76561561e-6 | 1.69927893e-4 | 2.18608162e-4 |

There are five failed first jets and six failed operators; all seven
values pass. The lower-time observation is the sole point where all
three source-order comparisons pass. At the center, norm(Q_R)=140.8732
and the absolute operator difference is .06177265. The first-jet norm
is 22.53787 and its absolute difference .00424390. Across the seven
.04 reference samples, first-jet norms are 9.28 to 45.01 and operator
norms 103.96 to 222.88. The failure is not a near-zero denominator or
activation of the 1e-20 normalization floor.

Only D-source quadrature changes in the failed pair. That directly
establishes sensitivity of the differentiated approximation to source
discretization, including its interaction with the fixed derivative
stencil. At the center the Q_R discrepancy is about 400 times its stencil
comparison, about 471 times its volume/face comparison, and millions of
times its probe-source comparison. Raising the boundary probe-source
order or shrinking the stencil is not the remedy indicated by these data.

It is nevertheless NOT established that order28 is inaccurate, that
order20 alone is inaccurate, or that a particular source face dominates.
The finer volume/face agreement is useful independent evidence and may
indicate that the coarse order is the problem; it cannot waive the failed
declared refinement. The two routes still share the kernel, source and
observation operator and are not a proof against every common error.

Passing TT is also not a substitute for quadrature convergence: a weighted
sum of observation-TT kernel columns can remain TT while its integral
amplitude is poorly resolved. Likewise a stable stencil may differentiate
an inaccurate quadrature approximation consistently. The report correctly
retains these logically distinct gates rather than combining their
successes into an asserted source-continuum certificate.

## Recommended Finite-.08 Slab Test

The supplied next slab protocol declares V=D, eps=.08, both actual legs
A0 and R0, independent Q_A and Q_R, both source volumes and all six
observation current faces. Its signs and factors are consistent with

```text
div W(A0,R0)=A0:Q_R-R0:Q_A,
omega_P(kA0,kR0)/G = 9 W(A0,R0)/(64pi),
D_EL/G = -9 integral_D A0:H[q_A]/(64pi).
```

The directed lower-time face is minus the future-oriented initial
current. Retain the actual initial mismatch against H[q_A], terminal
and lateral currents, and the original kernel defect. Source TT/Stokes
or a sourced slab identity alone does not identify an initial current
with the selected exchange.

No objection to that prospective .08 experiment. The declared nodewise
source/probe/stencil controls, TT checks, saved first jets, independent
volume-route spot checks and per-face observation refinement address the
right remaining risks. They must be executed, not inferred from these
seven samples. Audit BOTH current contractions and source-volume errors:
their cancellation may amplify otherwise small relative field errors.
Use the declared common integral scale in addition to the per-field norms;
do not normalize an inaccurate operator only by a small contracted result.

Retain inherited cap/preparation controls as grouped finite diagnostics,
not separate rigorous preparation bounds. The .04 report remains failed
and visible. A successful fixed-.08 balance would be a finite-regulator
result, not evidence of uniformity in eps, cutoff removal, canonical
equal-time contacts, physical entropy, state-map completion or novelty.
No slab integration had been executed at the latest parent update.

## Source Panels for eps=.04

A new prospective panel diagnostic should first retain R0, nabla R0 and
Q_R contributions from EACH SOURCE FACE before their sum, together with
the independently differentiated source volume. The current saved rows
do not localize the quadrature error. Use these contributions to decide
which source coordinates and panels need resolution rather than assuming
that the observation label identifies the responsible source face.

The full invariant supplies a useful geometric guide. Near an interior
observation X, with dt=t_X-t_Y, spatial displacements dr,dY and
N_X=r_X^2-1,

```text
2(Z_- -1) approximately dr^2/N_X+r_X^2 dY^2-N_X(dt-i eps)^2.
```

This is a local small-separation expansion, not an error bound or a
replacement kernel. It suggests resolving the broadened near-null ridges
and the neighborhood of coincidence, including their intersections with
each source face. Near coincidence the coordinate smoothing scales are
roughly eps in t, N_X eps in r and sqrt(N_X)*eps/r_X in Y. Away from
that neighborhood use the EXACT complex invariant and the actual tensor
jet integrands to guide subdivision. The analytic compact source's own
variation also matters. Positive eps removes real singularities here;
there is no reason to introduce a principal-value rule, remove a contact,
or change the causal prescription to perform this panel test.

An appropriate bounded method is composite Gauss quadrature on the
original source faces, with finer panels near the identified ridges and
coarser panels elsewhere. Keep every endpoint and orientation. Refine
panel widths and local orders independently, and compare the differentiated
volume route at selected points. Do not increase every global direction
merely because some derivative comparison failed. A fixed panel pilot
on the failed observations can test the diagnosis before any full slab
work at .04; its budget and acceptance criteria should be declared first.

For observation finite differences, build a common source partition/node
set covering the ENTIRE observation stencil, then freeze it across that
stencil. Independent adaptive mesh changes at each shifted observation
can themselves contaminate first and second differences. Even a shared
mesh does not eliminate quadrature error, so check the resulting jets
under independent panel refinement. If adaptive tolerances are used,
account for amplification of value errors by approximately h^-1 and
h^-2, with the actual stencil and metric factors. Analytically
differentiating the integrand under the fixed finite-eps integral is
another possible later method, but is not implemented or validated here.

Keep the physical region, kernel banks, exact source definition, action
factors and failed 1e-4 criterion fixed. No fitted balance residual may
define Q_R. Success at .04 would still require its own observation-node
and integration controls; success of a panel pilot is not an automatic
continuum or regulator-limit theorem.

## Verification Status and Conclusion

The parent reports the fresh full response-jets replay TERMINAL with an
exact report match, retained five of six passing gates and intentional
exit status 1. That is reproducibility of the failure, not a replay
mismatch or an all-pass scientific result. The results draft still listed
replay pending when inspected; this later terminal update supersedes it.
Its three focused tests were inspected but not rerun, and no full-suite
or production-repeat claim is made by this reviewer.

Final bounded conclusion: saved first jets now independently expose and
verify the eps=.04 source-integration derivative failure. The .08 and .12
samples support a controlled finite-regulator next experiment only.
Preserve the failed report, test the actual .08 slab nodes, and diagnose
.04 with source-face/panel resolution before seeking a new qualification.
The full reconstruction objective remains unchanged and incomplete.
