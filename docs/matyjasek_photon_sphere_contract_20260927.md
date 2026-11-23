# Sourced Photon-Sphere and Eikonal Geometric Control

This bounded calculation uses the published first-order Schwarzschild
backreaction metric in Matyjasek--Tryniecki, arXiv:0901.2746v1,
Eqs. (28)--(32), and checks its surface-gravity period against Eq. (37).
The upstream local stress-tensor transcription and source-evidence gates are
also required to pass.

## Normalization

Set `M=1`, write `eta=xi-1/6`, and define the symbolic bookkeeping parameter

```text
e = epsilon/(pi*m^2)
```

in the printed `m^-2` branch. `e` is deliberately left symbolic. No physical
mass, coupling strength, detector band, or observed QNM frequency is assigned
in this batch.

The source metric is represented as

```text
F(r) = f(r) + e P_r^(1)(r)/(5 r^6),       f(r)=1-2/r
N(r) = F(r) exp(2 e q(r)) + O(e^2)
q(r) = (7 eta/15 - 13/504)/r^6
```

with

```text
P_r^(1)(r) = ((22/(3r))-4) eta - 313/(756r) + 19/84.
```

Here `g_tt=-N` and `g_rr=1/F`.

## Controls

The script solves the photon-sphere condition `d(N/r^2)/dr=0` around the
Schwarzschild value `r_c=3`, then expands the geometric observables

```text
Omega_c = sqrt(N(r_c)/r_c^2)
lambda_c^2 = -F(r_c) r_c^2 [d^2(N/r^2)/dr^2]_(r_c) / 2.
```

It also solves `N(r_h)=0` around `r_h=2` and computes
`beta=4*pi/sqrt(N'(r_h) F'(r_h))`.

The exact first-order controls are expected to be

```text
delta r_c = (168 eta - 13) e / 612360
delta Omega_c / Omega_c0 = e / 1102248
delta lambda_c / lambda_c0 = -13 e / 5511240
delta r_h = (504 eta - 29) e / 241920
delta beta = -pi e / 30240.
```

The cancellation of `eta` from the two relative eikonal shifts is an
algebraic property of this published background branch. It is not evidence
for a universal quantum-gravity law: the calculation is first-order,
large-mass, local, state-independent, and uses a static background.

## Boundary

This is a geometric/eikonal benchmark, not a gravitational quasinormal-mode
calculation. It does not supply a retarded metric response, state dependence,
particle creation, finite-mass form factors in curved spacetime, or a
string/M-theory completion. A numerical value for `e` would require physical
normalization and a controlled source model that are intentionally outside
this batch. Therefore the report makes no new-physics claim.

## Reproducibility

```bash
python3 scripts/matyjasek_photon_sphere_controls.py --run
python3 scripts/matyjasek_photon_sphere_controls.py --verify
python3 -m unittest discover -s tests -p 'test_matyjasek_photon_sphere_controls.py' -v
```
