# Infinity Boundary Causal Control

## Question and method

Does finite leakage of the leading infinity conditions explain the far-field
equation residual of the retained spinning scalar-Gauss-Bonnet fit?

No coefficients were refitted. Both arms retain the prior nullness, surface
gravity and angular velocity corrections. Treatment adds analytic profiles
that cancel the measured infinity value and constrained slope defects, fixing
the constant H3 mode. With q=x/(rp/r_horizon), the profiles are
f=1-3q^2+2q^3 and g=x(1-q)^2. Both have zero value and first derivative
at the true horizon. H2's unconstrained infinity slope stays unchanged.

The profile audit checks symbolic endpoint identities, seven infinity
constraints and their first two angular derivatives, and all 24 field jets
against direct differentiation. Degrees 22/26/30 pass at 100 digits; replay
passes. The projection does not preserve exact axis regularity: the degree30
sampled H3-H4 defect at x=.5 changes from 8.59e-17 to 2.48e-13.

## Frozen Degree30 Result

Twelve prescribed probes: x=.03,.003,.0003,.239,.769,.9993 and
u=.9346353082573287,.997. Residuals use the existing frame_r4 scaling,
not an invariant norm or a horizon-regular tetrad.

At u=.9346353082573287:

| x | Prior corrected residual | With infinity projection |
| --- | --- | --- |
| .03 | 1.09927e-7 | 8.36256e-7 |
| .003 | 5.52909e-5 | 2.41736e-5 |
| .0003 | 7.26542e-3 | 3.89978e-5 |
| .239 | 2.55926e-8 | 3.52242e-8 |
| .769 | 9.37250e-9 | 9.41532e-9 |
| .9993 | 5.33057e-8 | 5.33078e-8 |

At u=.997, the farthest residual falls from 6.30278e-4 to 3.69203e-6,
while x=.03 worsens from 1.24328e-8 to 9.77537e-8.

Independent precision settings (90/110 decimal digits, complex steps
1e-45/1e-55) agree exactly in all saved 40-significant-digit baseline,
treatment and change vectors. All six overlapping baseline maxima equal
the previous far-field scan. These are same-implementation checks, not
independent scientific validation. Linearity checks pass below 1e-55.
The complete 90-digit control replay also passes. The 110-digit initial run
is complete and precision-compared; its separate replay was not run this batch.

## Interpretation and next action

Removing the measured infinity defects reduces the farthest sampled scaled
residual about 186-fold at the first angle and 171-fold at the second.
This supports a boundary-leakage contribution, but does not establish the
asymptotic limit or isolate value versus slope leakage. Closer residuals
worsen. Preserving horizon values and slopes does not preserve the field
equations, which also involve second derivatives.

Do not adopt this projection as a qualified metric. Next: construct an
infinity-exact representation within the solve, audit its compatibility with
axis and horizon constraints, then repeat fixed-coverage radial convergence
and numerical replay tests using unchanged weights. Preserve all prior fits
and failed replays. No ringdown prediction, convergence or new physics.

## Reproduction

Scripts: `sgb_infinity_profile.py`, `sgb_infinity_profile_audit.py`,
`sgb_infinity_control.py`, `sgb_infinity_control_check.py`, all under `scripts/`.
Artifacts: `data/derived/sgb-infinity-profile-audit-v1/` and
`data/derived/sgb-infinity-control-v1/`. Reports retain source/input hashes.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_infinity_profile_audit.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_infinity_control.py --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_infinity_control.py --digits 110 --verify
python3 scripts/sgb_infinity_control_check.py
```

The original runs used the same commands without --verify. Initial control
reports are exclusive-create to prevent overwriting previous evidence.
