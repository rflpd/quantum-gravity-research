# Geometry Bridge: Object And Map Dictionary

Date: 2026-09-15. Step 1 of the approved geometry programme: COMPLETE for the
bounded single-interval benchmark. This is a definition and literature audit,
not a construction of quantum gravity. See the
[assumption ledger](geometry_bridge_assumptions_20260915.md) and
[executed milestone](geometry_bridge_milestone_20260915.md).

## Objects Before Shapes

| Object | Mathematical description | Physical meaning and limitation |
| --- | --- | --- |
| Spacetime event | A point of a manifold M with Lorentzian metric g | An event is not an entire gravitational or quantum state. Coordinate labels alone are not diffeomorphism-invariant observations. |
| Gravitational initial data | Spatial metric h_ij, conjugate momentum pi^ij and matter data satisfying constraints | Boundary conditions and gauge identification are part of the specification. Arbitrary tensor fields need not be admissible data. |
| Covariant gravitational state | A solution with specified boundary conditions, modulo true gauge directions | The solution space is initially presymplectic. On suitable regular regions its quotient by zero modes is symplectic; global singularities and boundary charges matter. |
| Quantum pure state | A ray [psi] in projective Hilbert space P(H) | Overall phase is redundant. The projective geometry has compatible metric, symplectic and complex structures, not a Lorentzian spacetime metric. |
| Quantum mixed state | Positive, trace-one operator rho | This is not generally a point of the same pure-state manifold. Reduced states require a subsystem prescription; continuum QFT needs ultraviolet regulation. |
| Classical observable | A function on physical phase space, with appropriate boundary treatment | A coordinate-dependent quantity is not automatically a physical observable. Relational or boundary observables can be required. |
| Quantum observable | A self-adjoint operator A; expectation f_A([psi]) = <A> | Operator domains and the state matter. A scalar expectation need not uniquely identify the state. |
| Evolution | Classical Hamiltonian flow; quantum unitary evolution under a specified Hamiltonian | Shared state-space geometry does not select the Hamiltonian. In gravity, gauge motion and evolution relative to a physical clock must be distinguished. |

The constrained, boundary-sensitive classical definitions follow
[Harlow and Wu, sections 2 and 3.5, version 4](https://arxiv.org/abs/1906.08616v4).
The projective-state description and Hamiltonian interpretation of quantum
evolution follow [Ashtekar and Schilling, introduction and section II,
version 1](https://arxiv.org/abs/gr-qc/9706069v1).
These sources are pinned locally in the assumption ledger.

## What The Common Geometry Does And Does Not Say

A symplectic form is a nondegenerate closed antisymmetric two-form. In a
fixed sign convention, a Hamiltonian H defines motion by i_X omega = dH.
Keeping omega fixed while replacing a nonconstant H by 2H changes the flow
relative to the same clock. Thus the shared symplectic structure provides a
language for dynamics, not a uniquely determined dynamical law. This elementary
counterexample is a reasoning check, not a new physics result.

The Bloch sphere and a round black-hole horizon cross-section can both have
the topology S2 and a round intrinsic metric after rescaling, yet their points,
units and observables differ. A shape coincidence does not supply a map between
them. For the explicit metrics and the obstruction to directly pulling a
positive state-space metric back into a Lorentzian metric, see the existing
[structural comparison](physics_bridge_structural_map_20260915.md).

Boundary transformations with nonzero charges are not automatically gauge.
Do not remove all diffeomorphisms or all boundary transformations when forming
the physical state space. The resulting quotient requires a regularity and
boundary-condition audit; no global smooth quotient is claimed here.
[Harlow and Wu, sections 2 and 3](https://arxiv.org/abs/1906.08616v4).

## Candidate Maps, With Domains And Codomains

| Map | Domain -> codomain | Status here |
| --- | --- | --- |
| Quantization Q | A specified classical observable algebra on a physical phase space -> operators on a chosen H | Not constructed. Representation, ordering, constraints and boundary choices are extra input; no unique map follows from shared symplectic structure. |
| Semiclassical emergence E | A restricted family of quantum states with a specified dictionary -> equivalence classes of approximate bulk geometries and fields | Not constructed or inferred from data. Existence and uniqueness are not implied by one entropy value. |
| Expectation map | (rho, A) -> Tr(rho A) | Definition, not spacetime reconstruction. Multiple states can share the same expectation. |
| Benchmark boundary map | (vacuum CFT, one interval ell, cutoff a, central charge c_CFT) -> universal logarithmic entropy | Evaluated from the published replica formula, not from a microscopic density matrix. |
| Benchmark bulk map | (fixed AdS3 geometry, specified endpoints and regulator) -> regulated geodesic length D | Derived analytically and integrated numerically along the derived geodesic. |
| Assumed comparison dictionary | (L, G3, chosen cutoff matching) -> c_CFT = 3L/(2G3), with entropy D/(4G3) | An input from the holographic setting, not an independently measured map. |

The last three rows are the actual scope of the executed calculation.
The benchmark compares scalar observables under an assumed dictionary; it
does not invert the state-to-geometry map or prove that it is unique.
[Ryu and Takayanagi, equations 1.5, 2.1 and 2.10-2.11,
version 2](https://arxiv.org/abs/hep-th/0603001v2).

## Fixed Conventions

- Natural units: hbar = speed of light = k_B = 1. The symbol c_CFT is central
  charge, never speed of light.
- L is the positive AdS curvature radius. In these units G3 has length units;
  c_CFT, D/L and entropy are dimensionless.
- Bulk metric: ds^2 = (L^2/z^2)(-dt^2 + dx^2 + dz^2), with z > 0.
- The calculation is on one equal-time slice, in vacuum, with an infinite
  boundary line and one connected interval. It neither observes a black hole
  nor determines a time-dependent four-dimensional geometry.
- The symbol ell means boundary interval width in regulator A, but actual
  endpoint width at z = epsilon in regulator B. They must not be equated at
  finite cutoff. The milestone derives both formulas explicitly.
- Unknown normalization constants in the field-theory entropy are retained
  conceptually and omitted explicitly from the universal numerical comparison.

## Step 4 Handoff

Next ask what additional assumptions turn an entropy relation into a constraint
on dynamics. Keep the chosen background, modular Hamiltonian, entropy
functional, boundary dictionary and perturbative order visible at each step.
Passing the present static calculation is not a derivation of the Einstein
equations. Steps 4-10 have not been executed in this batch.
