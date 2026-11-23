# Curved all-field mixed-current bulk identity

Date: 2026-09-24. Previous batch: progress on the mixed current VALUE versus
the action-Hessian boundary expression. This batch checks the current's
spatial divergence against separately assembled bulk Euler pairings.

## Inputs and calculation

Frozen contract: `docs/allfield_divergence_contract_20260924.md`.
Runner: `scripts/allfield_current_divergence.py`.
Receipt: `data/derived/allfield-current-divergence-v1/checks.json`.

Use the same curved one-coordinate background and metric/gauge perturbations,
x=.4,t=.7,field scale1. Before reusing the19 lower-order action-coefficient
derivatives from the prior mixed-current receipt, verify all its source hashes
and replay its decisions. Preserve a SHA256 of that receipt in the new output.
Calculate9 additional coefficient derivatives at order max(i,j), sufficient
to apply both full Euler adjoints of the mixed action density.

With B(u,v)=sum C_ij u^(i)v^(j), i=0..2,j=1..3, compute

    photon_pairing = v sum_ij (-d_x)^j (C_ij u^(i))
    metric_pairing = u sum_ij (-d_x)^i (C_ij v^(j)).

The bulk calculation does NOT differentiate the canonical current expression.
It uses direct scalar-action Hessian jets and the Euler adjoints. The
covariant side reevaluates the assembled metric and electromagnetic potentials
on shifted coordinate primitives to obtain omega(x+epsilon),omega(x-epsilon).
Then check

    d_x omega = photon_pairing - metric_pairing.

The background and variations are off-shell; a nonzero current divergence is
expected and balanced by the Euler terms. This is not a conservation failure.
All transverse derivatives vanish in this sector, so d_x is the full coordinate
divergence of the vector density. Shared geometry/Green functions remain a
limitation of implementation independence; no external review is claimed.

## Controls and execution

32 single-native-thread worker processes execute41 tasks:9 coefficient
derivatives and32 shifted-potential evaluations.50-digit arithmetic,u order12.
Spatial steps .002,.001, outer variation step .001 separately halved to
.0005, and inner coefficient step5e-5 separately halved to2.5e-5. This checks
three distinct finite-difference scales, not one blended convergence estimate.

Every positive check must pass1e-5 normalized by
max(1,|photon_pairing|,|metric_pairing|). A negative control removes the
ordered-Hessian contribution from the EM potential and must fail>1e-7.
All choices were encoded before execution; failures are retained without
threshold relaxation. Original receipts and source files are not overwritten.

All encoded checks pass.32-worker wall time47.915seconds. Values excluding
the common physical prefactor and proper-time weight:

    divergence = -0.003771820639540800111869749829010196672622
    photon_pairing = 0.004939138771757510909778454417138117572051
    metric_pairing = 0.008710958851020828244891658698429617923118
    bulk identity error = 5.602774827767565e-10
    spatial-step change = 9.809358996170616e-9
    outer-step change = 2.032865149053547e-9
    inner-step change = 7.399654771185435e-13
    ordered-H omission error = 0.003903674516898682.

The normalization equals1 in this fixture, so these errors are absolute,
not fractional errors relative to the small divergence. The calculated
imaginary components are zero at working precision. No physical magnitude,
positivity or stability inference follows from these diagnostic values.
New and previous receipt hashes/decisions replayed successfully (2 test
methods,0.019seconds). No jobs remain; no full repository-suite claim.

Run (refuses overwrite):
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_current_divergence`.
Offline hashes/input/decision replay:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_current_divergence -v`.

## Remaining scope

The result concerns a restricted Euclidean all-field current at fixed proper
time. It does not establish the integrated current, Lorentzian continuation,
physical channel normalization, or on-shell black-hole flux. Fixed u order12
is not varied in this batch; this is a limitation in addition to numerical
finite-difference tolerances. A general multidimensional perturbation has not
been certified by the one-coordinate profiles.

Next proper-time integration/variation consistency must be addressed before
using an integrated current. Do not replace it with further same-point toy
checks. Corrected background, complete physical modes and constraints, order
reduction, EFT remainder and a qualified observable continue to gate production.
Production stays NO-GO; no discovery or new source acquisition. Scientific
source ledger4,375,978,153bytes unchanged; research objective remains active.
