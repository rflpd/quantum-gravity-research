# Explicit leading cap scalar constraint representative

## Exact particular solution

The finite-cap trace obstruction has an explicit local particular
response; it need not first be treated by introducing a new scalar
Green function. This does not choose the physical gravitational inverse.
Keep the fixed minimally coupled mass m^2=-3/4 and define

```text
S_ell = -sqrt(2) integral_caps J(b) L_ell,b^2
T_ell,ab = -sqrt(2) integral_caps J(b) B_ab[L_ell,b].
```

All products are same-cap bilinears, not modulus squares. At the leading
source order each L solves KG. Therefore, with tau=tr T,

```text
Box(L^2) = 2(grad L)^2 - 3 L^2/2
tr B[L] = -(Box-3)L^2/4
tau_ell = -(Box-3)S_ell/4.
```

For h_conf,ab=2 psi g_ab, our Einstein convention gives

```text
E_ab[h_conf] = -Hess_ab psi + g_ab Box psi - 2 g_ab psi
tr E[h_conf] = 2(Box-3)psi.
```

Thus psi=-pi*G*S_ell is a particular trace solution. The special
unsmoothed kernel square obeys (Box-3)K_b^2=0, so the representative

```text
psi_delta = -pi*G*(S_ell-S_0)
(Box-3)psi_delta = 4*pi*G*tau_ell
```

is another exact trace solution and vanishes as ell goes to zero on
fixed bulk compacts. The established smooth product convergence gives
psi_delta=O(ell^2) in every fixed local C^k norm. This is an analytic
consequence of the cap bound, not a fitted convergence exponent.

## Required paired tensor change

Both T_ell and E[h_conf] are conserved. Hence

```text
T_rem,ab = T_ell,ab - E_ab[2 psi_delta g]/(8*pi*G)
```

is conserved and traceless. This defines a source for the remaining
tensor equation, not a solution of that equation or proof of global TT
gauge admissibility.

Crucially, a scalar-homogeneous subtraction is NOT generally an
Einstein-homogeneous metric addition. Put H_ab[f]=Hess_ab f-g_ab f.
Since (Box-3)S_0=0,

```text
E_ab[2*pi*G*S_0*g] = -pi*G*H_ab[S_0].
```

This is generally nonzero, though TT. Switching between psi=-pi*G*S_ell
and psi_delta therefore changes T_rem by +H[S_0]/8. The corresponding
tensor response must change with it. Keeping a previously chosen tensor
solution unchanged would fail the full Einstein equation.

For a chosen baseline h_0 solving E[h_0]=8*pi*G*T_0, the remaining task
can be stated without silently replacing the source:

```text
Delta T_TT = T_ell-T_0-E[2 psi_delta g]/(8*pi*G)
E[h_correction] = 8*pi*G*Delta T_TT
h_ell = h_0 + 2 psi_delta g + h_correction.
```

Delta T_TT is conserved, traceless and locally O(ell^2). Its physical
inverse and global/modular bounds remain unproved. Boundary conditions
on h_correction must also compensate any boundary data of h_conf;
separately imposing arbitrary conditions on both pieces is unjustified.
No improved stress tensor or changed scalar coupling is being adopted.

## Independent numerical differential check

The script computes psi_delta directly by smearing scalar legs and
subtracting their zero-heat squares BEFORE source integration. It then
applies central finite differences to the resulting function, using
Box=z^2*(-partial_t^2+partial_z^2+partial_x^2)-z*partial_z.
The target is 4*pi times the separately implemented canonical trace.

At ell=.02, finest-step relative equation residuals are 2.896e-7 and
1.494e-6 at (t,z,x)=(0,.2,.1), (.15,.2,.1), improving on the coarser
step. Source refinement is at most 1.127e-6 and Hermite refinement at
most 4.188e-8. Values of psi_delta at ell=.04,.02,.01, G=1:

```text
(0,.2,.1):   +7.85760283e-6, +1.92952990e-6, +4.79976903e-7
(.15,.2,.1): -1.48273641e-6, -3.53062308e-7, -8.70996082e-8
```

Four gates and three focused tests pass. Tests include the exact trace
product identity, unsmoothed homogeneous equation, and subtraction.
These checks do not verify an entropy coefficient or a horizon integral.

## Reproduction and internal review

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_constraint.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_constraint.py
```

Report: data/derived/holographic-bulk-cap-constraint-v1/report.json
SHA256: 46b5d7d55f91e5ee54ec81e50ee040108b6548d7a1326327d9a0ab496fb01846.
Full replay matches, including six input hashes. No thresholds were
changed after running. All production and verification sessions finished.

Schrodinger (01a135e3-9f75-78b1-ada3-3d4a2b4b53ae) independently
challenged the algebra and conservation without editing or performing
the production verification. The review agreed and identified the
nonzero Einstein response of the scalar-homogeneous subtraction; that
qualification is incorporated above. This is internal review only.

Next: apply the boundary/state-selected tensor inverse to Delta T_TT,
with the conformal component's boundary data included, and control the
modular endpoint. The particular response does not select a homogeneous
metric, physical contour, global gauge or actual QES surface term.
