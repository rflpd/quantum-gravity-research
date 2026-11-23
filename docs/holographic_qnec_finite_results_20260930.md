# Finite energy entropy response in a collapsing geometry

September 30, 2026. The frozen finite-energy pilot passes all ten gates.
It supports the earlier entropy-energy consistency relation beyond its
zero-amplitude derivative, on a vacuum-connected extremal geodesic branch
in a classical AdS3 collapsing-shell geometry. It does not establish new
physics, a microscopic string construction or a bulk quantum correction.

## Physical result

All cases have l=2, t=1, shell profile M(v)=[1+tanh(a*v)]/2 and A=a*l.
epsilon is the final mass parameter in m(v)=epsilon*M(v). The largest
dimensionless energy in the pilot is epsilon*l^2=.04. Values below are
the normalized, vacuum-regulator-subtracted QNEC response q_epsilon,
not the entropy itself. Directions displace only the left endpoint.

| Setting | First order | epsilon=.01 | epsilon=.005 | epsilon=.0025 |
| --- | ---: | ---: | ---: | ---: |
| A16 outward | .00388081337 | .00384730214 | .00386401209 | .00387239858 |
| A16 inward | 1.99882408752 | 1.99783051543 | 1.99832957426 | 1.99857919847 |
| A64 inward | 3.86703298729 | 3.86329840274 | 3.86518327161 | 3.86612685725 |

The discrepancy from the first-order result decreases by approximately
a factor of two each time epsilon is halved, in all three settings.
Its sign is negative here; this is an observation, not a general sign
theorem. At epsilon=.0025, the relative discrepancies are -0.216831%,
-0.012252% and -0.023432%, respectively. The outward response is much
smaller than the inward response, so absolute and relative precision must
not be conflated. No nonlinear coefficient was fitted or predicted by
this pilot; deriving that coefficient independently is the next task.

## Numerical qualification

The canonical Hamiltonian equations and conservation identity were checked
symbolically. The solver uses log radial position and scaled radial
momentum, with the geodesic proper length as an additional BVP parameter.
Entropy derivatives come from endpoint momenta, cross-checked by direct
length differences. Analytic vacuum subtraction removes only the vacuum
regulator artifact, not mass-dependent cutoff effects.

Independent finite-cutoff vacuum and BTZ lengths agree within 1.96e-13;
their first derivatives agree within 6.67e-16. Across the 102 curve
records, the largest unit-norm deviation is 8.27e-13 and endpoint mismatch
is 2.23e-16. The largest mesh has 7,774 nodes. All BVP solves converged.
Records include shared cached curves; this is not 102 distinct solves.

At the smallest epsilon, separate refinement of endpoint step, radial
cutoff and solver tolerance gives maximum absolute changes of 5.34e-9,
3.61e-6 and 2.88e-5 for A16 outward, A16 inward and A64 inward. The
largest change is the cutoff change in each setting. The inward A64
cutoff shift is about 3.2% of its deviation from first order: adequate
for the pilot, not precision determination of a nonlinear coefficient.

Direct length second differences are less precise than momentum
derivatives: their discrepancy is up to 1.82e-6 outward and 5.94e-6
inward in the main grid. These differences are retained, not silently
discarded. Refinements and equation residuals are diagnostics, not
certified bounds on all numerical error.

Ten frozen gates pass, including refinement, independent static controls,
the two derivative methods and the approach to the first-order limit.
All 22 selected holographic tests pass. Exact whole-report replay also
passed; all numerical and test processes are terminal.

## Reproduction

Read [the frozen protocol](holographic_qnec_finite_protocol_20260930.md)
and [the first-order result](holographic_qnec_results_20260930.md).
The exclusive-create report is
`data/derived/holographic-qnec-finite-v1/report.json`; it pins the source
receipts, preceding report, script and protocol hashes. No additional
primary-source downloads or large data products were needed.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_qnec_finite.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
```

## Limits and next test

The calculation constructs only the weak-energy, vacuum-connected
extremal branch. It does not establish global HRT branch selection,
arbitrary-energy behavior, a uniform sharp-shell limit or horizon-scale
quantum dynamics. The entropy is leading large-c HRT, not computed bulk
quantum entropy. A specific microscopic CFT, finite-c corrections and
novelty remain unqualified. Many-worlds is not assumed or tested.

Next derive the nonlinear coefficient from the geodesic Jacobi response
and test an independent amplitude-derivative identity. This targets the
relationship between entropy and changing geometry rather than another
precision-only or blind parameter search. See
[the nonlinear response derivation](holographic_qnec_nonlinear_next_20260930.md).
