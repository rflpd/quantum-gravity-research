# Nonlinear entropy prediction and independent numerical challenge

September 30, 2026. We derived the nonlinear shell-response coefficient
without fitting the finite-energy data. Including it improves the nine
tested predictions by factors199 to7939, and the corrected remainder
shrinks by factors3.996 to4.061 when energy is halved. This is numerical
support for a specified leading-large-c holographic relation, not new
physics or an experimentally confirmed quantum-gravity theory.

The original collocation batch has11 passing gates and one failed BVP
gate. An independent multiple-shooting calculation corroborates the two
affected coefficients and passes8/8 checks. Both original failure reports
remain unchanged. Do not describe the original batch as all-pass.

## Derived prediction

For geodesic length A_geo=A0+epsilon*A1+epsilon^2*A2+..., the canonical
Jacobi response W=dY/d epsilon predicts A2 through the metric-amplitude
integral. The entropy dictionary is S=c*A_geo/6. Consequently, for the
same normalized QNEC response as the pilot,

```text
q_epsilon = q1 + epsilon*q2 + O(epsilon^2),
q2 = -A2'' - 2*A0'*A2' - (A1')^2.
```

Primes move only the left endpoint along the specified null direction.
The nonlinear coefficient includes both motion of the geodesic and the
squared entropy derivative. It is calculated entirely from the vacuum
geodesic and an inhomogeneous linear response equation. Code reads the
finite-energy pilot only after computing these coefficients.

At l=2,t=1,zcut=.001, with A=a*l specifying tanh shell sharpness:

| Setting | q1 at matched cutoff | Predicted q2 |
| --- | ---: | ---: |
| A16 outward | .003880806378 | -.003367256584 |
| A16 inward | 1.998828885450 | -.099887372772 |
| A64 inward | 3.867071210172 | -.377894948624 |

These digits identify retained outputs, not certified significant figures.
The continuum q1 must not be substituted into this matched-cutoff test:
at A64 its regulator shift is larger than the corrected remainder.

## Physical challenge

All three settings were compared at epsilon=.01,.005,.0025 against the
retained full finite-energy solver, with no fitted coefficient or exponent.

| Setting | Improvement factors as energy decreases | Remainder ratios |
| --- | --- | --- |
| A16 outward | 199,400,813 | 4.008,4.061 |
| A16 inward | 1982,3973,7939 | 4.008,3.996 |
| A64 inward | 614,1229,2456 | 3.998,3.996 |

All six ratio tests are resolved under the protocol's diagnostic noise
criterion and lie in its frozen3-to5 interval. This noise scale includes
direct-solver tolerance, Jacobi tolerance and quadrature checks; it is not
a rigorous remainder or all-error bound. Endpoint-step refinement is
recorded separately. The conclusions concern matched finite regulators,
not an arbitrary-amplitude continuum theorem.

Omitting (A1')^2 gives a strong negative control. In the thermal benchmark
the correct q2 agrees with the independent value near zero within1.86e-9;
the omitted-term version instead gives about1/9. For the A16 outward
shell it even changes the predicted correction's sign. This is why a
metric-only entropy-derivative calculation would be misleading here.

## Numerical failure and independent resolution

At tolerance1e-11, A64 inward and endpoint displacements.0005,.001 reached
the30000-node cap. Their reported residuals are1.88e-7 to2.20e-7 despite
small integral and norm errors. Changing the initial mesh from401 to601
points at the same tolerance fixed only the.001 case. The remaining
failure has mesh intervals as small as1.65e-10 and a2.91e-7 residual spike.
This suggests adaptive floating-point sensitivity, but does not establish
its precise cause or license ignoring the solver status.

The alternate method solves the SAME response equations and boundary
conditions by DOP853 transfer integration and linear matching across16
segments. Refinements use24 segments, tighter integration tolerance and
higher quadrature order. The matching system has condition number110-145.
It passes static controls, the amplitude identity, linearized norm,
boundary matching, derivative checks and refinement gates. This is an
independent numerical algorithm, not independent external review; both
methods share the specified Hamiltonian equations and analytic vacuum.

The largest difference from the affected collocation A1,A2,A1' values is
1.85e-14. The independent derivative audit is within1.08e-10; norm error
within3.03e-13. Reconstructing the A64 tight-refinement q2 changes it by
2.78e-10, negligible for the stated pilot comparison. There were19,771
unique transfer RHS evaluations. No larger collocation-grid campaign is
needed to support these coefficients, and none is planned.

## Reproduction and preserved evidence

All29 selected holographic tests pass. Three whole reports replay exactly,
including the failures. Commands for the original batch and first
diagnostic deliberately exit1 after confirming exact replay, because their
scientific gate status remains failed. Multiple shooting exits0.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_qnec_jacobi.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_qnec_jacobi_diagnostic.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_qnec_jacobi_shooting.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
```

Reports in `data/derived/holographic-qnec-jacobi-v1`, total125247 bytes:

- `report.json`: SHA256 `7bf0015bea03abab6e2f07b3c8352883ff92d92773a943e97f08ddca448c5dc5`.
- `refinement_diagnostic.json`: `c63da49881dd1dcaf6769240501ee35694c098a24f8c2566a92821c08b9359be`.
- `multiple_shooting.json`: `12e1389805bf79f7fd0dd6bfd15ecaaff16a9be99d502b3ae33d9d71fc26ff9f`.

The reports pin code, protocols and dependencies. All jobs are terminal.
The previous goal turn made verified finite-energy progress; this turn
adds an unfitted nonlinear prediction, an independent solver challenge
and a prior-art qualification.

## Interpretation and completion boundary

The method and main holographic framework are established; see the
[prior-art audit](holographic_qnec_prior_art_20260930.md). This local
application has not been established as novel. Bulk quantum entropy,
finite-c/string corrections, microscopic state preparation and global
HRT branch selection are not computed or proven. Many-worlds is neither
assumed nor tested. No experimental or observational evidence is added.

Before launching further computations, audit the actual approved goal
against the accumulated evidence. Do not automatically turn every
uncomputed extension into a new completion requirement. The benchmark,
specified nonlinear prediction and its challenge are now present, with
the numerical failures explicitly qualified by an alternate method.
What remains is to assess the scope of model control and which claims
the requested research deliverable can legitimately support. If a
stronger sharp-shell prediction is required, derive its order-of-limits
conditions analytically before any new parameter grid. Do not infer a
uniform law or a fitted scaling exponent from only A16 and A64.
