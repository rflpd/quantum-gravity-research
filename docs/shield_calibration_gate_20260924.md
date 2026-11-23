# Shield calibration gate

Date: 2026-09-24. Decision: defer experimental inference; retain design context.
Previous goal turn classified as progress: exact replay and a documented
identifiability assessment changed the next action. This batch inspected that
action rather than repeating the state calculation.

## Primary source inspected

[Bulling et al., 2604.22593v1](https://arxiv.org/html/2604.22593v1),
Secs. V.1-V.2 and Appendices B.4, D.4 were inspected in HTML. Equations
107-117 describe conditional oscillator displacements and coherent phases.
Both coupling and mechanical mode properties enter, not temperature alone.
This is a theoretical model; this batch did not reproduce its figures or
validate its material approximations. Version header: 24 April 2026; rendered
manuscript date: 24 August 2026.

Two targeted searches (identifier plus data/code/GitHub/Zenodo, and title plus
data) identified no usable experimental calibration release. This is a bounded
negative search result, not proof that no such data exist. Third-party summaries
were not used to establish scientific claims. No source file downloaded.

## Independent response derivation

For one ideal undamped harmonic mode define physical displacement q, effective
mass M, angular frequency omega, and linear coupling

    H = p^2/(2*M) + M*omega^2*q^2/2 + (K_A*Z_A + K_B*Z_B)*q.

K has units of force. This simplified model assumes stationary particle branch
coordinates, calibrated mode normalization, no additional interactions and an
initially uncorrelated thermal oscillator. It does not include a gravity term.
With q_zpf = sqrt(hbar/(2*M*omega)), conditional oscillator forcing produces
a ZZ phase coefficient in the unitary exponent +i*beta*Z_A*Z_B:

    beta(t) = K_A*K_B*(omega*t - sin(omega*t))/(M*hbar*omega^3).

One derivation sets F=K_A*Z_A+K_B*Z_B: the driven-oscillator phase is
F^2*q_zpf^2*(omega*t-sin(omega*t))/(hbar^2*omega^2); its cross term gives
beta. This is standard forced-oscillator algebra, not new physics. Units cancel.
At short times beta approaches K_A*K_B*t^3/(6*M*hbar); at integer periods
conditional displacements close while the phase need not vanish. Neither
cooling nor sampling only closed-displacement times guarantees zero bias.

An auxiliary measurement would impose a known displacement q_d(t). In the
linear-response approximation each separately prepared particle acquires a
signed branch phase difference

    delta_phi_i = -2*K_i*integral(q_d(t), dt)/hbar.

Thus an independently measured nonzero displacement integral and signed phase
response can calibrate K_A and K_B separately. A full sinusoidal cycle with
zero integral is NOT this calibration. Mode frequency, effective mass and
absolute displacement scale must also be calibrated; phase readout drift,
drive-induced electromagnetic forces and geometry changes are nuisances.
For weak damping a candidate mechanical response to calibrate is

    chi(omega_d) = 1/[M*(omega^2-omega_d^2-i*gamma*omega_d)]

using an exp(-i*omega_d*t) convention. Damping requires a revised mediated
phase/decoherence calculation; inserting gamma into an undamped formula is
not a qualified treatment. Multiple modes need signed couplings per mode and
their cross-correlations, not one effective temperature or spectral peak.

These equations identify a possible measurement contract. They are not a
demonstrated experimental procedure, error budget, new observable or proof
that all unwanted channels can be calibrated. No synthetic forecast was run.

## Gate outcome

Needed products: mode-resolved calibrated displacement and drive records,
single-particle phase response with signs, mechanical susceptibility and
uncertainties, geometry/time records, and an independent two-particle dataset.
None was identified in the bounded source check. Therefore no production
likelihood, gravity attribution, discovery claim or further automatic shield
parameter sweep is justified. This lane is deferred until actual calibration
products or a separately justified theoretical research question are supplied.

Next batch: return to the research ledger and identify an observational or
theoretical discriminator not already closed. Require a stated departure from
the baseline and an accessible falsification test before more acquisition.
Do not reopen nonlinear ringdown or the heavy-field sweep by default.

No computational jobs started. Local scientific-source acquisition ledger
unchanged: 4,290,866,493 bytes. Overall research objective remains active and
unresolved; this lane's missing data do not block all other research.
