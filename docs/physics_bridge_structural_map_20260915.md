# The Shapes On Both Sides Of The Physics Bridge

Date: 2026-09-15. Status: conceptual comparison and proposed research criteria.
No new derivation, numerical experiment, observational fit or discovery.

The user suggested considering both sides of the proposed bridge and their
shapes. Here the sides mean general relativity and quantum theory. Distinguish
physical spacetime geometry, quantum-state geometry, and the geometry of
observational constraints. Similar pictures do not establish equivalent physics.

## 1. Spacetime Geometry

In the metric formulation of classical GR, an event is a point in a
four-dimensional spacetime. The Lorentzian metric `g_mu_nu` determines proper
times, spatial distances with an appropriate observer/slice choice, and light
cones. Its dynamics are coupled to matter and energy through Einstein's
equations. Curvature need not mean bending into an external physical dimension.
Coordinates label events; different coordinate descriptions need not represent
different physical geometries.

The classical field equations are nonlinear. Linear perturbation equations
used for gravitational waves and ringdown are approximations about a specified
background, not evidence that full GR is linear.

Source: [Carroll, Lecture Notes on General Relativity](https://arxiv.org/abs/gr-qc/9712019).

## 2. Quantum-State Geometry

A pure quantum state is a ray in complex Hilbert space: an overall phase does
not distinguish physical states. The projective state space has a metric and
symplectic structure. These describe distinguishability and Hamiltonian
evolution, not spatial distances and light cones. Mixed states require density
operators, not just points in the pure-state manifold. Entanglement also
requires a specified subsystem or observable-algebra structure.

Source: [Ashtekar and Schilling, Geometrical Formulation of Quantum Mechanics](https://arxiv.org/abs/gr-qc/9706069).

Important mismatches to preserve in any proposed dictionary:

- A spacetime point labels an event; a point of quantum-state space describes
  a possible state of a whole chosen system. They are not interchangeable.
- Ordinary closed-system quantum evolution is linear in state vectors and
  unitary; measurement probabilities are not deterministic classical histories.
- In ordinary Hamiltonian quantum mechanics time is an external evolution
  parameter. GR instead makes clock readings and causal structure depend on
  the dynamical geometry. Relational-time approaches need explicit treatment;
  this comparison is not a claim that quantum theory only works in flat space.
- "Smooth GR versus discrete quantum mechanics" is not a sufficient account
  of the problem: quantum state spaces can be continuous, and discrete energy
  levels do not establish that physical space is a lattice.

## 3. Shapes Of Observational Constraints

Measurements restrict regions of parameter space, often with curved
degeneracies. Complementary measurements can constrain different directions.
These statistical shapes depend on the model, priors, covariance, calibration
and selection. A narrow region does not establish the model that generated it.

For this project, released joint ringdown samples may reveal such degeneracies
after the proposed product audit. They do not directly measure the geometry of
quantum states or establish that spacetime is quantized. Similar oscillation
equations or frequency patterns do not by themselves establish a quantum origin
for a classical ringdown. Preserve the earlier distinction between light
spectra, time variation, and gravitational-wave strain.

## Existing Connections To Study

1. **Low-energy quantum gravity:** effective field theory provides a controlled
   way to combine quantum calculations with GR within its validity regime.
   The bridge is therefore not wholly absent; its ultraviolet completion and
   wider applicability remain open questions. This does not demonstrate that
   tiny quantum corrections are measurable in our current observations.
   [Donoghue, Quantum General Relativity and Effective Field Theory](https://arxiv.org/abs/2211.09902v2).
2. **Geometry and entanglement:** holographic examples relate entanglement to
   connectivity of a dual spacetime. They motivate asking how spacetime might
   emerge from quantum structure, but do not establish a universal mapping for
   arbitrary states or an experimentally confirmed description of our universe.
   [Van Raamsdonk, Building up spacetime with quantum entanglement](https://arxiv.org/abs/1005.3035v2).
   This is a 2010 work; its 2025 revision adds a missing reference, not a new
   observational discovery.
3. **Horizon thermodynamics:** Jacobson derives Einstein's equation using
   assumed entropy-area proportionality and local horizon thermodynamics.
   Those assumptions carry physical content; this is not an assumption-free
   derivation of microscopic quantum gravity.
   [Jacobson, Thermodynamics of Spacetime](https://arxiv.org/abs/gr-qc/9504004).

## Proposed Research Filter

Before fitting a proposed bridge, document:

1. The objects on each side, observables, symmetries and redundant descriptions.
2. The actual mathematical correspondence: quantization, duality or a
   coarse-grained/emergent limit. Do not substitute an arbitrary weighted
   average of unlike equations.
3. Which assumptions make that correspondence valid, including time,
   causality, probability conservation and the treatment of subsystems.
4. Recovery of tested classical and quantum predictions in their applicable
   regimes, with explicit approximation parameters and uncertainty estimates.
5. A measurable consequence that distinguishes the proposal from the baseline,
   and whether the proposed published-data audit can actually test it.

These are screening requirements, not a completed proof or guaranteed discovery
method. Geometric reformulation can expose a useful relationship without adding
new physics. The immediate published-result audit remains proposed. No third
fitted theory family, changed holdout rule or new computational batch is
authorized by this conceptual note.

## Does Their Relationship Determine The Mathematics?

Follow-up, 2026-09-15. A specified physical correspondence constrains the
mathematics; the two metric structures alone do not uniquely determine a
theory. The following are established constructions and elementary checks, not
new research claims.

### A Check Against Directly Equating Metrics

For normalized pure states, choose the Fubini-Study convention

```text
ds_state^2 = <dpsi|dpsi> - |<psi|dpsi>|^2 >= 0.
```

The inequality follows from Cauchy-Schwarz, or from writing this as the squared
norm of `(I - |psi><psi|)|dpsi>`. For any smooth family `psi(x)`, its real
pullback metric remains positive semidefinite. It cannot equal a nondegenerate
Lorentzian spacetime metric, whose signature includes both signs. A change of
real coordinates or multiplication by a nonzero scalar cannot fix this
signature mismatch. Additional structure would be necessary.

This only rules out the naive real pullback identification. It does NOT rule
out quantum gravity, emergent spacetime, spatial-metric reconstruction or more
elaborate correspondences. A symplectic form is not a replacement Lorentzian
metric. Source for quantum geometry:
[Ashtekar and Schilling](https://arxiv.org/abs/gr-qc/9706069).

### A Counterexample To Shape Fixing Dynamics

Take the same two-dimensional Hilbert space, its same projective geometry,
and the same operational time coordinate, but two Hamiltonians:

```text
H1 = (hbar * omega / 2) * sigma_z
H2 = 2 * H1
```

Here `omega > 0` and `sigma_z = diag(1, -1)`. The respective energy gaps are
`hbar * omega` and `2 * hbar * omega`. Relative phases and generic states evolve
at different rates despite identical state-space geometry. This elementary
example demonstrates missing dynamical information, not a new particle model.

### Existing Physical Relationships

Quantum field theory on curved spacetime uses the spacetime metric in field
equations and causal structure. A chosen quantum state supplies expectations
and correlations. A leading semiclassical back-reaction equation is,
schematically,

```text
G_mu_nu + Lambda * g_mu_nu
    = (8 * pi * G_N / c^4) * <T_hat_mu_nu>_ren.
```

The left side describes classical geometry; the right side is a renormalized
quantum stress-energy expectation. Higher-curvature gravitational terms are
omitted from this schematic expression. It is an approximation with validity
conditions, not a complete treatment of quantum geometry or large stress-energy
fluctuations. A background metric alone does not in general select a unique
vacuum state. [Wald, Quantum Field Theory in Curved Spacetime](https://arxiv.org/abs/gr-qc/9509057).

In static holographic settings with a classical Einstein-gravity dual, the
leading Ryu-Takayanagi relation is `S_A = Area(gamma_A)/(4*G_bulk)` in units
`hbar = c = k_B = 1`. The surface is a bulk minimal surface anchored to the
boundary of region A and obeying the homology condition. This links boundary
entanglement entropy to a bulk geometric area, not Fubini-Study distance to
spacetime interval. Quantum and higher-curvature corrections require extensions.
[Ryu and Takayanagi](https://arxiv.org/abs/hep-th/0603001).

The next theoretical question is therefore which explicit correspondence,
dynamics, state and validity regime could yield an observable distinction. Do
not promote a geometric analogy into a universal law or assume a holographic
dictionary for our astronomical targets. No numerical jobs were run for this
clarification; existing experimental scope and validation gates are unchanged.

## Shapes And Structures That Occur In Both

The user's next question asks for actual common shapes. Two instructive
examples are spheres and symplectic state spaces; they have different levels
of physical significance.

### Round Spheres

A normalized qubit pure state, modulo overall phase, can be written
`|psi> = cos(theta/2)|0> + exp(i*phi)*sin(theta/2)|1>`. Its Fubini-Study metric
in the convention used above is

```text
ds_state^2 = (1/4) * (dtheta^2 + sin(theta)^2 * dphi^2).
```

The intrinsic metric of a spatial cross-section of the four-dimensional
Schwarzschild event horizon is

```text
dell_horizon^2 = r_s^2 * (dtheta^2 + sin(theta)^2 * dphi^2).
```

Both are round two-spheres up to a constant scale. The first labels possible
states, the second positions on a horizon slice. This is not an identity of
physical systems, a model of a black hole as one qubit, or a Lorentzian
spacetime reconstructed from a state-distance metric. The entire horizon is
a null hypersurface, not just this two-dimensional cross-section.
[Preskill's quantum-information notes](https://www.preskill.caltech.edu/ph219/chap2_15.pdf);
[Carroll's GR notes](https://arxiv.org/abs/gr-qc/9712019).

### Symplectic Structure

GR's dynamical states can be described using phase-space geometry. Covariant
constructions start with a presymplectic form on solutions; after appropriate
treatment of gauge degeneracies, constraints and boundaries, the regular
reduced space has symplectic structure. Quantum pure-state space also has a
symplectic structure and Hamiltonian flow. This compares dynamical state
spaces, not spacetime events with quantum states. Boundary charges and genuine
gauge redundancies must not be indiscriminately identified.
[Harlow and Wu](https://arxiv.org/abs/1906.08616v4);
[Ashtekar and Schilling](https://arxiv.org/abs/gr-qc/9706069).

The shared mathematical language motivates comparing observables, brackets,
constraints and evolution. It does not uniquely fix the Hamiltonian or solve
the quantization of all GR observables. The proposed next programme is the
[geometry bridge plan](geometry_bridge_research_plan_20260915.md), recorded in
response to the preceding Einstein-and-LLMs question. No execution was launched.
