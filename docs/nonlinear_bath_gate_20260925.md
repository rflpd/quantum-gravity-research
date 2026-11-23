# Nonlinear Bath Gate

## Outcome

Previous turn closed the unqualified clock repair. This batch retained and
read [Fahn et al., 2605.25936v1](https://arxiv.org/abs/2605.25936v1).
The hoped-for controlled enhancement is not supported by this source.
No observational campaign or nonlinear-parameter sweep is qualified.

## Source Findings

The model uses sinusoidal bath coupling in the Schrodinger representation.
Eqs.3.53-58 introduce a spectral prescription, cutoff and small-parameter
conditions. Sec.IV gives energy-basis dephasing; its first nonlinear correction
reduces the rate. The Fig.3 discussion states that couplings were chosen to make
damping visible. This is not a parameter-free gravitational sensitivity forecast.

Page31 was visually checked. Eq.4.10 prints a positive real exponent, whereas
Eqs.4.6-9 and the adjacent damping discussion require a negative one for positive
rate. Treat this as an apparent sign typo in this version, not evidence against
the model or GR. No author confirmation or independent review was obtained.

## Our Consistency And Identifiability Checks

For the displayed double-commutator equation,

    d rho_jk/dt = [-i DeltaE/hbar - Gamma DeltaE^2/(2 hbar^2)] rho_jk,

integration fixes the sign without any numerical fitting. A two-level initial
equal superposition has populations 1/2 and coherence magnitude 1/2. Using a
positive real exponent x>0 would give eigenvalues (1 +/- exp(x))/2, including
a negative one. The negative exponent gives nonnegative eigenvalues. This is
an elementary internal check, not a new simulation or external validation.

Define q=8*eta_tilde^2*mu0^2/(pi*beta*hbar). Rewriting the displayed rate
expansion gives the ratio to its linear limit

    R(q) = 1 - q/2 + 23*q^2/144 + O(q^3).

For sufficiently small positive q the first correction is suppressive. The
formal quadratic's upward turn at large q cannot justify an enhancement claim:
the required small-q condition would no longer hold, and the separate cutoff
condition must also be checked. No uniform remainder bound was derived here.

At a single fixed bath state, the Markov solution measures only Gamma through
the coefficient of DeltaE^2*t. Even perfect measurements across energy gaps
and times do not separately determine a nonlinear parameter and an unknown
multiplicative bath amplitude: whenever R(q)>0, the same rate can be reproduced
by rescaling that amplitude. This is a conditional degeneracy of this observable
family, not a theorem excluding transient or independently calibrated probes.
No calibrated bath amplitude or transient observation is available in this batch.

## Provenance And Route Closure

PDF and acquisition/checksum receipt are in
`data/raw/nonlinear-bath-source-v1/` (1,144,219 bytes). Source text was extracted
locally; page31 rendered to verify the sign. No new observational data or
parameter estimates were produced. The research objective remains unachieved.

Close the proposed nonlinear-enhancement route on this evidence. Do not spend
another batch reproducing its illustrative plot, tuning couplings until visible,
or calling the sign typo a discovery. Reopening requires a physically calibrated
coupling, a distinct identifiable observable and controlled validity estimates.

The current decoherence detour has produced qualifications, not an observable
discovery target. Next revisit the existing research-route inventory and select
one genuinely untested, publicly reproducible measurement/likelihood with an
independent validation path. Previously closed datasets and approaches remain
closed unless a specific new release or premise changes their qualification.
