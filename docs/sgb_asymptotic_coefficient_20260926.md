# Infinity-boundary leakage and controlled correction

## Audit

Evaluate all seven infinity conditions of the frozen fits directly from their
Chebyshev/Legendre coefficients. At x=0, T_i(-1)=(-1)^i and
dT_i(2x-1)/dx=2*(-1)^(i+1)*i^2. Collapse these radial sums at90/110digits,
then inspect angular values, first/second derivatives, original nodes and a
501-point grid. Legendre coefficient sums provide whole-interval bounds.
Independent mpmath polynomial differentiation checks the recurrence.

The three extra asymptotic conditions still used equispaced angular sampling.
Its even-Legendre evaluation condition number grows from5882 atdegree22 to
62697 at26 and711812 at30; the corresponding Chebyshev values are about9..11.
The old sampled constraints hid substantial between-node leakage.

For the dense degree26/30 fit:

| Condition | Original-node value max | Dense-grid value max | Max second angular derivative |
|---|---:|---:|---:|
|H3 constant|5.36828e-16|4.81642e-12|1.04390e-7|
|p H1_x + H3|7.75148e-13|2.49939e-8|5.46869e-4|
|p H4_x + H3|1.59482e-12|4.18987e-8|9.20391e-4|

Bounds are evaluated at high precision, not outward-rounded interval
certificates. The tests concern fixed coefficient polynomials and coordinate
derivatives, not invariant physical-error norms. Both precisions agree at
reported binary64 precision and the original audit replay passes.

## One-factor refit

Replace ONLY these three extra conditions with their Legendre coefficient
equivalents: all nonconstant H3 infinity modes vanish, and all modes of
p H1_x+H3 and p H4_x+H3 vanish. Keep H3's constant scale free. The helper's
coefficient maps reconstruct the direct field rows with scaled discrepancy
<=3.116e-14 at the tested angles. No new physical boundary condition is added.

Use the same density36 cache, radial26/angular30, saved numeric component
weights, other constraints and rcond. Both old and new fits have1543 free
coefficients and full rank. Condition number falls5.40952e6->4.59001e6.

The unchanged infinity audit now finds value/second-derivative maxima:

| Condition | Value max | Second angular derivative max |
|---|---:|---:|
|H3 constant|4.56286e-16|3.51767e-11|
|p H1_x + H3|3.79023e-13|3.45418e-8|
|p H4_x + H3|8.92403e-13|1.09775e-8|

Floating constraint errors remain; coefficient enforcement is not exact
arithmetic. The old-node checks now refer to the previous sampling nodes,
not to the new enforcement mechanism.

## Equation results

| Diagnostic | Sampled infinity rows | Coefficient infinity rows |
|---|---:|---:|
|Cached interior scaled max|6.89226e-7|6.38105e-8|
|Cached corner scaled max|8.71293e-6|7.14543e-7|
|Fresh corrected exterior scaled max|4.34810e-6|1.42041e-7|
|Corrected rr at u=.137,offset1e-10|9.29449e-6|7.47295e-7|
|Corrected rr at u=.731,offset1e-10|2.17507e-5|-8.76204e-7|
|Corrected rr at u=.9999,offset1e-10|5.91777e-4|2.93625e-6|

The fresh exterior maximum improves about31 times and the tested near-axis
horizon value about202 times. This supports infinity-boundary enforcement
as a substantial numerical cause of the high-degree failure. It is not a
physical discovery and does not prove that every remaining error has this cause.

## Verification and next batch

Fit, old/new infinity audits, rerouting manifest, both horizon scans, exterior
audit and comparison replays pass unchanged.90/110digit horizon scans agree
in saved50-digit signed residual/metric/source values. Shared implementations
and limited test coverage remain limitations; no external review is claimed.

The earlier degree sequences used the defective infinity enforcement and are
retained as controls, not evidence against the newly corrected formulation.
Next rerun a bounded angular sequence with coefficient infinity rows throughout,
fixed numeric weights and the same density36 cache. Compare common corrected
holdouts and field derivatives. Require that improvement persists across
degrees, then perform radial and weight checks. Defer expensive global
high-precision solves unless residual evidence justifies them. No metric
qualification, QNM prediction or new physics yet.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_asymptotic_constraint_audit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_asymptotic_coefficient_fit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_asymptotic_coefficient_audit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_asymptotic_coefficient_horizon.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_asymptotic_coefficient_horizon.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_asymptotic_coefficient_exterior.py --lmax 30
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_asymptotic_coefficient_comparison.py
```

All accept `--verify`. Coefficient helper: `sgb_asymptotic_coefficient_rows.py`.
Reports with code/input hashes use separate `data/derived/sgb-asymptotic-*`
directories. All previous scientific variants and failures remain untouched.
