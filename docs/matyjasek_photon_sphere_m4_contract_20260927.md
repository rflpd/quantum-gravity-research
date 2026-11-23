# Sourced `m^-4` Photon-Sphere and Eikonal Control

This bounded calculation tests the next heavy-field curvature order retained
by the pinned Matyjasek--Tryniecki Schwarzschild backreaction source,
arXiv:0901.2746v1, Eqs. (28)--(32) and (37). The previous `m^-2` control and
the local source-evidence gate must pass before this report is accepted.

## Normalization

Set `M=1`, write `eta=xi-1/6`, and isolate the source's `m^-4` term with the
symbolic parameter

```text
u = epsilon/(pi*m^4).
```

`u` is not assigned a physical value. The source metric is represented to
first order in the auxiliary backreaction parameter as

```text
F(r) = f(r) + u P_r^(2)(r)/r^8,       f(r)=1-2/r
N(r) = F(r) exp(2 u q2(r)) + O(u^2)
```

where

```text
P_r^(2)(r) = -2833/(2100r) + 11/35 + 13583/(9450r^2)
              - (36/7 + 1649/(63r^2) - 47/(2r)) eta

q2(r) = [2042/(4725r) - 7/40
         - (485/(63r) - 81/28) eta] / r^8.
```

The source's `m^-4` metric normalization is retained exactly in this
dimensionless `M=1` representation.

## Controls and result

The script solves `d(N/r^2)/dr=0` around `r_c=3`, evaluates the null-orbit
frequency and Lyapunov exponent, solves `N(r_h)=0` around `r_h=2`, and checks
the Euclidean period against the source's Eq. (37). The exact first-order
results are

```text
delta r_c = (210 eta - 71) u / 7085880
delta Omega_c / Omega_c0 = 313 u / 372008700
delta lambda_c / lambda_c0 = -2459 u / 372008700
delta r_h = -(1200 eta - 17) u / 2419200
delta beta = -11 pi u / 151200.
```

Unlike the `m^-2` branch, the two relative eikonal coefficients are not
equal in magnitude. That is a property of this sourced higher-order
background, not evidence for a new theory: the calculation is still local,
large-mass, state-independent, static, and first order in backreaction.

## Order comparison

The report compares these coefficients with the saved `m^-2` control while
keeping the extra mass suppression explicit. Before that suppression, the
coefficient ratios are

```text
(m^-4 Omega coefficient)/(m^-2 Omega coefficient) = 626/675
(m^-4 lambda coefficient)/(m^-2 lambda coefficient) = 4918/1755.
```

For a dimensionless heavy ratio `mM`, the contribution ratio is the same
number divided by `(mM)^2`. At `mM=10` this is about `0.00927` for the
frequency proxy and `0.0280` for the Lyapunov proxy; it falls quadratically
at larger mass. This is an asymptotic-control result, not an observational
prediction.

## Boundary

This is not a retarded finite-mass stress kernel, a gravitational QNM solve,
an observational fit, or a string/M-theory completion. It tests a published
`a4` curvature correction and preserves the result whether or not it agrees
with the lower-order pattern. No new-physics claim is made.

## Reproducibility

```bash
python3 scripts/matyjasek_photon_sphere_m4_controls.py --run
python3 scripts/matyjasek_photon_sphere_m4_controls.py --verify
python3 -m unittest discover -s tests -p 'test_matyjasek_photon_sphere_m4_controls.py' -v
```
