# First comparison of three quantum-gravity research directions

## Latest bounded allocation checkpoint

The [adopted decision](quantum_gravity_resource_decision_20261024.md), following
[internal challenge](quantum_gravity_resource_review_20261024.md), now records
a finite H-plus-R investment in the physical metric/source sewing residual.
No dense/exterior production is authorized by that allocation. A specified
[string benchmark](quantum_gravity_string_benchmark_20261024.md) has six exact
reduced checks; its listed scalar superprimaries do not match the frozen
real scalar, and no all-string exclusion follows. The existing anchored
normal-operator construction supplies an R candidate, with full subregion
algebra and edge charges still open. The broader literature/novelty review
and ultimate programme choice remain unfinished; older pending-allocation
statements below are historical. The old full app goal remains active and
incomplete, with no change to its completion criteria.

Date: 2026-10-24. Status: initial evidence map and proposed tests, not a
completed literature review, novelty assessment or selection of a winner.
Parent plan: [approved reassessment](quantum_gravity_strategy_reassessment_20261024.md).

These are overlapping research programmes with different immediate questions.
They are not three mutually exclusive theories of nature. The judgments below
are our project-planning inferences, not a consensus ranking of physics.

## H: Holography and the dictionary between quantum states

**Question.** Can the particular Euclidean double-trace preparation used in
our saved calculation represent the same local state perturbation as the
one-particle/vacuum affine mixture whose entropy coefficient is the target?

**Established starting point.** In appropriate holographic settings,
boundary and bulk relative entropy are related at leading gravitational
order. This supplies a controlled bridge between quantum information and
geometry, with specified state and approximation assumptions.
[Jafferis, Lewkowycz, Maldacena and Suh](https://arxiv.org/abs/1512.06431).
The broader entanglement/geometry connection is established research, not an
original hypothesis of this project.
[Van Raamsdonk](https://arxiv.org/abs/1005.3035).

**Our obstacle.** The
[finite-regulator tangent identity](holographic_bulk_state_argument_20261001.md)
does not construct the required physical source. The
[source analysis](holographic_bulk_source_argument_20261001.md) constrains
global pair amplitudes, while explicitly leaving reduced-state matching
unsettled. Global parity or energy differences alone do not settle that
local question.

**Test now executed in a scoped pilot.** At G=0 take three real, smooth,
compactly supported spatial smearings of the free bulk scalar inside a
single common region. Define the first derivative of their symmetrized
two-point matrix along each state path. For a normalized one-particle state
with wavepacket overlaps u_i, the affine-mixture derivative is expected to be

```text
delta C_ij = 2 Re(u_i conjugate(u_j)),
rank(delta C) <= 2.
```

For the fixed positive local Euclidean source, Wick contractions give
-2sqrt(2) times a Gram matrix when its integral covers the ket support only:

```text
G_ij = integral J(b) K_i(b) K_j(b) db,
```

where K_i is the real Euclidean bulk-boundary kernel smeared with the i-th
test function. The analytic pilot establishes rank three for some admissible
smearings, so no nonzero overall source rescaling can match the tangents in
that region. The normalization, reflection factors and bounded local
observable argument received a separate model review. This tests a
necessary condition on state equality, not whether
two distinct tangents can accidentally yield the same scalar entropy value.

The full assumptions and evidence are recorded in the
[pilot results](holographic_local_state_rank_results_20261024.md).
The continuum argument uses the same local free bulk matter algebra and
smooth interior smearings; a boundary inference is conditional on that
leading algebra identification. Keep ideal continuum kernels separate from
the saved heat/cap/radial regulator. The original numerical strict-positive
weight gate failed on underflow and remains failed; its separate diagnosis
and finite-data rank certificates are retained alongside the argument.
An obstruction for this fixed positive source does not exclude arbitrary
signed or bilocal sources, other purifications, or holography itself.
It also supplies no order-G dressing or reference-state correction.

**Follow-up completed.** The
[bilocal alternative pilot](holographic_bilocal_state_results_20261024.md)
now adds a separately challenged obstruction for exact matching by smooth
compact pure quadratic sources with both legs separated from the preparation
slice, including complex and sign-changing bilocal kernels. The decisive
test includes momentum and equality over an open bulk region. Approximate
matching, mixed preparations and general purifications remain distinct
possibilities. A finite Schmidt construction matches a full oscillator
subsystem tangent, without providing that continuum source map.

**Decision value.** It rejects an unjustified transfer of the existing
calculation into a different state family. Its validity has received an
internal mathematical challenge; novelty remains unassessed and it might
specialize a standard observation. It should not automatically keep the old project
dominant just because we have already invested in it.

## S: A specified string-theory model and its controlled limit

**Question.** Which explicit string background, spectrum and observable can
support the quantum-gravity question we want to calculate, and does our
existing scalar model occur in a controlled sector of that construction?

**Established starting point.** AdS/CFT was formulated for specified
superconformal theories and string/M-theory backgrounds; it is not a blanket
embedding theorem for every scalar-gravity action.
[Maldacena](https://arxiv.org/abs/hep-th/9711200).
An explicit tractable family is string theory on AdS3 x S3 x T4 with NS flux;
work on its orbifolds compares a worldsheet spectrum with its dual symmetric
orbifold description.
[Gaberdiel, Guo and Mathur](https://doi.org/10.1007/JHEP04(2024)057).
This is a theoretical construction, not an empirical identification of our
universe with that background.

**Our obstacle.** We have not supplied a parent string model, spectrum,
interaction dictionary or justified truncation for the fixed isolated
minimally coupled real scalar. Matching its mass alone would not establish
the interactions or the entropy ledger.

**Proposed first test.** Choose one published background and write a
compatibility table: spacetime dimension, scalar mode, quantization,
symmetries, interaction terms, retained fields and control parameters.
For the current AdS3 target the standard mass/dimension relation gives

```text
m^2 L^2 = Delta(Delta - 2),
Delta = 3/2  ->  m^2 L^2 = -3/4.
```

Reproduce that relation from the chosen mode equation, then test whether
setting the discarded fields to zero satisfies their equations when the
retained scalar is excited. If it does not, the proposed truncation fails.
A successful classical truncation would still not prove that omitted fields
make no quantum-loop contribution. Do not borrow pure-gravity or different
species-count coefficients without checking them.

If the old model is incompatible, record that result and identify an actual
observable in the specified string model that can be independently
reproduced. A change of model must be explicit and versioned; it must not
silently change the old frozen comparison. Nothing here requires staying
with the old scalar if a better justified model serves the approved goal.

**Decision value.** Directly addresses the user's string-theory interest and
the missing ultraviolet context. Higher setup cost and no established
compatibility yet. This route needs a real model choice before large scans
or numerical work. The solvable tensionless point must not be confused with
a weakly curved, isolated low-energy Einstein-scalar approximation.

**Current literature lead checked October24.** Aprile, Paul and Santagata,
[*Quantum Gravity on AdS3 x S3 from CFT: Bootstrapping n=21*, v2](https://arxiv.org/abs/2602.11254v2),
published August3,2026 and revised on arXiv August17, reports a one-loop
correlator consistency condition selecting21 tensor multiplets, matching
IIB compactification on K3. The abstract and journal record were inspected;
the derivation has not yet been independently reproduced here. This is a
concrete candidate benchmark for the string/consistency route. Its full
supersymmetric field content and K3 compactification must not be identified
with our single-real-scalar model or the T4 tensionless example. Next read
the assumptions behind the claimed strong bootstrap condition and reproduce
one determining equation before assigning it greater project priority.

## R: Relational observables and gravitational subsystems

**Question.** What exactly counts as the quantum subsystem whose entropy
we compare when positions and region boundaries must be defined within a
diffeomorphism-invariant theory?

**Established starting point.** Gauge invariance complicates localization
and the definition of subsystems. An explicit approach extends the phase
space with boundary data and studies surface symmetries.
[Donnelly and Freidel](https://arxiv.org/abs/1601.04744).
Gravitational localization also requires care with the constraints and
dressing of observables.
[Donnelly and Giddings](https://doi.org/10.1103/PhysRevD.96.086013).
These are concrete mathematical versions of a relationships-first approach;
neither establishes that entanglement alone uniquely specifies all physics.

**Our obstacle.** The order-G state dictionary presupposes an identification
of regulated algebras as G varies. The current matter-only finite-matrix
construction does not establish that gravitational identification.

**Proposed first test.** Select one perturbative background, boundary anchor
and dressing convention. Construct a dressed scalar observable and check
its variation under infinitesimal diffeomorphisms preserving the stated
boundary conditions. Compare the resulting algebra and any boundary charges
with the assumed subsystem. Failure of gauge invariance, uncontrolled boundary
terms or an unexplained change of algebra disqualifies the proposed entropy
comparison in that formulation.

**Decision value.** Foundationally relevant and directly connected to an
existing missing assumption. Potentially expensive analytic setup, and much
of the basic construction is already known. First reproduce a small published
example; do not label that reproduction a new solution to quantum gravity.

## Provisional allocation and remaining evidence

| Direction | First useful result | Current project readiness | Main reason it might fail |
| --- | --- | --- | --- |
| H | Exact matching obstruction extended to compact/gapped pure bilocal sources under stated G=0 assumptions | Two analytic pilots and model reviews complete; finite Schmidt alternative controlled | Mixed-source construction, approximate matching and originality remain unproved |
| S | Explicit model dictionary and justified retained sector or documented mismatch | No selected embedding yet | Required modes/couplings/control are absent in the proposed model |
| R | Gauge-invariant subsystem construction in a specified perturbative setting | Clear missing assumption; construction not supplied | Dressing/algebra/boundary treatment changes the claimed comparison |

H's feasibility tests have now closed the exact compact/gapped pure-source
identification branch within the stated assumptions. Complete S's explicit
model literature map and investigate a mixed preparation or controlled
approximation before allocating sustained computation. This is not yet a decision
to resume the old dense production, and it is not a ranking of the chance
that string theory or another programme describes nature. R supplies a
necessary challenge before any later interacting entropy claim.

Next: inspect the relevant full-paper equations for S and R; search for
prior solutions and counterexamples; derive the normalized mixed-preparation
state and changed diagram ledger without fitting entropy targets; then write
the programme resource decision required by the parent plan. Only the H
pilots have received separate model reviews.
These three route briefs have not received an independent programme-wide
assessment, and no final selection is implied by completing that pilot.
