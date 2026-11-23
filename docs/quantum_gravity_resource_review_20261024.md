# Independent resource-allocation and string-benchmark review

2026-10-24. **Disposition: accept the string benchmark within its stated
scope; accept the proposed short H-plus-R allocation with the amendments
below. Do not authorize sustained computation or treat this as a final
selection of a quantum-gravity programme.**

The case for one more holographic analytic test is a concrete unresolved
dependency of the original full goal, together with reusable qualified
inputs and a falsifiable source-contracted identity. It is not the number
of completed jobs, the continued existence of an old goal, or evidence
that H is superior to string theory. The proposed numerical ceiling is
reasonable as a ceiling, but its analytic allocation and stop conditions
need to be made operational.

Only this review is newly written, once. No original proposal, benchmark,
handoff, prior review, script, report, or raw source is changed. No agents,
external contacts, production reruns, or new numerical integrations were
used. The scientific primary-source assessment is limited to the archived
paper's Table 1, equations (1.8), (4.14), and their relevant explanatory
passages. This is a bounded project decision, not an exhaustive literature
review or an external specialist assessment.

## 1. The string benchmark passes, with a precise boundary on its meaning

The [benchmark note](quantum_gravity_string_benchmark_20261024.md) and
[script](../scripts/quantum_gravity_string_benchmark.py) correctly transcribe
[archived equation (4.14)](../data/raw/quantum-gravity-strategy-string-20261024/2602.11254v2.html#S4.E14).
Writing left minus right gives exactly

~~~text
r1(n)=[(-2+n/3)^2-(4+n)]/8
     =n(n-21)/72,

r2(n)=[5n^2-56n+200-(200+49n)]/200
     =n(n-21)/40.
~~~

Thus the common algebraic roots are 0 and 21. At n=5 the residuals are
-10/9 and -2. Omitting the first displayed one-half changes its first
term from (-2+n/3)^2/8 to (-2+n/3)^2/4 and leaves 25/8 at n=21.
These agree with the [saved report](../data/derived/quantum-gravity-string-benchmark-20261024/report.json).
The three input hashes recorded there match the current script, archived
HTML, and manifest. I checked the transcription and reduced algebra;
I did not run or import the production script.

The n=0 root must not be described as algebraically absent. Footnote 17
next to (4.14) explains that at n=0 the singlet channel coincides with
the symmetric channel already matched earlier, so the condition loses
its independent content. It also lies outside the stated nonempty
tensor-external-field problem. Selecting the positive tensor-multiplet
domain then leaves n=21 for these equations.

The neighboring discussion adds an important limitation: the second
condition uses mixed tensor/graviton correlator input, and extending the
consistency to all higher h=bar(h) values is stated as a conjecture.
The script reproduces neither those OPE inputs nor the functional ansatz,
block decomposition, full tower, or full one-loop amplitude. Its
all_pass field means the six declared reduced checks passed.

**The n=21 conclusion is conditional.** The introduction explains that
the strong version uses an n-independent channel function, making the
crossed singlet leading logarithm linear in n while its OPE prediction
is quadratic. The assumed function space and channel/OPE inputs matter.
[Equation (1.8)](../data/raw/quantum-gravity-strategy-string-20261024/2602.11254v2.html#S1.E8)
explicitly permits

~~~text
H_t^(2)=F_t+sum_(i=1)^4 beta_i B_i+(n-21) R_t.
~~~

The remainder is constrained: it does not alter the already matched
flavoured-channel double-log discontinuities and requires a larger
functional structure. It is not an arbitrary fitted constant. Its
presence prevents interpreting the strong-ansatz result as an
unconditional bootstrap uniqueness theorem for quantum gravity.
Conversely, allowing this remainder is not by itself proof of a
unitary, anomaly-free ultraviolet completion for arbitrary n. The
benchmark note correctly avoids both conclusions.

**The mass mismatch is also correctly restricted.**
[Table 1 and its preceding spectrum paragraph](../data/raw/quantum-gravity-strategy-string-20261024/2602.11254v2.html#S2.T1)
give h=bar(h)=p/2 for the scalar half-BPS superprimaries s_p^i and
sigma_p. Their KK labels are integral, with p>=1 for s_p^i and p>=2
for sigma_p. Hence Delta=p. For a scalar on unit-radius AdS3,

~~~text
m^2=Delta(Delta-2)=-3/4
  <=> p^2-2p+3/4=(p-1/2)(p-3/2)=0.
~~~

Neither root is an allowed integer p in these two scalar towers.
Including both roots checks the two mass/dimension branches; silently
choosing the other quantization does not make an integer-p match.
The V_p^+ and V_p^- entries are spin-one primaries, to which this scalar
mass formula is not being applied.

This rules out identifying the frozen real scalar directly with these
listed scalar superprimaries. It says nothing general about all string
states, descendants, other sectors, backgrounds, interactions, or
possible constructions. A matching mass elsewhere would still not
supply a consistent retained sector or its quantum entropy ledger.

The adjacent discussion in section 4.2 explicitly distinguishes the
six-dimensional (2,0) K3 theory from the (2,2) T4 theory. Extra fermionic
superprimaries change the latter's double-particle spectrum, mixed
correlators, and leading-log inputs. Consequently the script's n=5
failure is a control on these K3-type equations, not a refutation of
the T4 theory.

There is one wording amendment to the resource table. Replace the
potentially universal reading of “no consistent truncation supplies our
missing entropy terms” by:

> No consistent truncation, interaction dictionary, or quantum-field
> accounting supplying the missing terms has been established in this
> project. The tested Table 1 scalar identification fails.

This preserves the documented negative result without asserting a
no-go theorem. The benchmark's own qualified conclusion is sound.

## 2. The full old goal supplies the relevant decision criteria

The authoritative scientific requirements are the Objective and
Required evidence sections of the
[reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md#objective),
read alongside the
[approved reassessment](quantum_gravity_strategy_reassessment_20261024.md)
and its [replacement research objective](quantum_gravity_goal_20261024.txt).
The reassessment permits reprioritization; it does not require preserving
H's dominance. The old reconstruction remains an unfinished project,
not an obligation to spend the rest of its numerical budget.

The proposed original pure-source test has a legitimate place in the
full programme, but its contribution is sharply limited:

| Old full-goal requirement | What the proposed test can change | What it does not complete |
| --- | --- | --- |
| Three-state dictionary: pure primary, affine primary/vacuum mixture, and Euclidean double-trace source; distinguish state equality, reduced tangents, and particular observables | It can establish a physical mixed metric leg for the declared pure-source preparation | It cannot transfer that leg or its entropy coefficient to the other two states, or close their order-G dictionary |
| Complete same-order metric, shape, matter-state, counterterm/dressing, and gravitational-entropy ledger with common regulators and gauge | It can locate a definite constraint, source-variation, contact, or boundary term and fix its coefficient and placement | It does not evaluate every ledger entry, prove a common interacting subregion algebra, or remove regulators |
| Published selected modular-Witten contribution, including volume AND actual QES surface, in the paper's state | Physical source-contracted sewing is a necessary prerequisite | A finite cap/fold equality, Euclidean boundary form, or horizon coefficient alone is not the modular integral or QES charge |
| Independently challenged feasibility before transplantation or missing single-real-scalar matter work | A resolved sewing residual can allow or reject a specified extension | This resource review is not approval of an as-yet unconstructed physical covariance or a missing-matter calculation |
| Independently computed full bulk sum and unfitted comparison with the frozen replica result, without double counting | A qualified ingredient can eventually enter that sum | An identity, obstruction, boundary target, or partial diagram is not a value for the missing contribution or full agreement |

The documented pure-source matching obstructions make exact source tuning
within the excluded class a poor investment. They do not establish the
remaining physical gravitational leg. The existing boundary tree target
helps define a later unfitted check; it is not permission to infer a
missing bulk coefficient by subtraction.

The [fixed-X decision](holographic_mixed_fixedX_decision_20261024.md)
provides a useful explicit guard against substitution. Its affine-state
coefficient requires independent reference and tangent changes r,d1
on a common regulated algebra:

~~~text
Q_alg,1=integral_0^infinity ds {
 Tr(d1 R_s d R_s)-Tr(r R_s d R_s d R_s)}.
~~~

A pure-source contour result does not determine r,d1, any unaccounted
gravitational/edge term, or the complete shape force of that different
state. It must not be advertised as doing so.

## 3. Why a short H-plus-R test is justified, and where the argument ends

The useful forward-looking evidence is the existence of qualified
Euclidean response/domain results, an action normalization, actual
regulated scalar legs, and an explicit identity whose failure changes
the admissible operator/diagram ledger. These reduce the cost of a
specific next test. Reusing proved work is a legitimate prospective
advantage; counting past jobs or time spent is not.

The [saved scalar spectral report](../data/derived/holographic-bulk-scalar-spectral-v1/report.json)
has ten passing gates and a runtime of about 14.52 seconds with one
worker. Its scope is sampled free-scalar initial-jet and covariance
agreement. It explicitly sets gravitational_covariance_identified,
regulator_removed, global_numerical_error_certified, and entropy_complete
to false. This supports a usable scalar building block, not a cost
estimate or success forecast for constrained gravity.

The R allocation is sensible only if it remains an explicit obligation
inside H. The [existing normal operator](holographic_bulk_interior_normal_results_20261015.md)
is a declared boundary-anchored candidate with a first-order
proper-diffeomorphism cancellation. That corrects the earlier overly
broad suggestion that no candidate exists. It does not construct an
interacting gravitational subregion algebra, fix its center/edge charges,
establish unique composite counterterms, or supply an entropy operator.
Embedding R into H must preserve these questions and their failure gates.

S remains a credible independent research direction under the broader
approved objective. Its incompatibility with the frozen scalar does not
make it scientifically inferior, nor require abandoning a separate
string-model observable. But the completed algebra check alone has
little further decision value if repeatedly rerun. Treat it as a closed,
small method benchmark. Any further S investment should first specify
one nontrivial input or observable to reproduce and what result changes
the allocation, without assuming it must embed the old model.

The comparison is therefore sufficient for one reversible project
allocation, not sustained priority. I have not established novelty,
the absence of a prior solution, or a literature-wide advantage for H.
Those remain separate work before such claims or a larger commitment.

## 4. Amend the next H result to the source-contracted contact/join test

The [completed AdS3 sewing review](holographic_bulk_ads3_sewing_review_20261024.md)
now supplies the concrete discriminator the proposal requested.
Use it rather than reopening already accepted local Cauchy data,
free-scalar composition, or the homogeneous-mode obstruction.

With kappa=8pi G and the canonical half vertex, it establishes, on
compact interior tensor tests,

~~~text
R[T]=D_E T/2,
<E[a],D_E E[b]>=2kappa <a,E[b]>,
E_X E_Y D_E=2kappa E_X delta_sym.
~~~

A bare homogeneous sewing omitting ordering/contact completion fails
that test. That failure is already known. It is neither a new milestone
nor proof that the paper's particular source pair detects the missing
term. A finite diagnostic of the same omission alone would not justify
another resource cycle.

The new question is where this fixed contact and the accompanying
constraint/dressing data occur after the original regular/excess
contour split, and whether the actual selected cap/fold legs satisfy
physical sewing. In the sewing review's notation,

~~~text
deltaM=M_phys-M0,        deltaR=R_phys-R0,
Delta_ker=D_EL-Omega_Sigma(M0,R0),

D_EL-Omega_Sigma(M_phys,R_phys)
 =Delta_ker-Omega_Sigma(deltaM,R0)
           -Omega_Sigma(M0,deltaR)
           -Omega_Sigma(deltaM,deltaR).
~~~

The deliverable is this remainder for the actual fixed-regulator
pure-source placement, with every nonzero term assigned to its
action-derived contact, constraint, dressing, initial/terminal, or
boundary contribution. Terms belonging to E/E or L/L placements must
not be moved into E/L just to cancel the displayed residual. Neither a
generic compact-source witness nor a split-leg crossed topology
substitutes for the selected mean-source contraction.

Before a numerical diagnostic, freeze one candidate quadratic
EH/GHY prescription and its boundary conditions, metric-dependent source,
reference/contact prescription, half-vertex and symplectic conventions,
actual source pair and reflection, finite integration/test domain, and
the comparisons being evaluated. Predeclare the diagnostic norm, numerical
error budget and rejection threshold, with a wrong-normalization or
omitted-join control. A discrepancy not separated from numerical error
is inconclusive. Unknown terms should be named in the ledger, not chosen
by demanding agreement.

Keep the actual surface obligation visible through

~~~text
Omega_r(h,Lie_zeta g)
 =-integral_X chi_zeta(h)
  -integral_r zeta^a <T_ab>^(1) epsilon^b.
~~~

The second term cannot be discarded on the strength of a gravitational
proper-gauge argument. The conformal-boundary completion from the
Euclidean inverse is also distinct from this QES surface charge.
Canonical equality at one initial slice is not a proof of the whole
source-contracted contour or modular identity.

## 5. Corrected allocation, success, and abandonment rules

I recommend the following finite allocation. The time figures are
stopping budgets, not measured feasibility predictions.

| Work | Allocation for this decision cycle |
| --- | --- |
| H with its necessary R operator/charge challenge | One candidate prescription, one contact/join derivation, and one written source-contracted residual or proof; provisional analytic ceiling of eight hours of active research effort |
| Numerical diagnostic | Only after its inputs and discriminating comparison are fixed; at most one small campaign, 32 concurrent workers, ten minutes total computation wall time, and 1 GB of new artifacts, including failed attempts and diagnostic outputs |
| S | Retain the completed algebra/mass benchmark; no repeat calculation or scan in this cycle. A new S derivation requires a fresh specified question and allocation |
| Dense/exterior production | No restart or enlarged run in this cycle. Existing frozen data and the reviewed tail formulas remain available |

The eight-hour analytic ceiling is a proposed policy cap, not evidence
that a physical covariance can be constructed in that time. On reaching
it, save the exact unresolved equality and reassess. Do not automatically
open another candidate, relax assumptions, or convert a numerical
ceiling into permission for unlimited analytic continuation. This
review does not itself execute or schedule that allocation.

**Positive success for the analytic task:** establish the claimed
source-contracted identity in a precisely declared common regulated
smeared domain, with all coefficients fixed by the action and all
relevant faces/contacts included once. If only a finite set of tests is
evaluated, label the result a passed finite diagnostic instead. It
cannot establish the domain-wide identity. In either case, qualification
is only for that step; a later modular volume/surface calculation needs
its own source, domain, error, and feasibility gates.

**Informative negative success:** derive a new analytically nonzero
residual, or evaluate one with an error bound excluding zero, for the
actual selected placement which rejects the declared candidate, or
identifies a specific missing term
with its origin, coefficient, and ledger location fixed independently
of the entropy target. Record which hypothesis fails and the smallest
faithful extension that could test it. A symbol named “unknown contact,”
an unassigned residual, or another proof that a known partial metric
is incomplete is an unresolved outcome, not that success.

**Abandonment within this allocation:** reject the candidate if it fails
the action-fixed contact/bracket/constraint normalization, changes the
frozen preparation to obtain agreement, counts a boundary/contact twice,
or leaves a nonzero selected-placement residual with no permitted
action-derived completion. If the analytic cap expires before the
kernel/domain or residual is specified, stop this construction and
reassess the H/S/R allocation; do not launch numerics to compensate.
A failed implementation control remains failed and is not repaired by
loosening its threshold. A conceptual repair is a new proposal outside
this cycle.

These rules abandon a candidate or an allocation, not holography,
all string constructions, or the full research ambition. If an
obstruction defeats a necessary premise of the old full goal, preserve
that obstruction and test an explicitly versioned smallest alternative.
Do not quietly substitute a different state, mass, entropy observable,
or partial comparison and call the old goal completed.

One numerical stop rule in the proposal needs correction. “Error below
the other uncontrolled contributions” is not operational when those
contributions have no established magnitude. Freeze exterior refinement
until it serves a specified discriminating observable and tolerance.
If resumed later, bound the relevant numerical errors against that
tolerance and keep unknown physical terms separate; do not treat an
unknown term as a known error floor. The
[monopole review](holographic_bulk_mean_monopole_review_20261024.md)
proves exact-source tail inequalities, not the retained-field error or
an integrated certificate, and coefficient error has its own slower
tail. That analytic progress cannot supply the missing physical ledger.

## 6. Final decision and provenance

Accept a single bounded H-plus-R test because it targets a live,
falsifiable prerequisite of the old full reconstruction with qualified
inputs already available. Adopt the more specific contact/join residual,
analytic ceiling, and success/stop rules above. Accept S as a qualified
reduced-algebra benchmark, while leaving its independent future value
open. No all-string no-go, unconditional n=21 uniqueness, mass match,
complete state dictionary, full entropy reconstruction, or literature-wide
research ranking follows.

The preserved full-goal conditions are the success criteria for the
eventual reconstruction, not milestones silently discharged by this
allocation. Sustained computation requires a fresh decision informed by
the new result and the still-open matter, renormalization, gravitational
entropy, actual volume AND surface, and unfitted-comparison obligations.

Key input identities:

~~~text
docs/quantum_gravity_resource_proposal_20261024.md
SHA256 071e217d4c41fc2fde4700b03eff012fb02eb726ff8a242349c380ddc5980b59

docs/quantum_gravity_string_benchmark_20261024.md
SHA256 6b828c3fc68728965f03cfdb1ffbc42123c3617bfdad62ed97ff7698c6c7c630

scripts/quantum_gravity_string_benchmark.py
SHA256 4174cefba5d93f9c72a399b65d417e9e3923ae99e5599b4e62bdf2a58db629f5

data/derived/quantum-gravity-string-benchmark-20261024/report.json
SHA256 2313e93dc5d753631c18b7035160e2ddfc45902bba14e942dfc6226d8df667eb

data/raw/quantum-gravity-strategy-string-20261024/2602.11254v2.html
SHA256 e147e14517e318d728daa3474678c97b0acbe8fd194cbaf9be2ed753f4fcea92

docs/holographic_bulk_ads3_sewing_review_20261024.md
SHA256 9008f2fb617af76e99f80e384393e7c0deb9355e98b749fff2869d777c310a44
~~~
