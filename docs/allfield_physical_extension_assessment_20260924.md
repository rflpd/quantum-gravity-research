# Physical extension assessment

Date: 2026-09-24. This is a scope audit, not a new observable or a reopening
of production scattering. The independent integrated-action run is a separate
implementation test; it passed, but cannot remove the physical gates below.

## Concrete reason the calibration is not a black-hole solution

The stored profile in `scripts/weak_loop_curved_bulk.py` has

    ds_E^2 = a(x) d tau^2 + b(x) dx^2 + c(x) dy^2 + dz^2,
    a=2+x+x^2/3, b=1+x^2/7, c=3-x/4+x^2/5,
    A_y=x+x^3/9.

For this diagonal metric the source-free classical Maxwell equation in the
y direction requires J'=0, with J=sqrt(g) F^{xy}=A_y' sqrt(a/(bc)). Thus

    J'/J = A_y''/A_y' + (a'/a-b'/b-c'/c)/2.

At x=2/5 exact rational evaluation gives

    J'/J = 1795838035/3814449904 = 0.470798694489815...,
    J ~= 0.9526966400860895,
    J' ~= 0.4485283343973641.

The nonzero rational is sufficient to reject this profile as a source-free
Einstein-Maxwell baseline. It is not a small numerical failure or evidence
against Maxwell theory. A static sign change of g00 does not remove this
magnetic Maxwell residual. An external current could support the profile,
but no such source model is part of our calculation. Nor have we demonstrated
a nonperturbative loop-supported solution; this test only excludes the
classical baseline needed for the proposed perturbative construction.

`tests/test_allfield_physical_scope.py` reproduces the rational residual and
compares it to direct differentiation of the stored profile code at50digits.
It passes; it does not test all of the physical extension described below.

The chosen u(x),v(x) are arbitrary static variations, not ingoing/outgoing
wave solutions. No horizon/asymptotic scattering conditions or temporal
frequency are specified. Their bilinear symplectic current must not be
identified with an energy flux, transmission probability or an observed wave.

## Reuse instead of repeating calibration

Inspected existing implementations:

* `scripts/nled_mode_projection.py:mode_primitive` already constructs
  spherical ell=2 metric and electromagnetic derivative jets, including
  angular and time derivatives. Its Maxwell density has separate Euclidean
  and Lorentzian signature handling.
* `scripts/nled_gravity_constraints.py` and
  `docs/nled_gravity_constraint_results_20260920.md` retain the classical
  six-field constraint/Noether calculation and classical flux checks.
  These are not the corrected constraint or flux equations.
  Its `restored_primitive` currently fixes Lorentzian signature. The declared
  six-profile jets have52 slots (6 each for h0,h1;10 each for p0,p1,G,s).
  A naive symmetric Hessian would have1378 entries per angular/proper-time
  node before removing unused slots or exploiting identities. That count is
  an upper bound on a naive implementation, not proof all entries are needed.
* `scripts/nled_jet_response.py:covariant_jet` uses a real positive-definite
  Cholesky frame. Passing a Lorentzian metric directly is not supported.
* The present action-current test restricts variations to g00 and A_y in a
  fixed magnetic plane. Its sparse Hessian identities cannot be copied into
  the spherical, time-dependent coupled mode space without a new derivation.
* `scripts/allfield_matrix_response.py` supplies an independent matrix
  kernel control for invertible Euclidean fields, not a qualified oracle
  for every rank-changing variation about a rank-two magnetic background.

The retained effective action is prior art: Bastianelli, Davila and Schubert,
[0812.4849v1, introduction and Eq.4.6](https://arxiv.org/html/0812.4849v1).
The paper treats the electromagnetic field nonperturbatively but truncates
the gravitational/derivative expansion. Its introduction also distinguishes
the magnetic proper-time case from electric-field poles and imaginary parts.
This source was inspected again in this turn; no new retained source download.
It does not justify blindly using the Euclidean quadrature as a retarded
Lorentzian black-hole flux prescription.

## Next decision, not another calibration chain

Do not increase the polynomial calibration grid after a passing integrated
comparison. The next bounded assessment should target a missing physical
operator: the curvature/gradient action projected onto the EXISTING spherical
mode jets, with all constraint fields retained. Before any large calculation:

1. Reconcile the earlier `nled_full_correction_next_gate_20260920.md` expansion
   and unit map first: strict one-loop about RN and curvature insertion about
   resummed NLED are different calculations. Do not equate the canonical
   magnetic-charge parameter with the mass-scaled charge-absorbed kernel
   field merely because both were named chi. Inventory the derivative slots
   and gauge identities actually
   required by that projection. Do not reuse the six sparse C_ij pairs.
2. Check whether derivatives through the rank-two magnetic point have a
   reliable independent kernel oracle. If not, record that precise blocker
   and resolve it before attempting a full projected Hessian.
3. Specify a finite pilot for those missing slots, an independent weak-field
   comparison, and a cost ceiling. It must probe the physical mode space,
   not merely another arbitrary tensor direction or polynomial profile.
4. Keep background shift and constraint/order reduction in the same physical
   accounting: delta K=S1''[phi0]+S0'''[phi0] delta phi, with
   S0''[phi0] delta phi=-S1'[phi0]. S1'' alone is not the observable correction.
5. Reassess production only after continuation, conserved flux, EFT remainder
   and a distinguishable observable are specified. A passing pilot is not
   permission to omit any of them.

The prior production NO-GO in `bh_absorption_gate_results_20260924.md` remains.
This audit rules out misinterpreting our test integral; it neither establishes
novelty nor promises a detectable effect or a route to a final theory.
