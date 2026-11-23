# Decaying horizon-nullness correction

## Construction

Keep the fitted coefficients frozen and evaluate

```
H1_corrected(r,u) = H1(r,u) + D(u)*f(r)
f(r) = 3*p^2/r^2 - 2*p^3/r^3
```

Here p is the exact Kerr root for the saved binary64 spin, and D is the
horizon-nullness defect defined in the preceding attribution report.
Symbolic checks establish f(p)=1, f_r(p)=0, f(infinity)=0 and
lim(r*f(r),r->infinity)=0. Thus this correction removes the nullness defect
without changing H1's horizon radial derivative or its constant/inverse-r
asymptotic terms. Other fields are unchanged. This is an evaluated analytic
correction, not a new binary64 spectral fit or a complete boundary certificate.

`sgb_nullness_profile.py` implements all six correction jets, including mixed
derivatives. Independent mpmath differentiation checks the profile and angular
defect derivatives. Maximum recorded profile-jet discrepancy is5.560e-104.

## Horizon scan

Repeat the nine-point exact-root scan at u=.3,.97,.998 and offsets1e-7,1e-9,1e-10.
At1e-10, corrected signed rr residuals are -.09186048,-.12435007,.56122558,
essentially the same leading behavior as the radially constant diagnostic.
The inverse-square contribution remains strongly suppressed, while a weaker
inverse-distance contribution remains. Do not infer bounded residuals.

The90/110digit runs with complex steps1e-45/1e-55 agree exactly in their saved
50-significant-digit signed residual, metric-response and source strings.
Transformation checks remain <=1.309e-70 and<=6.425e-91 respectively.

## Fresh exterior probes

Twelve fresh probes use x=.071,.283,.571,.813,.987,.9991 crossed with
u=.217,.887. Recompute the source and metric response at90digits, not using
cached double operators. Compare baseline, corrected response, and the response
to the correction alone. Linearity discrepancy is at most7.732e-86.

The largest r^4-frame-scaled residual changes from4.31785e-7 to4.32786e-7,
an increase of about0.23%. This does NOT mean every component changes by0.23%:
the largest component-wise scaled change is6.85395e-8 at x=.9991,u=.887.
Farther out (x<=.813), maximum scaled changes are at most7.202e-12.
Retain the worsening results; these probes are not a convergence proof.
Frame scaling is not an exact near-horizon tetrad or invariant norm.

## Decision

The leading-error correction can be given the required decay without losing
its near-horizon effect. It does not cure the remaining simple-pole behavior,
and its effect on the equations is not zero. Do not promote it to a qualified
metric, compute physical ringdown claims from it, or call it new physics.

Next isolate the simple-pole term: test whether the angular surface-gravity
defect predicts it, using a correction with zero horizon value and controlled
radial derivative that also decays at infinity. Preserve the successful nullness
condition. If that does not account for the term, test angular-velocity defects
and derive the regularity conditions directly. Require wider angular coverage,
fresh holdouts and degree convergence before physical use.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_nullness_profile.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_nullness_profile.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nullness_profile_audit.py
```

Each accepts `--verify`; all three replays passed unchanged checks. A jq
comparison of the two scans' u/offset/signed_rr/metric_rr/source_rr fields also
returned true. Outputs and code/input hashes are in
`data/derived/sgb-ingoing-nullness-profile-v1`. Previous variants are untouched.
