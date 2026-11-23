# Relational Reservoir Qualification

## Outcome

Previous turn made progress by rejecting an unsupported bath transformation.
This batch closes the proposed direct substitution of relational scalar-field
decoherence for the entropic Dirac reservoir. It also checks the scale of one
conditional prediction before authorising any new data search. No discovery,
independent validation or empirical bound has been established.

## Clock Construction

[Fahn, Giesel and Kobler, 2206.06397v1](https://arxiv.org/abs/2206.06397v1),
Sec. II, printed pp.26-27 and Appendix A.II.2: the physical variables are
relational observables; the matter sector is the system and physical gravitational
modes the environment. Two clock constructions are compared, with differences in
scalar self-interaction terms. Changing a gauge fixing for already constructed
observables is distinguished from choosing different reference fields.
Sec. IV assumes a Gibbs environment and initially factorised state.

Our qualification decision: the inspected construction does not supply a
transformation of the reduced reservoir state between arbitrary clock choices.
Its gauge-invariant formulation must not be advertised as that missing rule.
This is not a proof that such a transformation is impossible. A scalar-field
construction also does not establish the spinor model's physical limit.

## Published Observable And Validity

[Fahn and Giesel, 2409.12790v2](https://arxiv.org/abs/2409.12790v2),
Secs. V.A and VI.C-D: the renormalised, ultrarelativistic scalar model supplies
an angular dephasing kernel, with a sufficient Markov condition
elapsed_time >> hbar/(kB*T) >> hbar/E for both components, plus E >> mc^2.
The fermionic extension is not derived. Equations 6.14 and 6.19 fix the
kernel and SI prefactor used below; Eq.6.21 fixes the timescale test.

## Our Conditional Sensitivity Calculation

Write the energy-dependent bracket as

    B = (E1^2+E2^2)/3 + E1*E2*(1/3-cos(angle)^2).

For positive energies <= Emax, B <= Emax^2: drop the nonpositive cosine term,
then bound each of E1^2, E2^2 and E1*E2 by Emax^2. Equality is reached for
equal maximal energies at a right angle. For collinear momenta,
B=(E1-E2)^2/3. Thus the largest damping exponent under these restrictions is

    Xmax = 2*G*kB*T*Emax^2*elapsed_time/(hbar^2*c^5).

At T=1 K and elapsed_time=10^7 m/c, our computed upper bounds are
5.85954e-35 for Emax=1 MeV and 5.85954e-23 for Emax=1 TeV.
The elapsed/bath timescale ratio is 4.36703e9; the energy/bath-energy ratios
at these endpoint energies exceed 1.16e10. Components at much lower energies
require their own validity check. The particle mass must separately satisfy
the ultrarelativistic condition; no specific particle or apparatus is assumed.

The largest-angle configuration need not be experimentally preparable. This
is deliberately an upper bound on the stated scalar kernel, not a neutrino
flavour prediction, interferometer sensitivity calculation, black-hole bound,
or rejection of every possible gravitational-decoherence model. No cosmological
extrapolation, unknown-temperature scan or physical data fit was performed.

## Reproduction And Stop Rule

Sources: `scripts/relational_reservoir_sources.py`, versioned PDFs and SHA256
receipts in `data/raw/relational-reservoir-sources-v1/` (1,757,951 bytes).
Scale check: `scripts/relational_sensitivity_gate.py`, output
`data/derived/relational-sensitivity-v1/checks.json`.
Tests: `python -m unittest tests.test_relational_sensitivity_gate` passes three
tests covering exact rational examples of the angular bound, the collinear
identity and numeric scaling. The analytic inequality above proves the bound;
the finite test grid alone would not. Tests are internal, not external review.

Do not start an observational campaign or claim a covariant Dirac repair from
these sources. Next resolve the mathematical obstruction directly: under a
change of relational system/environment variables, when does a factorised bath
state remain factorised and permit a state-independent reduced channel? Examine
existing results on subsystem changes and initial correlations before building
another model. This question follows from the explicit factorisation assumption,
not a claimed flaw in either paper. Goal remains open.
