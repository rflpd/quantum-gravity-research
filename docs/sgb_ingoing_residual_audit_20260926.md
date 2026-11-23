# Ingoing Residual Scan

## Method

Evaluate the saved radial18/26, angular26 r^4 fits at70 decimal digits, with
high-precision polynomial recurrences, tensor action and source contractions.
Use offsets r-r_plus=0.01,0.003,0.001,0.0003,0.0001 and u=0.3,0.97,0.998.
The compactification radius remains the saved binary64 value, converted to mp;
the last-bit mismatch from the exact Kerr root is not corrected in coefficients.

Let E_mu^nu=delta R_mu^nu-S_mu^nu. Lower its second index with background Kerr
g, then transform the covariant tensor using x_old=(t,r,u,phi) and
x_new=(v,r,theta,psi):

    dt = dv-(r^2+a^2)/Delta dr
    dphi = dpsi-a/Delta dr
    du = -sin(theta) dtheta
    E_new_cov = J^T * (E_mixed*g) * J.

Only the background Jacobian is needed at first perturbative order because the
zeroth-order residual vanishes. A first-order correction to the chart multiplies
that zero background tensor. This is not an attempt to transform the metric
perturbation itself using only the background Jacobian.

Independently check J^T*g*J against the known finite ingoing Kerr metric with
g_vr=1, g_rr=0 and g_rpsi=-a*sin(theta)^2. Check residual round-trip and trace
invariance. Maximum discrepancy across these checks:2.225e-63.

## Results

Dominant ingoing covariant residual magnitude (the rr component throughout
this scan):

| u / radial degree | Offset0.001 | Offset0.0003 | Offset0.0001 |
| --- | ---: | ---: | ---: |
| .3 /18 | 9.275e-5 | 9.867e-5 | 1.084e-4 |
| .3 /26 | 4.038e-5 | 5.144e-5 | 1.157e-4 |
| .97 /18 | 0.002614 | 0.01404 | 0.11389 |
| .97 /26 | 0.01720 | 0.18104 | 1.62066 |
| .998 /18 | 0.005852 | 0.03077 | 0.24847 |
| .998 /26 | 0.03745 | 0.40156 | 3.60159 |

The near-polar degree26 values are consistent over these finite offsets with
approximately inverse-square growth. This is NOT a proven limiting exponent,
a singularity of an exact solution, or evidence of a new physical effect.
The angular dependence is substantial; the midlatitude residual is much smaller.

Covariant component maxima in different charts have different meanings and
units. Do not compare these magnitudes directly to the earlier r^4-frame maxima
as if they were invariant error norms. The useful observation is continued
growth at fixed regular chart/angle as the offset shrinks, not the absolute
change of a coordinate-component maximum under transformation.

## Decision And Next

The apparent corner failure is not removed by the background ingoing coordinate
transformation. High precision and exact transformation regressions support
that statement at the sampled offsets. No metric is qualified.

Next inspect horizon nullness, angular velocity, surface gravity and their
angular derivatives directly from the saved coefficients at high precision.
The fits satisfy normalized sampled boundary rows only to finite precision;
tiny coefficient/constraint leakage can be amplified by horizon poles. Derive
the leading residual Laurent coefficients and distinguish such leakage from
missing regularity/field-equation conditions before claiming a genuine
divergence or choosing another spectral resolution. Preserve both possibilities.

## Reproduction

`env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_ingoing_residual_audit.py --verify`

All30 full ingoing residual matrices, locations and hashes are in
`data/derived/sgb-ingoing-residual-audit-v1/report.json`. High-precision
transformation assertions run independently of the numerical replay comparator.
No new physics or observational inference.
