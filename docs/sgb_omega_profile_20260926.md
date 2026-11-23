# Coupled angular-velocity correction

## Construction

Retain the nullness and surface-gravity corrections. Define

```
E(u) = [H2(p,0)-H4(p,0)] - [H2(p,u)-H4(p,u)]
delta H2 = E(u)*f(r)
delta H1 = 2*K_H(u)*E(u)*f(r) + 2*Kprime_H(u)*E(u)*g(r)
f(r) = 3*p^2/r^2 - 2*p^3/r^3
g(r) = p^3/r^2 - p^4/r^3
```

p is the exact Kerr horizon for the saved spin; Kprime_H is the radial
derivative of the full Kerr K=gtphi^2/gphiphi factor at p. H3,H4 are unchanged.
The H2 horizon value correction makes H2-H4 constant at its equatorial value,
and hence makes the linear angular-velocity expression constant.

Since f(p)=1,f_r(p)=0,g(p)=0,g_r(p)=1, the changes in the nullness and
surface-gravity combinations cancel:

```
delta nullness = -2*K_H*E + K_H*2*E = 0
delta A1 = -2*Kprime_H*E + Kprime_H*2*E + K_H*0 = 0
```

Both radial profiles decay as1/r^2; previously fixed constant/inverse-r terms
are preserved. The axis H3-H4 condition is unchanged, including any pre-existing
defect. This is a correction to the evaluated representation, not a spectral refit.

## Residual scan

At the three tested angles, the corrected signed ingoing rr residual no longer
shows the previously observed inverse-square or inverse-distance growth over
offsets1e-7..1e-10. It approaches a nonzero plateau:

| u | rr at1e-7 | rr at1e-10 |
|---|---:|---:|
| .3 | 1.42860946e-6 | 1.42864521e-6 |
| .97 | 1.63567958e-5 | 1.63570252e-5 |
| .998 | -1.14861491e-4 | -1.14862345e-4 |

The rr component remains the largest ingoing covariant residual component
at these nine points. A plateau is NOT a vanishing residual, proof of a regular
exact solution, convergence result or physical discovery. Finite sampling can
miss slower-growing terms or problems elsewhere.

These controlled changes strongly support boundary-enforcement defects as the
cause of the previously observed dominant pole-like terms in this numerical
approximation. They do not establish any new gravitational effect.

## Checks

The coupled boundary-combination error is <=2.726e-107 at the exterior audit
angles. Direct mpmath differentiation of the omega correction checks all six
jets for both changed fields, including mixed derivatives, with maximum
discrepancy1.979e-92. Action linearity error<=8.101e-86.

On the same12 exterior probes, maximum scaled residual is4.32835936925e-7,
essentially unchanged from4.32835936973e-7 with the kappa correction alone.
The original uncorrected maximum was4.31784670524e-7. Maximum component-wise
scaled change from original is7.19834e-8; small changes in the maximum do not
imply small changes in every component.

90/110digit scans with steps1e-45/1e-55 agree exactly in saved50-digit
signed residual/metric/source strings. Both scan replays and the exterior
audit replay pass unchanged. These are internal cross-checks sharing tensor
helpers, not external independent review or metric qualification.

## Next batch

Stop treating smaller collocation constraint residuals as the sole target.
Test the coupled representation over a wider angular set and additional
near-horizon offsets, including fresh axis-adjacent points. Then compare
corrected solutions across radial/angular degrees and independent equation
weightings on a common holdout grid. The plateau must decrease consistently
before accepting the metric or proceeding to ringdown predictions. If it does
not, localize the finite residual and improve the global solve rather than
adding arbitrary local corrections to force selected samples to pass.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_omega_profile.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_omega_profile.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_omega_profile_audit.py
```

Each accepts `--verify`. Helper: `scripts/sgb_omega_profile.py`. Results and
input/code hashes: `data/derived/sgb-ingoing-omega-profile-v1`. A jq comparison
of corresponding u/offset/signed_rr/metric_rr/source_rr fields returned true
across precisions. All previous variants, including failures, remain intact.
