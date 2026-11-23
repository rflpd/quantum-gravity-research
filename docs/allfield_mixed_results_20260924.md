# All-field mixed current versus scalar-action Hessian

Date: 2026-09-24. Previous batch: progress in separate metric and EM potential
checks. This batch combines them into a mixed current in the declared curved
one-coordinate sector, still at fixed proper time rather than physical flux.

## Contract and implementation

Frozen contract: `docs/allfield_mixed_contract_20260924.md`.
Runner: `scripts/allfield_mixed_current.py`.
Receipt: `data/derived/allfield-mixed-current-v1/checks.json`.

Same polynomial background, metric h00=u(x) and gauge delta A_y=v(x) as
preceding notes, x=.4,t=.7,field scale1. Covariant route uses

    omega_cov^x=delta_a Theta_metric_density^x(h)-delta_h Theta_EM_density^x(a).

All coordinate primitives are perturbed additively, so the two variations
commute. Reevaluate geometry, field coefficients, covariant derivatives,
tangent frame conversion and volume at each shifted primitive. Outer steps
.002,.001 and inner coefficient steps1e-4,5e-5 are varied separately through
three combinations specified in the contract; u quadrature order12,50digits.

## Separate action-Hessian route

Directly differentiate the original scalar density with respect to independent
metric and potential coordinate jets:

    C_ij(x)=partial^2 L/[partial g00^(i) partial A_y^(j)]
    i=0,1,2; j=1,2,3.

Compute its spatial derivatives through max(i-1,j-1). Entries expected to
vanish are evaluated rather than silently dropped. The action's mixed
boundary current is then constructed with the ordinary higher-derivative
integration-by-parts formula, using Leibniz expansion:

    omega_can = sum_(i>=1,j,k=0..i-1) (-d_x)^k(C_ij v^(j)) u^(i-1-k)
                -sum_(i,j>=1,k=0..j-1) (-d_x)^k(C_ij u^(i)) v^(j-1-k).

This route does not use extracted P,Q,Z or the implemented covariant boundary
potentials. It does share geometry/Green functions and the original kernel.
It tests the mixed CURRENT VALUE, not yet its divergence against bulk Euler
pairings. The latter requires additional spatial derivatives/checks; matching
values at one point is not evidence of conservation or a general identity.

## Execution

Nineteen coefficient-derivative tasks and12 shifted-potential tasks run in
31 single-native-thread worker processes, using the available32-thread machine.
No downloads/installs; disk reserve100GiB and derived budget1MiB. Source and
contract hashes plus every task value are retained; overwrite is refused.

All encoded checks pass.31-worker wall time38.825seconds. Values excluding
the common loop prefactor and proper-time weight:

    omega_can = -0.0143252855680418491377753963451565563564
    omega_cov = -0.01432528653931385871978304248670273782278
    action-route error = 9.712720095820076e-10
    outer-step change = 2.918306072170825e-9
    inner-step change = 4.488284602854499e-12
    ordered-H omission error = 0.001746022021076904.

Errors are normalized by max(1,|omega_can|), which equals1 here, so they
are absolute numerical errors for this fixture, not fractional errors relative
to the small current. The computed imaginary components are zero at working
precision. The sign and magnitude are diagnostic, not physical emitted energy.
Offline receipt source-hash and decision replay passed in0.006seconds. No
jobs remain; no full repository-suite claim.

Reproduction (refuses overwrite):
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_mixed_current`.
Offline hashes and decision replay:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_mixed_current -v`.
Replay is not independent numerical re-execution or external review.

## Remaining gates

This is not the integrated current, Lorentzian continuation, physical channel
normalization, or an on-shell black-hole calculation. Fixed-order quadrature
and finite-difference controls are empirical. Proper-time integration/variation
interchange still needs validation. The curved bulk-divergence identity is a
distinct next check; do not substitute more same-point current comparisons.
Background correction, full mode/constraint system, order reduction, EFT
remainder and a qualified observable remain open. Production stays NO-GO.
No discovery or new source acquisition; ledger4,375,978,153bytes unchanged.
