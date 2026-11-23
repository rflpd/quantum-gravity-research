# Affine mixed area: result and accounting decision

2026-10-24. The smooth between-endpoint covariance contribution to the
quadratic metric-length term is now independently derived and evaluated
for the actual wavepacket. It cancels the spurious p^2 G contribution
obtained by inserting only the mean metric in that quadratic term.
This is a conditional fixed-observable consistency result, not complete
gravitational entropy, an evaluated graviton diagram or new physics.

The preceding user-question turn clarified goal controls but did not
advance physics. This turn makes progress through a prospective argument,
independent analytic control,25integrations,45finite-branch controls,
saved-array replay and the resulting fixed-X ledger decision. The full
reconstruction objective remains active and unfinished.

## Derivation and result

The [argument](holographic_mixed_area_covariance_argument_20261024.md)
uses fixed endpoints rho_p=(1-p)rho_v+p rho_1 and the law of total
covariance for a common regulated metric observable. The mean difference
is G h to first order. Define Gamma=(1/32)integral h_YY^2 dY. Then

```
Delta S_between = -G p(1-p) Gamma,
[p^2 G] mean-metric quadratic area = -Gamma,
[p^2 G] between-endpoint covariance = +Gamma.
```

The entire polynomial, including the linear term, must be retained. The
cancellation is an algebraic identity, not an independent numerical test
of two quantities obtained by changing the same number's sign. The
coefficient itself was calculated from the already checked Einstein
response, without using any boundary, replica or surface-entropy target.

The [separate analytic model review](holographic_mixed_area_covariance_review_20261024.md)
derives the exact primary coefficient by rational partial fractions and
elementary hyperbolic integrals:

```
Gamma_primary = 639/10 + pi(324-459 sqrt(2))/16
              = .0620469467751813676004426090437829... .
```

The reviewer checked exact symbolic identities, not the numerical code.
The parent subsequently compared this result at80decimal precision with
an independent positive integral. Their relative discrepancy was
3.076e-78; the original binary64 quadrature differs by1.989e-15. This
strongly checks this integral and its normalization, not the uncomputed
physical gravitational terms. The exact primary metric itself was
already known; the variance identity is standard. No novelty claim is made.

| Preparation gap | Gamma |
| --- | ---: |
| T1 | .05000337170 |
| T2 | .06030425744 |
| T3 | .06180892318 |
| T4 | .06201469363 |
| Primary control | .06204694678 |

T is the Euclidean preparation gap, not temperature. T0 in saved data
labels the exact primary, not a source with zero gap. Digits here are
quadrature evidence, not certified error bars on a physical entropy.

## What was verified

The [protocol](holographic_mixed_area_covariance_protocol_20261024.md)
and [implementation](../scripts/holographic_mixed_area_covariance.py)
were frozen before execution. All13main gates passed. There are25saved
integration cases, using compact-theta and proper-length measures and
mode16/24 comparisons;45finite two-branch checks cover five states,
three probabilities and three small G values. At most25workers were
useful for these25jobs; each numerical library used one thread.
The main calculation took1.818seconds, session29298exit0.

| Check | Largest relative discrepancy |
| --- | ---: |
| Compact quadrature64/96 | 2.187e-15 |
| Proper-length L10 versus compact infinite interval | 1.151e-15 |
| Proper-length L12 versus compact infinite interval | 9.543e-15 |
| Primary metric profile versus analytic expression | 8.553e-16 |
| Direct versus rationalized finite-branch area gap | 3.715e-8 |
| Finite-branch coefficient at G=.001 versus Gamma | 7.126e-4 |
| Linear Richardson limit versus Gamma | 1.021e-6 |
| Scalar math.fsum replay | 6.939e-16 |
| Independent geometric pullback from saved a,r,Y | 1.055e-15 |

Finite-branch coefficient errors halve with ratios .50025–.50072.
The finite branches are diagnostic induced metrics, not finite-G
Einstein solutions or gravitational states. Mode16/24 coefficient
differences rounded to zero; this is not proof of a vanishing tail.
Both radial rules are exact for the finite-mode polynomial in exact
arithmetic, so their comparison mostly checks floating-point assembly.
The separate replay passed4gates; the primary comparison passed3gates.

The initial `.venv/bin/python` launch failed before computation because
that environment lacks SymPy. The unchanged script succeeded with the
existing system interpreter. The [launch record](holographic_mixed_area_covariance_launch_20261024.md)
preserves the failure and environment; no scientific gate or source was
altered to make the run pass. All owned processes are terminal and the
analytic reviewer is closed.

## Scope and decision

The covariance identity requires one common regulated observable and
fixed endpoint states at each G. A fixed field-dependent relational
prescription can define such an observable, but its embedding and
dressing corrections must be included. A coordinate-fixed areal-gauge
expression alone does not prove that physical identification. The
review gives explicit terms generated by a genuinely p-dependent
observable and explains why they are outside the affinity argument.

The smooth product of endpoint means is finite at coincidence. The
unknown endpoint quantum covariances need their own common regulator
and renormalization. Independent graviton fluctuations can start at
sqrt(G), so cubic and quartic metric moments may also enter the complete
order-G entropy. Their omission cannot be inferred from this quadratic
calculation. “Between-sector” in a filename is only a convex-mixture
accounting label, not evidence of superselection sectors or a Shannon
mixing contribution.

For a fully defined fixed area operator its complete expectation is
affine exactly. Fixed local operator counterterms share this property.
The nonlinear entropy of a subregion, its gravitational/edge algebra,
and the state-selected surface are not thereby determined. In particular
the preceding negative QES shape coefficient is not canceled by the
present result. Adding +Gamma to a complete boundary answer would
double count the same physics.

NEXT use the [fixed-X matching decision](holographic_mixed_fixedX_decision_20261024.md)
to specify the physical common algebra/operator and the interacting
reference/tangent correction or complete four-leg contour. Do not run
a second mean-stress metric as if it implemented the affine quantum
family. Do not repeat this integral or the free-force grids for digits.
Retain the actual PURE-source selected volume and surface reproduction,
independently challenged matter feasibility and full unfitted comparison
as separate open obligations. This pilot does not replace them.

## Reproduction and artifact receipts

The default output refuses overwrite. For an independent destination:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_area_covariance.py --output data/derived/holographic-mixed-area-covariance-independent --workers 32
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_area_covariance.py --output data/derived/holographic-mixed-area-covariance-independent --replay
```

The independent primary check is implemented in
[its small script](../scripts/holographic_mixed_area_covariance_primary.py),
which also refuses overwriting its receipt. Original output consists of
28files totaling154133bytes. Main report includes all case and input hashes.

| Artifact | SHA256 |
| --- | --- |
| report.json | a252572994bef22bfe86f556966483fb4f7c0d6c63e9258808ff05ea1048f735 |
| replay.json | 601181b3f4c852e54f17c6be0e2d3c7fa0aa570f066a696f147c687e5bf17d09 |
| primary_comparison.json | 480325677130991551805d4dcc4f9dc4109ee05a9bf73eb293f5d39c1c8b1cd1 |

No dense production was launched. The672checkpoint progress/manifest
remain preserved; checking those two metadata hashes is not a new audit
of every dense field. The source80/96 experiment has still not run.
