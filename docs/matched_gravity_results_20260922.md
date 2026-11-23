# Matched Confined-Path Gravity Benchmark

Date: 2026-09-22. Complete as a low-energy benchmark. **KNOWN RESULT REPRODUCED;
NO NEW PHYSICS.** This does not complete the earlier full QFT apparatus problem.
Scope: [approved contract](matched_gravity_contract_20260922.md).

## Fully Stated Models

Each distinguishable point mass has two disjoint spherical hard-wall wells of
radius w, centered at a_i or b_j, i,j=0,1. Within each well H0 is the Dirichlet
kinetic Hamiltonian -hbar^2 Laplacian/(2m). Equal well shapes give equal ground
energies. Each body starts in the equal superposition of its two translated
ground states. The full two-body state is initially a product. Hard walls
preserve branch populations and forbid matter transfer exactly during the hold.
The local traps are imposed controls, not a gravitationally self-consistent
apparatus. There are no self/internal interactions in either declared model.

Q: H_Q = H0_A + H0_B - G*m_A*m_B/|x-y|, acting on the two-body wavefunction.

C: mutual classical mean field, evolving the product psi_A(x) psi_B(y) by

```text
i*hbar*d_t psi_A = [H0_A - G*m_A*m_B integral |psi_B(y)|^2/|x-y| dy] psi_A
i*hbar*d_t psi_B = [H0_B - G*m_A*m_B integral |psi_A(x)|^2/|x-y| dx] psi_B
```

C preserves this product structure by construction. It is one specified
nonlinear mean-field model, not a universal classical-gravity class or a
linear quantum channel for arbitrary mixed inputs. Q's Newtonian pair potential
is not by itself an explicit quantized gravitational mediator.

Replace the potential within each well pair by E_ij=-G*m_A*m_B/d_ij. Then
Q is diagonal with entries E_ij; C has entries rowmean(E)_i+colmean(E)_j.
Subtracting grandmean(E) from C is an irrelevant global energy convention.
Probabilities stay 1/2 in each branch throughout the hold, so these mean fields
are constant. No state-dependent feedback was silently frozen contrary to its
equations in this particular limit.

## Analytic Solution And Readout

Apply the SAME local phase compensation to both outputs, removing row and
column terms. Up to a common phase:

```text
theta = t*(E00-E01-E10+E11)/(4*hbar)
psi_Q = (exp(-i*theta), exp(i*theta), exp(i*theta), exp(-i*theta))/2
psi_C = (1,1,1,1)/2
negativity_Q = |sin(2*theta)|/2; negativity_C = 0
trace_distance(rho_Q,rho_C) = |sin(theta)|
```

Readout uses local Pauli measurements after ideal coherent recombination, with
each body's Hilbert space identified as branch label times translated internal
well coordinates. Local gates act on the branch label, with the internal state
unobserved. This ideal control is specified mathematically, not demonstrated
experimentally. All four outcomes are retained for each of nine basis pairs.
Rejection probability is zero by ideal confinement/detection, not measured zero.

For YZ, P_Q(a,b)=[1+a*b*sin(2theta)]/4 and P_C(a,b)=1/4. ZZ alone is identical
in both models. The observable O=XX+s*(YZ+ZY), s=sign(sin(2theta)), has separable
upper bound1: its Bloch correlation matrix has largest singular value1; convexity
extends the product-state bound. Q gives1+2|sin(2theta)|. The sign is fixed by
the specified geometry, not chosen from noisy measurements.

## Finite-Support Error

Let d_ij>2w. At any positions inside their respective wells, the separation
differs from d_ij by at most2w. Therefore the difference from the piecewise
constant potential obeys

```text
delta = G*m_A*m_B * max_ij [2w/(d_ij*(d_ij-2w))]
epsilon = t*delta/hbar
```

Duhamel's unitary perturbation bound limits the Q state-vector error by epsilon,
and hence the pure-state trace distance by min(1,epsilon). This holds with the
same unbounded Dirichlet kinetic operator because the potential difference is
bounded on the separated domains; it does not discard kinetic motion.

For C, conserved branch weights bound each local mean potential's error by
delta for ANY within-well density. Along its actual trajectory, comparison
with the constant local generator gives the same local bound, without assuming
the nonlinear dynamics is a channel. The product state's trace-distance error
is at most2epsilon. Any common readout's predicted Q/C total-variation separation
thus differs from the branch-model value by at most3epsilon, capped at1.
This is a standard perturbation-bound application, not a claimed new theorem.

This controls POSITION SPREAD ONLY. It does not bound finite-barrier tunneling,
trap noise, electromagnetic backgrounds, detection errors, relativity, omitted
field degrees of freedom, or preparation/recombination dynamics. No robustness
claim about a real apparatus follows without those inputs.

## Numerical Result

Illustrative inputs, not measured parameters: m_A=m_B=1e-14kg, center separation
200micrometers, each path separation50micrometers, w=1nm, hold1s.

| Quantity | Result |
| --- | --- |
| Nonlocal phase4theta | 0.0421927957763 rad |
| Q negativity | 0.0105474165347 |
| C negativity | zero; numerical residual1.19e-16 |
| Q/C YZ outcome total variation | 0.0105474165347 |
| Q YZ outcomes ++,+-,-+,-- | 0.2552737083,0.2447262917,0.2447262917,0.2552737083 |
| C YZ outcomes | 0.25 each |
| Q separability observable / bound | 1.04218966614 / 1 |
| Position-spread comparison error bound3epsilon | 1.68773433417e-5 |
| Matrix exponential versus analytic max amplitude error | 5.60e-17 |

Thus the specified models differ even at zero matter transfer. That is the
known physical distinction this benchmark was intended to recover, not a new
way to prove gravity quantum. Tiny negative numerical probabilities near1e-17
in zero-probability channels are retained as floating-point residuals.

## Verification And Provenance

Eight new unittest methods pass, including zero/local interaction, phase
invariance, five hold times, analytic versus matrix evolution, outcome
normalization, separability bound, support bound and invalid inputs. Six existing
quantum-channel tests also pass. This is focused verification, not the full
project suite or independent expert review. No dense spatial PDE or QFT was run.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/matched_gravity.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests -p test_matched_gravity.py -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests -p test_quantum_channel_checks.py -v
```

Results: `data/derived/matched-gravity-v1/result.json`, including inputs, constants,
versions and script hash. Unchanged reruns verify identical serialized output;
different results refuse overwrite. No new source PDFs or observations acquired;
counted acquisition remains2,213,979,527bytes. No install: pytest was absent,
so the existing unittest pattern was used. One native thread; no background job.

Prior-art anchors: [Bose et al.1707.06050](https://arxiv.org/abs/1707.06050), and
the already-cached Aziz/Howl2510.19714v3 Sec.5/Eqs.(41),(55)-(56). The latter's
additional field-exchange mechanism is NOT represented by this mean-field model.
Our benchmark must not be advertised as refuting that full calculation.

## Decision

The bounded benchmark is complete; the broad unification objective is not.
No automatically authorized expansion. The user's later question asks how to
escape repetitive work: the next discussion should concern explicit conjectures
and falsification, not another calibration presented as discovery. External
review is deferred by user preference until a meaningful candidate result exists.
