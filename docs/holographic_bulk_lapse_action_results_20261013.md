# Independent lapse-dependent action result

## Evidence

Protocol: `holographic_bulk_lapse_action_protocol_20261013.md`.
Implementation: `../scripts/holographic_bulk_lapse_action.py`.
Report: `../data/derived/holographic-bulk-lapse-action-v1/report.json`.
SHA256: `930c94cf97eb9855a1850c1fc7576d1c3a44c9968e0d414aa6614f28a182b7cf`.
All seven gates pass; a fresh complete replay matches; all five input
hashes match. Five focused tests pass across the lapse-action and
exact-family test files. No full-suite run or external review claimed.
Production, replay and test sessions all exited normally.

Commands (system Python, not the project venv):

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_lapse_action.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_lapse*.py' -v
```

## Independent starting point

Christoffels for diag(N^2,exp(2a),exp(2b))/z^2 give

    R=[-6+4z(a'+b')-2z^2(a''+b''+a'^2+b'^2+a'b')]/N^2
      +[2z^2(a'+b')-4z]*N'/N^3.

The divergence of the lower outward unit normal gives
K_lower=[2-z(a'+b')]/N. Symbolic calculation verifies
sqrt(g)(R+2)=ADM+2*d_z(area*K_lower), including the lapse derivatives.
Both outward GHY terms therefore give the previously used ADM action.
The numerical action integrates unreduced R and adds both GHY terms and
the lower area counterterm before taking centered mixed differences.

Six cases cover three widths and both zero/nonzero lower probe values.
Largest finest-step absolute Hessian residual: 3.20732e-40.
Largest unreduced-versus-ADM action discrepancy: 4.00915e-51.
Missing-lapse controls range from -4.06607 to 29.12028, with maximum
relative error 1.24733e-9 against the independent integral prediction.
These are numerical diagnostics, not physical measurement uncertainties.

## Exact-family qualification

Post-run inspection explains the exceptionally small residuals. In this
benchmark b=epsilon*A and N=1-z*b' exactly. For ANY a(z),

    ADM=exp(a+b)/z^3*[2N+2(1-z*a')(1-z*b')/N]
       =-2*d_z[exp(a+b)/z^2].

Thus the entire action is its fixed upper constant, not merely stationary
to mixed quadratic order. The supplement
`../tests/test_holographic_bulk_lapse_exact_family.py` verifies this exact
identity. The frozen report's refinement gate passes via its preregistered
roundoff floor; it does NOT demonstrate nontrivial finite-difference
convergence. The unreduced Christoffel/normal calculation and missing-lapse
controls remain independent checks of the action and component bookkeeping.
Do not generalize the nonzero-boundary-value examples to arbitrary
boundary-metric variations. No failed report was overwritten.

## Consequence and next calculation

Together with the saved analytic covariance review, this supports zero
pure-gravity action Hessian for the FULL gauge collar against compact
Dirichlet probes at each finite regulator. It is not permission to remove
the collar from physical wall data or QES/source-reference functionals.

Next evaluate the sourced R_ell field, not another pure-gauge benchmark:

1. Fix the finite-wall induced-metric probe domain and the heat/reference
   prescription; retain the exact regulated remainder in the patched field.
2. Compute the radial gravitational action pairing from metric derivatives
   and its endpoint terms, independently of the scalar stress integral.
   The finite-regulator source equation predicts agreement, so agreement
   alone is not a test of physical state selection.
3. Compare their renormalized weak limits using the already derived
   uniform and nonuniform normal-jet conversion, included exactly once.
   First keep the wall fixed during the heat-limit comparison. Any later
   wall-first or joint limit needs its own declared order; the existing
   outer-vector finite-part coefficients cannot silently be imported.

Only after that can the actual published modular/QES surface contribution
and full same-order entropy ledger be identified. Original goal stays open.
