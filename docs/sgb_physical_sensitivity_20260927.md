# Corrected Physical Fit Sensitivity

Previous goal turn: progress, checking horizon-functional normalization with
symbolic and known static controls. This batch tests sensitivity of the current
corrected baseline matrix, not the rejected older weak-mode designs. Heavy-field
closure unchanged; no new physics or independent physical validation.

## Frozen Matrix Audit

Protocol `docs/sgb_physical_sensitivity_protocol.json` preceded computation.
Use economic QR then gesdd SVD of R; no normal equations. Matrix18504x1543,
unchanged binary64 corrected design. Retain the three smallest singular pairs
in ascending order, with deterministic common sign from the largest right-vector
entry. Recompute both pair residuals using the original matrix in longdouble.

Build80942 and full fresh replay25825 exited0, with exact array/report equality.
One numerical thread was observed for factorization. No fit, cutoff, weight or
resolution changes. The design condition number in its scaled solver coordinates
is 36902244.2231395; sigma_max=15.860929443107105.

| Direction | Singular value | Forward residual / sigma | Adjoint residual / sigma |
| --- | --- | --- | --- |
| 0 | 4.29809345665e-7 | 4.23356e-8 | 1.05362e-9 |
| 1 | 7.16389281201e-6 | 5.74929e-10 | 6.31981e-11 |
| 2 | 1.03109450323e-5 | 3.62944e-10 | 3.81253e-11 |

All pass frozen pair-residual/sigma_max1e-12 and orthogonality1e-10 gates.
All pass the separate resolved-direction flag (pair residual/sigma1e-3).
Left/right Gram deviations are2.8511e-15/7.3059e-16. These are numerical
diagnostics, not rigorous certified singular-value enclosures.

## Horizon Responses

New `scripts/sgb_physical_horizon_sensitivity.py` recovers the same three right
vectors through the frozen map and exact stored normalization ratios. All4776
parameters agree70digits at100/120digits; no80digit working-precision mismatches.
It applies the corrected native field construction and evaluates equatorial
horizon responses at100/120digits with40digit agreement. Null/reference checks
pass1e-70. Thirty-two recovery workers configured. Build81798 and full fresh
replay18647 exit0. No fit or new physical source is used to tune the directions.

For normalized Av_i=sigma_i*u_i, a weighted input perturbation epsilon*u_i
produces the ideal frozen-matrix solution change epsilon*v_i/sigma_i. The
table lists output(v_i)/sigma_i, with approximate singular-pair qualifications
above. Omega1 includes the Kerr prefactor, while c is an implementation
asymptotic parameter, not physical charge.

| Direction | c gain | kappa1 gain | Omega1 gain |
| --- | --- | --- | --- |
| 0 | 101441.5921 | 3823.0711 | -10311.1130 |
| 1 | -684.7256 | -378.3175 | -253.6400 |
| 2 | -1057.3655 | -114.0093 | 328.4963 |

These are directional sensitivities per unit weighted-RHS L2 perturbation,
not actual uncertainty sizes or physical noise amplitudes. Only three
directions are examined, so this is not a full output worst-case bound.
The generic matrix condition number is coordinate/weight dependent and cannot
be read as a relative error in a physical observable. None of these directions
is established as a continuum homogeneous solution, gauge mode or new mode.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_physical_sensitivity.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_physical_horizon_sensitivity.py --verify
```

Initial runs omitted `--verify`; outputs are create-only. QR/SVD replay retains
failed arrays if exact equality fails; no such failure occurred here.
SHA256:

```text
SVD script 2a5551be10038a732d61e1c269938958e3a8017215b87bde6441e730304a58cc
SVD report 710772109e6e50a5fb1e07ccda00b6c626ea112369b5deda88b1eab52786bc00
SVD archive a87d25ce27583ec0aa2c1b0e24725ef74c14d2aad1686cd24157be7c1e57691a
horizon response script 5a8b78abefc407a271766f2d77b3977a046f74694956a91dd97971f91845629d
horizon response report 546625bc28db722304301f191c59ea4948188c829b4e77bfa3e41d8dab53ea85
```

## Next Error-Budget Test

Measure actual defects before inferring error bars. First compare the full
stored weighted RHS against high-precision weighting of the retained decimal
physical source, keeping source, scale and normalization rounding separate.
Project that measured defect onto the three retained left vectors and compute
their signed horizon contributions; do not substitute the scalar PDE remainder
for a source-error bound. The remaining scalar truncation is not measured by
this source-rounding calculation.

Then assess the frozen matrix action versus native high-precision action of
the actual recovered corrected fit at matching binary64 training coordinates,
with unchanged weighting. Separate solve residual, source/weight rounding and
operator-action defects. Only a full-row defect supports a projection onto
these left vectors; selected-row tests alone cannot supply that projection.
Do not compare differently normalized training/off-grid maxima as the same
quantity. Retained synthetic refinement failures caution against blindly
improving stationarity. Reserved24 untouched; no observable export or new
physics claim is justified by this batch.
