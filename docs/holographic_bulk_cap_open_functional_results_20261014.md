# Open Cap Functional and Coupled Geometry Weight

## Finite-regulator result

The frozen protocol is `holographic_bulk_cap_open_functional_protocol_20261014.md`.
The report is `data/derived/holographic-bulk-cap-open-functional-v1/report.json`,
SHA256 a2d97d7787c949653fa995d9f46c4478b741fb358acf361539a005b1c82ce682.
Its five provenance inputs and all numerical values replay successfully.
Three focused tests pass. An initial NumPy-bool serialization failure occurred
before file creation; conversion to native scalars fixed it, with a serialization
regression test. No failed physical gate was erased.

For positive finite H=[[A,B],[B^T,E]], D=A^-1, K=-DB, N=E-B^TDB,
c=Tr(SD), Q=K^TSK, the fixed nonzero-join source coefficient is

    F(phi)=partial_lambda log Psi_lambda|0
          =-(c-r+phi^T Q phi)/sqrt(2).
    dD=-D dA D; dK=-D(dA K+dB).
    dc=Tr(dS D+S dD).
    dQ=dK^T S K+K^T dS K+K^T S dK.
    dF|phi=-(dc-dr+phi^T dQ phi)/sqrt(2).

The source-linear scalar momentum for I=-log Psi is sqrt(2) Q phi.
For phi=(I+epsilon T)chi, holding chi fixed adds
-phi^T(T^T Q+QT)phi/sqrt(2) to dF. The half-density chart Jacobian
is source independent, but contributes to the unsourced metric derivative.

Five seeded noncommuting matrix cases compare against mixed differences
of the exact finite-lambda Gaussian integral, not the Taylor coefficient.
Maximum scaled discrepancies (scale=max(1,abs(predicted),abs(measured)):

| Check | Maximum discrepancy |
| --- | ---: |
| Geometry/source/reference derivative | 3.73117e-7 |
| Moving join chart | 1.26460e-7 |
| Scalar momentum | 6.54058e-7 |
| Omit chart correction, negative control | 0.77523 |

All four gates pass. These are fixed-regulator algebraic checks. In particular,
E dropping out of F at fixed phi does not remove E from the unsourced amplitude
or sewn covariance. The helper assumes positive interior operators; its
determinant-sign guard alone is not a general positive-definiteness test.
The audited cases are positive by construction and locally small perturbations.

## Coupled coefficient is a geometry average

A scalar amplitude on one prescribed bulk metric is not a wavefunctional
of its boundary metric alone. Formally, in a common fixed integration chart,

    Psi_lambda[gamma,phi] = integral Dg w[g;gamma,phi]
                            (1+lambda F_g(phi)+O(lambda^2)),
    w = exp(-I_g) Z_D,0[g] exp(-phi^T N[g] phi/2),
    F_coupled = <F_g>_w,
    dF_coupled = <dF_g>_w + Cov_w(F_g,d log w).

This requires a defined gauge, measure, domain transport, nonzero normalization,
and justified differentiation under the integral. Ghosts, source/reference
transport and counterterms cannot be excluded merely by the notation.
The Euclidean gravitational weight need not define a positive probability;
the displayed identity is a normalized-integral identity, not a construction
of that gravitational integral.

The supplemental `tests/test_holographic_bulk_cap_geometry_average.py` uses
an exactly summed two-geometry Gaussian control. Its unsourced scalar amplitude
is included in the weight. Direct derivative=-0.0005225565574;
connected weight term=0.0982205067787; exact mixed difference=0.0976979384615.
The combined discrepancy is 1.18e-8; omission gives error 0.0982204950.
One focused test passes. This does not simulate gravity or separately isolate
the scalar part of the weight derivative.

## Review and next physical gate

Internal reviewer Feynman independently confirmed the finite Gaussian algebra,
the geometry-weight identity, and the required fixed-chart/measure caveats.
This is internal AI review, not external expert validation or novelty review.
See `holographic_bulk_time_join_action_argument_20261014.md` for the action-level
time momenta and constraints. Neither result selects the actual gravitational
state or completes the modular surface, matter, or entropy calculation.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_open_functional.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_open_functional.py'
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_geometry_average.py'
