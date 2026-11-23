# Dirac-Inspired Next Steps

Date: 2026-09-18. Status: **PROPOSED; NOT APPROVED OR EXECUTED**.
Responds to "PLAN THE NEXT STEPS" and the subsequent question about Dirac.
The [completed batch](theory_discovery_batch1_results_20260918.md) stays stopped
as a discovery claim. This proposal does not authorize another research run.

## What We Can Learn From Dirac

Dirac's 1928 electron equation reconciled quantum dynamics with special
relativity for a spin-1/2 particle. His explicit anti-electron proposal in
1931 specified the electron's mass and opposite charge; it was not just an
unspecified extra object. His Hamiltonian work on constrained systems is
directly relevant to gravity and quantization. These are separate lessons:

1. State the physical and mathematical requirements precisely.
2. Derive consequences from an explicit dynamical structure.
3. Retain surprising consequences when they survive consistency checks.
4. Give predictions definite properties which another calculation or
   measurement can challenge.

This is methodological inspiration, not a claim that Dirac supplied a recipe
guaranteed to solve quantum gravity. His electron equation reconciles quantum
mechanics with SPECIAL relativity, not a dynamical quantum spacetime.
Writing it on a curved classical background does not complete the latter.
Classical constraint closure likewise does not prove anomaly-free quantum
constraints, unitarity, or uniqueness. We will not start a generic canonical
quantization programme or treat algebraic elegance as empirical evidence.

Historical primary sources:
[1928 electron paper](https://doi.org/10.1098/rspa.1928.0023),
[1931 paper, pp. 60-62](https://wucj.lab.westlake.edu.cn/teach/CNYang/Lec7_dirac1931.pdf),
[1958 gravitational Hamiltonian paper](https://doi.org/10.1098/rspa.1958.0142),
[1959 coordinate/constraint paper](https://journals.aps.org/pr/abstract/10.1103/PhysRev.114.924).
The 1928 and 1958 DOI pages were unavailable during browsing; their bibliographic
records, the 1928 abstract and the 1959 abstract were available. The 1931
primary scan was inspected. No claim of a new full audit of Dirac's papers.

## Selected Question

**Does the published QNM lifetime condition remain satisfied when the
quantum-matter matching is changed from a massive charged Dirac field to a
massive minimally coupled charged scalar, in the same controlled charged
black-hole setting? If so, what protects it; if not, does a resolvable,
in-domain counterexample survive?**

The distinction from the stopped work is concrete: coefficients would be
calculated from specified quantum matter, not bounded using an unspecified
UV scale or independently assigned to modes. We would examine a physical
gravitational/electromagnetic system, not the generic damped-oscillator control.
The answer is NOT asserted to be unknown. Prior work may already settle it.

Use a nonrotating, asymptotically flat, electrically charged background as
a tractable theoretical laboratory. The modes must be the coupled
gravito-electromagnetic perturbations, not a test scalar or test Dirac wave.
The matter scalar is a field IN THE LOOP, not a substitute for gravitational
perturbations. No assertion that astrophysical merger remnants have the
charge needed here, or that existing ringdown data can measure the effect.

Boyce-Santos already tested an electron-induced correction in this setting.
That is a known benchmark, not our prospective discovery. Their published
Sec. 4.3 defines the relevant dimensionless lifetime response. The proposal
must establish a substantive difference from that work and from nonlinear-
electrodynamics spectra before proceeding.
[Published article](https://doi.org/10.1007/JHEP12(2025)017),
[arXiv 2506.10074v1](https://arxiv.org/abs/2506.10074v1).

## Seven Steps

### 1. Freeze The Claim And Its Nearest Prior Result

Reuse the requirements ledger and Melville source already local. Compare the
published Boyce-Santos calculation, scalar/spinor one-loop matching, and
Nomura-Yoshida's coupled charged-hole perturbations. Search their relevant
follow-ups. Write exactly what is covered and what a new calculation would add.

**Output:** one claim/assumption card. **Stop:** the proposed comparison or
sign restriction is already established, only notation differs, or the new
target cannot be specified without starting another broad survey.

### 2. Fix Two Physical Matter Models And One Convention Set

Use the same Einstein-Maxwell gravitational baseline with, separately:

- A massive, vectorlike charged Dirac field; the electron-matched result is
  the known control.
- A massive charged complex scalar with minimal curvature coupling specified
  at a stated matching scale. Track required counterterms and running rather
  than assuming the coupling stays zero at every scale.

Write the covariant actions and match the coefficients in one operator basis,
including relevant curvature-photon operators and field-redefinition-induced
terms. State the renormalization convention and which purely gravitational
coefficients remain independent. Use published loop matching first; do not
rederive a whole one-loop effective action without a demonstrated need.

These are calculable matter contributions inside gravitational EFT. Neither
QED plus GR nor scalar QED plus GR supplies a complete UV theory of gravity.
Unknown gravitational counterterms cannot silently be set to zero and the
result advertised as a universal constraint on all quantum gravity.

**Output:** two explicit matched coefficient vectors, with units and source
equations, or a precise missing-input statement. Arbitrary Wilson coefficients
are not a substitute for these models. This is theoretical comparison, not
authorization for a third observationally fitted family.

### 3. Produce A Worked Lifetime Calculation On Paper

Adopt the published response convention and identify the quantities held fixed
when the correction is taken: mass, physical charge, surface gravity, units,
mode labels and boundary conditions. Translate fixed-temperature versus
fixed-mass derivatives explicitly if necessary; do not compare different
backgrounds under the same name.

For time dependence exp(-i omega t), use the standard amplitude decay time:

```text
tau = -1 / Im(omega),   Im(omega) < 0
delta tau = Im(delta omega) / [Im(omega_0)]^2 + higher-order terms
rho = |Re(omega_0)| delta tau.
```

At the declared leading order the matched EFT response has the form
`delta omega = sum_i d_i K_i`. First check the known Dirac-field benchmark,
then substitute the scalar coefficient vector in the SAME expression. Derive
one explicit comparison, sign condition or conditional inequality, with its
domain. A statement that the calculation "should be possible" is not enough.

**Output:** a worked expression and the assumptions necessary to determine
its sign/size, or an explicit failure at the matching/response step. A positive
delta tau alone does not violate the conjecture: its finite-resolvability
criterion must be used, not replaced by strict lifetime monotonicity.

### 4. Establish A Controlled Domain Before Scanning

Audit heavy-mass, curvature, local field-strength, derivative and loop
expansions together, including background backreaction and neglected terms.
Account for pair production/discharge if an electric background cannot be
treated as stationary. Treat near-extremal and decoupling limits carefully;
an apparent enhancement may coincide with loss of the expansion.

Freeze a small mode/charge domain only after checking the source conventions
and available response functions. First candidate modes are l=2, n=0 in the
physical parity/branch sectors; no arbitrary-high-overtone limit or uncontrolled
extremal limit. Require a justified margin over all errors for a counterexample.

**Output:** admissible region plus error treatment, or no controlled region.
Classical constraints/identities and gauge-independent quantities must remain
consistent to the retained order. Passing them is necessary, not quantization.

### 5. Test The Actual Conjecture, Not An Easier Substitute

Seek either a restriction valid throughout the specified domain or one
resolved violation inside it. Distinguish analytical proof from a finite grid.
Treat the conjecture's order-one resolvability ambiguity as a limitation, not
as a precision threshold chosen after seeing a result.

Only if the paper calculation warrants it, specify a bounded numerical job
with a trusted existing solver, known-answer controls, independent formulation,
convergence/error criteria and an aggregate runtime/output limit. A failure
outside the domain, scalar test-field effect or gauge artifact does not count.

### 6. Challenge Independence And Novelty Again

Check coefficient conventions, mode identity and the comparison background
using a second derivation or independent numerical formulation. Compare with
the nearest publications, including any counterexample literature. Prepare a
short expert-review packet; do not contact anyone or pay for services without
separate authorization. Agreement among LLM passes is not expert validation.

### 7. State What This Would Mean For A Deeper Theory

A valid counterexample would restrict the QNM conjecture's scope, not show
that nature violates causality or that GR has been experimentally broken.
A new conditional proof could narrow viable low-energy behavior, but would
not select a unique microscopic theory. A reproduction or absent controlled
region is a stop result, not a discovery. Only a genuinely new, independently
checked result merits a subsequent observable/measurement-reach proposal.

## First Batch For Approval

Proposed scope: **steps 1-3 only**, with the novelty gate evaluated before
extending the calculation. A failure closes the batch; it does not authorize
an automatic switch to magnetic holes, rotation, strings or another matter model.

- Reuse the completed requirements and local causality sources.
- At most four new primary full texts, at most 20 MB retained sources including
  receipts. Freeze exact versions, allocations and recovery URLs before fetching.
- Main leads: published Boyce-Santos, Bastianelli-Davila-Schubert 0812.4849,
  Nomura-Yoshida 2111.06273, plus at most one directly necessary matching or
  equivalent-result source. The journal Boyce-Santos revision is not assumed
  identical to arXiv v1. Reading Dirac for context is not a new science batch.
- Paper-level derivation only: no science computation, author-code execution,
  package installation, new observations, fits, MCMC, holdouts or numerical scan.
- Deliver a precise novelty decision, coefficient/convention map and worked
  lifetime comparison or exact missing input. No repeated open-ended reading.
- If the comparison requires unavailable master equations or a substantial
  fresh perturbation derivation, document that cost; do not silently start it.

Later computation requires its own bounded specification. Up to 32 logical
CPUs can serve independent cases after throughput checks at 8/16/32 workers;
cap inner BLAS threads and keep downloads conservative. Algebra is not made
more useful by occupying all CPUs. Existing limits remain: 100 GiB free disk
reserve, 10 GiB cumulative added data, at most four simultaneous HTTP transfers
in total and two per host, no automatic deletion, paid services or outreach. The two-family
empirical cap and holdout register are unchanged.

## Planning Sources And Alternative Routes

Checked online 2026-09-18; no new source bytes retained in the workspace.
This planning pass is not a completed coefficient audit, derivation or
research execution. Cumulative counted acquisition remains 2,163,250,347 bytes.

- [Bastianelli et al., 0812.4849](https://arxiv.org/abs/0812.4849): primary
  abstract confirms scalar/spinor matching in Einstein-Maxwell backgrounds.
  Exact coefficients, truncation and versions require the proposed audit.
- [Nomura-Yoshida, 2111.06273](https://arxiv.org/abs/2111.06273): coupled
  gravitational/electromagnetic spectra in nonlinear electrodynamics already
  exist. Do not claim an Euler-Heisenberg mode shift itself as new.
- [Boyce-Santos published PDF](https://api.repository.cam.ac.uk/server/api/core/bitstreams/56f7a570-d5b1-4668-ac29-249f0c5f83f4/content):
  inspected contents, Sec. 4.3 and conclusion for planning; full matching not
  rechecked. Both scalar-derived and vector-derived gravito-electromagnetic
  sectors are present. These names do not mean test scalar/vector fields.
- [Van der Steen et al., 2604.11755v3](https://arxiv.org/abs/2604.11755v3),
  revised 2026-09-09: recent high-spin result is explicitly for SCALAR
  perturbations. It cannot repair the tensor-mode table limitation.
- [McManus et al., 1906.05155](https://arxiv.org/abs/1906.05155): quadratic
  perturbative frequency corrections/coupled equations are already studied;
  a generic second-order recipe is not automatically a new result.
- [Thiemann, 2207.08302](https://arxiv.org/abs/2207.08302): a restricted
  U(1)^3 model provides an example of constraint-algebra work; its claimed
  quantization is not the solution of full Lorentzian GR. No such branch starts.

Magnetic/dyonic black-hole and canonical-constraint approaches were considered
as planning alternatives, not selected. Neither the existence of such prior
work nor an unsuccessful search proves the selected question is novel.

## Restart Instructions

Read the last completed batch before this proposal. Do not overwrite its
frozen manifest/contract or amend the parent protocol. This document replaces
the next-action recommendation only, not the historical result or approvals.
No jobs were launched. The last completed main software suite is 164 tests;
it has not been rerun for this docs-only plan and is not evidence for new physics.
