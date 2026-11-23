# Nonzero Boundary Target Pilot

## Motivation And Terminology

The preceding non-polynomial comparison was concrete approximation evidence,
but its target had c=0 and vanishing horizon data. Inspection of the existing
field layout and correction confirms that the correction preserves reference
kappa/omega functionals instead of forcing both to zero. A new target should
exercise those supported nonzero reference values.

Here c means the implementation's asymptotic coefficient parameter. Earlier
planning shorthand called it a charge; it is NOT established electric charge
or an independently derived ADM charge. Likewise kappa/omega here name the
existing linearized boundary functionals, not absolute measured surface
gravity/angular velocity. No physical-charge interpretation is inferred.

## Frozen Independent Target

`docs/sgb_nonzero_boundary_target_protocol.json` was written before evaluation.
Let a be exact binary64 0.85 and R=1+sqrt(1-a^2), the true horizon. Set c=1 and
k=1/10. Define z=R/r, Sigma_R=R^2+a^2*u^2 and:

```text
f = z^2 (3-2z)
g = R z^2 (1-z)
S = -c/R^2 - Sigma_R [(R-1)c(1-1/R)/(2R^2) + 2k/R]
H1 = -c/r + (c/R)f + Sg
H3 = c(1-1/r)
H2 = [H3 - 2c(1-R/r)^2]/2
H4 = H3
```

This closed-form field is specified without fitting source equations, projecting
coefficients or invoking the production boundary-correction routine. The radial
Hermite profiles f/g are explicit in the formula. Their presence is not an
independent validation of the correction machinery by itself.

## Exact Algebraic Checks

Using a^2=R(2-R), symbolic differentiation verifies:

- Native null functional is exactly zero at r=R.
- Native kappa functional is exactly k, independent of u.
- Native omega functional is exactly -c(R-1)/(2R), independent of u.
- H4=H3 identically, including both symmetry axes.
- Infinity limits: r H1 -> -c; H2 -> -c/2; H3 -> c;
  r(H3-c) -> -c.
- After subtracting the prescribed c terms and factoring x^2,x,x^2, the
  A/B/C/E blocks are polynomials in x=p/r and u, with C=E=0. The report retains
  the actual block expressions, not only a pass flag.

These establish compatibility with the unfitted field-coordinate layout and
the intended true-horizon identities. They do NOT prove exact membership of
the rounded constrained map, whose legacy constraints use rounded p. This
representation distinction must remain explicit during the later fit.

## Numerical Checks

Independent mpmath differentiation supplies24 field jets to the existing native
horizon functionals at u=-1,-0.731,0,0.119,0.9917,1. At both100 and120 digits,
all three functional errors satisfy the preselected absolute1e-80 gate. The
nonzero functionals agree at40 serialized digits at every angle:

```text
kappa = 0.1
omega = -0.1725139706869459885985316708159247318268
```

Build and full symbolic/numerical replay both exit0, matching the complete
report. The six angles include axes for the scalar boundary functionals;
this does not imply that singular-coordinate metric source evaluations can
be performed at the axes without a separate regularity treatment.

This particular target links omega to c. It is not a proof of independent
control over all boundary constants or general boundary completeness.

## Artifacts

`scripts/sgb_nonzero_boundary_target.py` defines the unfitted closed-form field.
`scripts/sgb_nonzero_boundary_pilot.py` performs symbolic and numeric checks.
Report: `data/derived/sgb-nonzero-boundary-pilot-v1/report.json`.
SHA256:
`5b5ecf58c9639a25be174b1d25d34cba5afb3f206b80082d8100bc6f1a173302`.
Source/input hashes and all angle/precision errors are retained. No previous
scripts or results were changed.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_pilot.py --verify
```

## Next Batch

Build a small independently differentiated metric-source pilot. Unlike the
previous rational target, coefficients involve the algebraic true R. Do NOT
replace it with rounded p to fit the existing Fraction-only tangent code.
One exact route is to split metric derivatives into rational coefficients of
1 and sqrt(1-a^2), apply the rational tangent operator to each part, and
recombine using linearity. Verify the decomposition by exact symbolic
reconstruction and compare its sources to high-precision production evaluation
before constructing a full cache or solving.

No source has been evaluated or fit for this target yet. This is manufactured
test construction, not a physical black-hole prediction, new physics or a
GR/quantum bridge.
