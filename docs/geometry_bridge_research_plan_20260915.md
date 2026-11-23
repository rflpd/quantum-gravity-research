# Geometry Bridge: An Einstein-Inspired Research Plan

Date: 2026-09-15. Updated: 2026-09-17.
Status: APPROVED; BOUNDED MILESTONES FOR STEPS 1-5 COMPLETE.

New planning proposal, not yet executed:
[discovery-focused strategy](quantum_gravity_discovery_plan_20260917.md).
It adds a novelty gate, contrasting research direction and stop/pivot rules;
the historical scope and completion status of this programme remain unchanged.

Latest execution: [step 5's nonuniqueness audit](geometry_bridge_nonuniqueness_20260917.md)
and [source ledger](geometry_bridge_nonuniqueness_sources_20260917.md) are complete.
The explicit AdS5 Einstein/GB comparison holds geometry and c fixed while a
differs; its stronger second-order, UV-completion and astronomical claims are
not established. All 118 main tests pass. Steps 6-10 remain open; necessary
energy-flux screens do not complete the Lorentzian causality step, and the toy
entropy discriminator does not complete the physical prediction/uncertainty step.

Previous execution: [step 4's first-law audit](geometry_bridge_first_law_20260915.md)
and [source ledger](geometry_bridge_first_law_sources_20260915.md) are complete.
The general theorem is source-audited; our independent numerical checks cover
finite quantum states and a restricted static AdS3 metric family, not a general
proof of all gravitational dynamics. Step 5 was subsequently executed as above.

Execution update: the [first milestone](geometry_bridge_milestone_20260915.md)
contains the dictionary, source/assumption ledger and analytic/numerical
single-interval benchmark. All 48 numerical cases and 87 main tests pass.
This reproduces a known conditional result; no new theory is established.
That first batch did not execute steps 4-10; the subsequent step-4 audit is linked
above. The proposal below is retained with its original
scope and dependencies, not retrospectively marked as fully completed.

The user asks how Einstein might approach the relationship between the
geometries with internet access and LLM assistance, then asks which shapes
occur in both. We cannot know his counterfactual choices. This is our proposed
principles-led programme, not a historical attribution or promised discovery.
The original request asked for the next ten steps; a subsequent "approved"
authorized the bounded first batch. Completion is recorded only where there
are actual artifacts and checks.

## Central Question

Which explicitly specified quantum structures determine classical geometric
observables and their dynamics, and what additional information is necessary?

Compare states with states: a spacetime event is not a quantum state. GR also
has a space of admissible field configurations and momenta, or a covariant
space of solutions. Its constraints, boundary conditions and gauge
redundancies must be handled before comparing its dynamical structure with
quantum-state space. Shared symplectic structure is a useful starting point,
not a unique prescription for quantizing gravity.
[Harlow and Wu](https://arxiv.org/abs/1906.08616v4);
[Ashtekar and Schilling](https://arxiv.org/abs/gr-qc/9706069).

## Ten Steps

1. **Define the objects and the question.** Produce a dictionary of spacetime
   events, gravitational states, quantum states, observables, time and gauge
   equivalence. Label quantization and emergence as distinct possible maps.
   Deliverable: precise domain, codomain and physical meaning for each map.
2. **Build an assumption ledger from primary papers.** Trace derivations,
   counterexamples and recent extensions. Record what is assumed, derived,
   simulated and measured separately, including boundary conditions and
   perturbative order. A paper count or LLM consensus is not verification.
3. **Reproduce a small known geometric correspondence.** Use the vacuum
   AdS3/CFT2 interval-entropy and bulk-geodesic relation as the proposed first
   benchmark. Derive both sides analytically and independently check the bulk
   length numerically. Fix cutoff conventions and distinguish exact regulated
   answers from asymptotic expressions. This is a known toy correspondence,
   not a model of our astronomical targets.
4. **Move from shape to dynamics.** Reconstruct the assumptions and steps by
   which the entanglement first law gives linearized gravitational equations
   in a specified holographic setting. Explicitly identify where the bulk
   background and entropy functional enter; do not claim full nonlinear GR
   or a unique microscopic theory was obtained from geometry alone.
5. **Attack uniqueness.** Seek distinct dynamics or geometries compatible with
   the chosen information. Test which extra observations, symmetries or
   boundary anchors remove the ambiguity. Keep gauge-equivalent descriptions
   separate from physically distinct counterexamples.
6. **Test time and causality.** Distinguish reconstruction of a spatial slice
   from reconstruction of Lorentzian spacetime. Audit what time-dependent
   correlators or other data are needed. Do not equate a positive state-space
   metric directly to a Lorentzian metric, or confuse generalized non-Hermitian
   spacetime density matrices with ordinary positive density operators.
7. **Choose one controlled extension, only after the benchmark.** Identify one
   justified change of assumption with a calculable consequence and a baseline
   limit. Check dimensions, stability, conservation and validity. No extra fitted
   theory family is admitted automatically; the existing ceiling still applies.
8. **Derive a distinguishing observable before testing data.** Compute parameter
   dependence, nuisance degeneracies and theoretical uncertainty. Require that
   the effect is not simply a relabelling of mass, spin or calibration. Stop if
   no available observation could distinguish it within its valid regime.
9. **Use published measurement products for a bounded reach audit.** Continue
   the existing published-results-first proposal where it is actually relevant.
   Do not assume GW250114 or Mercury measure the abstract quantities in a
   holographic construction. Specify a physical parameter mapping before any
   joint constraint or alternative-theory fit.
10. **Validate or reject.** For a viable measurable prediction, preregister the
    test, use independent evidence under the frozen selection rules, and
    compare ordinary-physics and systematic explanations. Archive failures,
    excluded regions and unresolved ambiguity along with any surviving result.

## First Deliverable And Exit Criterion

The first executable artifact is a small analytic/numerical reproduction
of the AdS3 vacuum interval benchmark, with equations, source versions, cutoff
tests and an explicit list of what cannot be inferred from it. Agreement would
validate that calculation, not discover quantum gravity. The original planning
turn did not create code or a run; the subsequent approved batch did, as linked
above. Only steps 1-3 were scoped for that first execution batch; later steps
depend on what it shows. The first batch contains the state-space dictionary, source/assumption
ledger, benchmark equations, independently checked calculation and a limitations
report. It does not require new astronomical observations or a sampler run.

The elementary sphere and symplectic comparisons are recorded in the companion
[structural note](physics_bridge_structural_map_20260915.md).

## How To Use Internet Access And LLMs

Use separate roles for source discovery, derivation, adversarial counterexample
search and independent verification. Store equations, assumptions and rejected
ideas in a shared ledger. Verify algebra with symbolic tools and numerical
controls where possible; use proof assistants only for suitably formalized
subclaims. Agreement between LLMs is not an independent physical experiment and
can reflect correlated mistakes. No multi-agent system was launched here.

Parallelize independent source audits or numerical checks after fixing scope,
with existing CPU, download and storage limits. More threads do not replace
identifiability or turn a restricted correspondence into a theory of everything.

## Sources And Reading Queue

- [Ryu and Takayanagi, 2006](https://arxiv.org/abs/hep-th/0603001): benchmark
  entropy/area correspondence in a holographic setting.
- [Faulkner et al., 2014](https://arxiv.org/abs/1312.7856): first-law constraints
  around a CFT vacuum imply linearized bulk equations under the stated
  holographic assumptions; changing the entropy functional can change the
  associated gravitational theory.
- [Fan, La Nave and Phillips, 2021](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.104.126018):
  second-order Lovelock nonuniqueness is an adversarial reading. The pinned
  2020 v2 assumption/normalization audit is now recorded in step 5; the full
  derivation has not been reproduced here.
- [Feng, Chen and Wu, August 17, 2026](https://arxiv.org/abs/2608.16517v1):
  recent metric-reconstruction preprint whose abstract explicitly identifies
  prescription, branch and geometric-anchor dependencies and incomplete
  determination by a single strip observable. Abstract checked; methods and
  numerical claims not independently audited.
- [Wang and Guo, September 10, 2026](https://arxiv.org/abs/2609.10967v1):
  recent timelike-entanglement lattice preprint, involving generally
  non-Hermitian spacetime density matrices. Abstract checked; no replication
  or observational confirmation is claimed.

All existing model, sampler, holdout and resource gates remain in force. The
approved first batch acquired four bounded primary-source PDFs, and the step-4
batch acquired two. Step 5 acquired four more small, versioned PDFs. None of
these batches authorized astronomical downloads, theory fits or
additional experimental scope. Broad perspectives on fundamental or emergent
geometry are not model selections; later comparisons require explicit dynamics
and discriminating observables.
