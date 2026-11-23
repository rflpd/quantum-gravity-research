# Attribution of the leading ingoing residual

## Exact-root control

The previous scan measured offsets from the stored binary64 horizon radius.
The new control uses r=1+sqrt(1-a^2)+epsilon at high precision, with a equal
to the same binary64 spin .85. The compactification radius in x=rp/r and
all saved metric/scalar coefficients stay unchanged. Eighteen points cover
three angles and offsets1e-5..1e-10. The inverse-square behavior persists;
epsilon^3 R_rr decreases rather than approaching a nonzero constant on this scan.
This rules out the stored-radius shift as the explanation for the observed
leading behavior at these finite offsets, not every conceivable asymptotic term.

## Targeted subtraction

At the exact root p, define the horizon-nullness defect

```
D(u) = -H1(p,u) + K_H(u)*(2*H2(p,u)-H4(p,u))
K_H(u) = a^2*(1-u^2)/(p^2+a^2*u^2)
```

Evaluate D, D_u and D_uu directly from the frozen spectral coefficients at
high precision. Then evaluate the same residual after adding D(u) to H1,
with zero radial derivatives. This cancels the nullness defect and its first
two angular derivatives at the horizon. It leaves the scalar source unchanged.
The correction is radially constant and is NOT an asymptotically admissible
global solution. This is a local attribution experiment, not a metric refit.

## Results at epsilon=1e-10

| u | Original signed rr | Corrected signed rr | Absolute remaining fraction |
|---|---:|---:|---:|
| .3 | -5.16243e7 | -.0918605 | 1.77940e-9 |
| .97 | -1.70179e7 | -.124350 | 7.30700e-9 |
| .998 | -3.36557e7 | .561226 | 1.66755e-8 |

The removed epsilon^2-scaled contributions are approximately -5.16243e-13,
-1.70179e-13 and -3.36557e-13, matching the previously identified leading
coefficients. The corrections D themselves are about3.35e-16,6.17e-16 and
1.65e-15, while their second angular derivatives reach6.47e-12 in magnitude.
Tiny function-value errors therefore cannot be assessed without derivatives
and the coordinate transformation.

After correction, epsilon R_rr approaches approximately -9.186e-12,
-1.244e-11 and5.612e-11 over the tested smallest offsets. Thus a weaker
inverse-distance behavior remains: cancellation of the leading contribution
does NOT make the residual bounded or establish horizon regularity.

## Verification and interpretation

Both experiments were run at90/110digits with complex steps1e-45/1e-55.
Saved50-significant-digit signed rr, metric and source values agree across
those settings. Transformation checks are <=1.309e-70 at90digits and
<=6.425e-91 at110digits. All four scan replays and the attribution replay pass
unchanged checks. Source strings match exactly before/after subtraction.

This strongly attributes the dominant observed inverse-square residual to
the nullness defect of the saved numerical approximation. It is not a new
physical effect, external independent validation, or a proof for all angles.
The tests share tensor helpers and use only three angles. They do not replace
an analytic leading-coefficient derivation or global convergence tests.

## Next batch

Test a horizon-nullness correction with a radial profile that preserves the
required infinity values and leading decay, instead of the radially constant
diagnostic profile. Verify its horizon value and radial derivative analytically.
Then isolate the remaining inverse-distance coefficient, checking surface
gravity/rotation angular defects before further fitting. Preserve all physical
boundary conditions and rerun fresh interior/corner tests before accepting any
corrected metric representation. An algebraically regular representation may
be preferable to attempting ever-smaller binary64 collocation errors.

## Reproduction and provenance

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_exact_root.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_exact_root.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_nullness_subtraction.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_nullness_subtraction.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nullness_attribution.py
```

Each command accepts `--verify`. Reports and hashes are in
`data/derived/sgb-ingoing-exact-root-v1` and
`data/derived/sgb-ingoing-nullness-subtraction-v1`. Existing fits and earlier
failed diagnostics were not altered or deleted.
