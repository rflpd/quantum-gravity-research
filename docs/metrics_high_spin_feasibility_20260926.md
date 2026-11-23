# High-Spin Gravitational Spectrum Feasibility

Previous goal turn: progress (actual GW231123 sample/domain screen).
This batch establishes the implementation dependency, not a new spectrum.

## New Primary Evidence

Archived https://arxiv.org/html/2510.05208v2 (798,230bytes) under
`data/raw/metrics-high-spin-feasibility-v1`. This background-geometry paper
explicitly describes extending gravitational QNM calculations above the older
spin limits as a future application. Its accuracy claims concern background
equation residuals/approximations, not gravitational eigenfrequency errors.
Its quoted small-coupling regime does not become exact full nonlinear gravity.

Acquired the public arXiv source https://arxiv.org/src/2510.05208v2:
12,994,906bytes,31archive members. The tar inventory contains manuscript,
bibliography, README and figures, but no notebook/code/ancillary directory.
Members were inspected without extraction or execution. The manuscript says
a Mathematica notebook is supplementary material; this archive does NOT contain
it. This is not a claim that the publisher/author cannot supply it elsewhere.
Primary APS page for the older2406.11986 paper labels its supplement subscription
required; no credentialed content or access restriction was bypassed.

Bounded web searches did not establish an exact public METRICS gravitational
solver release. Scalar-QNM repositories and higher-dimensional nonrotating
Gauss-Bonnet solvers surfaced, but neither supplies our4D rotating gravitational
operator. No substitution or unverified installation was made.

## What The Computation Actually Requires

The archived2406.11986v2 Eqs105--111 specify a perturbative eigenproblem.
Writing its spectral operator as D0(omega)+zeta D1(omega), the first-order
equation is

    D0 v1 + omega1 (partial_omega D0) v0 = -D1 v0.

One coefficient normalization removes the arbitrary eigenvector scale. The
resulting augmented Jacobian J acts on the remaining v1 entries and omega1.
The paper solves this system using the Moore-Penrose inverse. This is standard
eigenvalue perturbation theory, not a new equation or discovery here.

Consequently the required inputs are:

1. Background scalar and metric corrections, their coordinate/action conventions,
   derivatives and horizon quantities, accurate across the requested spin range.
2. Coupled gravitational/scalar perturbation operator D1, boundary-factor
   variations and gauge/constraint treatment in matching conventions.
3. GR metric eigenvectors v0 and the normalized Jacobian J, not just Kerr
   frequencies from the qnm package.
4. A spectral assembly/eigensolver with parity identification and branch tracking.

The new background paper solves item1 in principle, but the actual coefficient
notebook is not acquired. Items2--4 are not supplied by the source archive.
The older paper explicitly says one lengthy perturbed Gauss-Bonnet expression
is available on reasonable request; no request was sent. Even receiving that
expression alone would not establish a complete solver.

## Required Validation Before Data Use

- Recover known Kerr frequencies with independent qnm comparisons while checking
  metric eigenvectors, constraint residuals and boundary behavior.
- Reproduce published moderate-spin gravitational corrections in BOTH parities
  and required modes before moving beyond their tabulated domain.
- Refine background resolution, radial/angular perturbation order and arithmetic
  precision separately; test normalization and linear-solve residual stability.
- Track modes continuously toward spin0.94--0.99, checking branch switches and
  near-degeneracies instead of selecting whichever eigenvalue fits observations.
- Measure the sensitivity of omega1 to background/operator perturbations. Small
  background PDE residual alone is not a bound on eigenfrequency error, especially
  for a poorly conditioned non-self-adjoint eigenproblem.
- Validate the small-coupling truncation separately from numerical convergence.
  Require theory-error propagation into the observational likelihood.

There is no defensible runtime or memory estimate without matrix dimensions,
sparsity and assembly timings.32threads cannot remedy missing operators. Keep
closed heavy-field falsifications closed: this is the already-open light-field
scalar-GB response question, not evidence resurrecting those routes.

## Decision And Next Work

Not an executable high-spin production job yet. Do not extrapolate spin fits
or derive gravitational frequencies from scalar/geodesic spectra as replacements.
The specific remaining source lead is the2510.05208 publisher supplement, not
another broad literature search. If obtained, inspect its input/output contract
and independently evaluate background residuals before attempting perturbations.
If not obtainable, record the missing artifact and assess derivation feasibility
from the published equations; do not silently claim a working solver.

## Verification

    .venv/bin/python scripts/metrics_source_archive.py --verify

Source archive hash/size/member replay passes. HTML acquisition replay also
passes using edgb_independent_sources with RAW and IDS overridden to the new
directory and2510.05208v2. No QNM computation was run, no new physical result
established. All jobs terminal; broad goal active/incomplete.
