# Revision 3: Theory And Quantum-Witness Review

2026-09-15. Bounded source/consistency review under the approved first milestone.
No new theory fitted, no experimental quantum-gravity detection and no claim
of unification. All source statements below are scoped to the specified papers;
the numerical quantum-channel controls are elementary mathematical examples.

## Strong-Gravity Prediction Map

Retain the parity-even cubic operator and its common coefficient
`C = lambda_ev L^4`. Its dimensionless black-hole coupling is
`alpha_ev = C / (G M_source/c^2)^4`; detector-frame mode frequencies additionally
use `M_detector = (1+z) M_source`. For one operator, separating the magnitude
of lambda from L is a convention, not an independently measurable pair. A
nonzero C would not identify its microscopic origin. The two polarizations,
frequency sign convention and perturbative validity remain essential.
[Maenaut et al., Eqs. 4-7](https://arxiv.org/html/2411.17893v1).

The earlier [Cano et al. 2023 tables](https://arxiv.org/html/2307.07431v2)
cover 220 and 330 fundamentals; their quoted spin accuracy is not an error
estimate for the 221 overtone. The reference chain now includes
[Cano et al. 2024, revision 2](https://arxiv.org/html/2409.04517v2), which
computes overtones with mode-specific spin convergence, polynomial fits and
public numerical results. Its nonlinear-frequency tests use a potential known
only to linear order; omitted higher-order field-equation terms prevent treating
those tests as a complete EFT truncation bound. The arXiv version history dates
v2 to 2024-09-16; a later date rendered in the HTML is not a new arXiv revision.

[BeyondKerrQNM](https://github.com/pacmn91/BeyondKerrQNM) lists numerical shifts,
fit coefficients and potentials under GPL-3.0. The repository was inspected
through its public page, not cloned or executed. Before using coefficients:
pin an immutable commit and selected file hashes; match operator, mode,
polarization, spin interval and conventions; reproduce the corresponding
tabulated numerical shifts; separately propagate fit and theory uncertainty.
No newly seen high-rotation folder is assumed to contain the tensor result
needed here. This review improves the source map, not the observational gate.

Decision: the overtone source exists, but no locally validated coefficient/error
package or accepted independent-mode pair yet permits a gravity fit. This is
not a reason to adopt test-scalar spectra or silently trim the spin posterior.

## Weak-Gravity Prediction Map

For the selected linear massless dilaton, Bernus Eq. 27f gives beta=1 only
after the linear-coupling choice beta0=0. Eq. 27g ties composition terms to
the same couplings as gamma, and Eq. 27h changes the mass parameters used in
the dynamics. The local parameter algebra is therefore not a complete orbit
and light-time model. Existing tests check the GR limit, quadratic response
and simultaneous sign degeneracy; they do not establish ephemeris sensitivity.
[Bernus et al., Eqs. 27f-h](https://arxiv.org/html/2301.01186v1).

Decision: retain this as a weak-field model with no new bound. Mercury still
needs its ordinary fitted baseline and nuisance/geometry treatment. No verified
map from this particular matter-coupled model to black-hole tensor ringing
has been supplied locally. It must not be joined to the cubic operator or an
unrelated Gauss-Bonnet dilaton merely because they all modify gravity.

## Quantum-Witness Assumptions

Di Biagio separates subsystem/circuit locality from relativistic locality,
and analyses assumptions about an independent mediator state space and
mediated interactions. The relevant reading here is
[arXiv v4, sections 1-5](https://arxiv.org/html/2511.02683v4); the related
[PRD accepted page](https://journals.aps.org/prd/accepted/10.1103/r8ry-sp35)
records acceptance on 2026-09-01 under a different title. We did not equate
that accepted manuscript byte-for-byte with the arXiv version.

Marletto and colleagues dispute the proposed Aziz-Howl counterexample's
approximations and distinguish a classical trigger of direct quantum-matter
interaction from gravitational mediation. They also flag spurious entanglement
from inconsistent truncation. These are specific arguments, not a blanket
experimental certification supplied by this project.
[Marletto et al., main argument and product-unitary example](https://arxiv.org/html/2511.07348v1).

| Assumption or confounder | Required verification before physical inference |
| --- | --- |
| Initially separable probes | Bound preparation correlations and their uncertainty |
| Mediator and subsystem definition | State the operational partition, gauge/constraint assumptions and validity regime |
| Exclusively gravitational mediation | Bound electromagnetic, direct quantum-matter and environmental channels |
| Classicality/locality | Specify the exact model and theorem assumptions; do not substitute spacetime causality for circuit locality |
| Approximate evolution | Preserve positivity, normalization and approximation order; compare to an exact or independently controlled solution |
| Measured entanglement | Supply actual tomography/witness likelihood, noise model and uncertainty, not just a computed entangled state |

Decision: build quantitative comparisons of specified channels. The review
does not settle the disputed relativistic calculations, exclude all classical
models or make existing ringdown data quantum-sensitive. Neither tabletop
measurements nor a third fitted alternative family were added in this milestone.

## Executable Mathematical Controls

The new `quantum_channel_checks.py` uses two qubits, NumPy linear algebra and
SciPy's matrix exponential. No gravitational degree of freedom or observation
is represented. Its checked constructions are:

```text
H_local = X tensor I + I tensor X
U_local(theta)|00> = (cos(theta)|0> - i sin(theta)|1>) tensor itself
```

Exact local evolution produces a product state. But keeping only the first
order of the STATE gives the normalized vector proportional to
`|00> - i theta (|01> + |10>)`. Its partial-transpose negativity is
`theta^2 / (1 + 2 theta^2)`. That apparent entanglement is at the same order
as omitted state terms; it cannot be promoted to a physical prediction.
This explicitly specified truncation example is our local control, not a
claim to reproduce every approximation in the cited papers.

Also check `exp(-i theta Z tensor Z)|++>`: negativity is
`abs(sin(2 theta))/2`. A classical scalar theta can control this direct
QUANTUM interaction, but no gravitational mediator has thereby been modelled.
A convex mixture of product operations remains explicitly separable.
Independent tests compare matrix-exponential and tensor-product states,
partial-transpose eigenvalues, closed-form identities, product/Bell states
and invalid-input rejection.

Run: `.venv/bin/python scripts/audit_quantum_witness_assumptions.py`.
Retained result:
`data/derived/physics-bridge-v3/witness_20260915T090741757457Z/summary.json`.
Maximum identity error: 2.78e-16. The explicit classical mixture's computed
negativity is 7.32e-18, consistent with numerical zero. At theta=0.1 the
first-order artifact is 0.00980392 while exact local evolution has zero
negativity within numerical precision. A plotted control and source hashes
are saved beside the summary. These numbers are not measurements of gravity.

## What This Changes

There are now specific checks for two ways to overstate a result: using an
overtone outside a verified theory-error map, and attributing entanglement from
an approximation or quantum-matter channel to quantum spacetime. These checks
improve the research method. They do not supply a quantum-gravity observable
with demonstrated experimental reach or a completed theory of everything.
The next theoretical deliverable is a verified mode/polarization coefficient
and error package, alongside a physically specified quantum experiment/model
comparison. Both remain separate from observational discovery claims.

Continuation update: the [pinned table audit](physics_bridge_v3_table_audit_20260915.md)
now supplies coefficient ingestion and descriptive fit/grid residuals for
220/221, both polarizations. It exposes substantial high-spin limitations and
does not yet supply a complete applicability/error package or physical waveform
mapping. The earlier repository-inspection-only statement describes this
review's original milestone; the continuation did acquire the bounded subset.
