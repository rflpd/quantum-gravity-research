# Surface-gravity slope correction

## Controlled construction

Retain the decaying nullness correction and add only an H1 radial-slope term:

```
H1_new = H1 + D(u)*f(r) + S(u)*g(r)
f(r) = 3*p^2/r^2 - 2*p^3/r^3
g(r) = p^3/r^2 - p^4/r^3
S(u) = 2*Sigma_H(u)/p * (kappa1(u)-kappa1(0))
```

p is the exact Kerr root for the saved spin; kappa1 is the existing linear
surface-gravity expression evaluated from frozen horizon jets. The equatorial
value remains free. Symbolically, g(p)=0, g_r(p)=1, and g and r*g vanish at
infinity. Thus this term leaves horizon nullness and constant/inverse-r
asymptotics unchanged. Since delta kappa1=-p*delta H1_r/(2*Sigma_H), the sign
and normalization above set that expression to its equatorial value.

The symbolic identity and numerical cancellation are checked. This does not
establish a genuine constant-surface-gravity Killing horizon: angular-velocity
defects and residual field equations still need attention. The stored spectral
fit is not modified; these are analytic corrections evaluated at high precision.

## Near-horizon result

At exact-root offset1e-10:

| u | Nullness-only signed rr | Nullness plus kappa signed rr |
|---|---:|---:|
| .3 | -.0918605 | -.000398273 |
| .97 | -.124350 | .0000372230 |
| .998 | .561226 | -.000121695 |

The magnitudes decrease by approximately231,3341 and4612 respectively.
This strongly supports surface-gravity enforcement error as a major contributor
to the residual remaining after the nullness correction. It does not remove
all growth: at u=.3 the residual goes from1.02891e-6 at1e-7 to-3.85415e-5
at1e-9 and-3.98273e-4 at1e-10. Small finite-offset values can reflect cancellation.
Do not infer bounded residuals or convergence from the improvement factors.

## Exterior and verification

Use the same12 exterior probes as the nullness-only control, recomputing the
source and action at90digits. The maximum scaled residual is4.32836e-7,
versus4.32786e-7 for nullness-only and4.31785e-7 for the original fit.
The increment over nullness-only is about0.012%; the total increase over the
original is about0.24%. Maximum component-wise scaled change from the original
is7.19831e-8. These maxima do not imply uniform component-level improvement.

Profile-jet differentiation error<=3.572e-102; action-linearity discrepancy
<=8.166e-86. The enforced kappa expression matches its reference to working
precision at the audit points. Nine-point near-horizon scans at90/110digits,
with complex steps1e-45/1e-55, agree in saved50-digit residual/metric/source
strings. Both scan replays and the exterior/profile replay pass unchanged.
Checks share the tensor implementation; no external review or physical
qualification is claimed.

## Next test

Test angular-velocity enforcement next, while preserving both achieved horizon
conditions and decay. Derive the coupled corrections before applying them:
changing H2 or H4 also changes the nullness and kappa combinations. Quantify
the remaining simple-pole term across more angles and smaller offsets. If a
fully boundary-preserving representation removes the poles, require fresh
global convergence tests rather than interpreting successful local cancellation
as a solution. Retain all numerical failures and no-new-physics classification.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_kappa_profile.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_kappa_profile.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_kappa_profile_audit.py
```

Each command accepts `--verify`. Helper: `scripts/sgb_kappa_profile.py`.
Reports with hashes: `data/derived/sgb-ingoing-kappa-profile-v1`.
The exact saved-string cross-precision comparison used jq on corresponding
u/offset/signed_rr/metric_rr/source_rr fields and returned true. Prior variants
remain untouched.
