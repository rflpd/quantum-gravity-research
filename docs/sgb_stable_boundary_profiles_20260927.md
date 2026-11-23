# Stable radial boundary profiles

## Implementation

New module:`scripts/sgb_stable_boundary_profiles.py`. With z=p/r, evaluate
the existing radial functions and derivatives in factored form:

```text
f   = z^2 (3-2z)
f_r = -6 z^2 (1-z)/r
f_rr = 6 z^2 (3-4z)/r^2
g   = p z^2 (1-z)
g_r = z^3 (3z-2)
g_rr = 6 z^3 (1-2z)/r
```

All6expressions are symbolically identical to the previous formulas. The zero
factors in f_r and g are explicit, so their horizon zeros no longer result from
subtracting equal floating terms. The correction composition is unchanged.
Old production modules and all prior artifacts are untouched.

## Checks and retained failures

The same12rational-field known-answer cases were evaluated at80/100digits.
The first stable checker reports failure only because unchanged H3/H4 zero
entries serialized as integer `0` rather than floating `0.0`. Its report remains
in `sgb-stable-boundary-profile-check-v1`. The5previous cancellation tails are
absent from these stable results.

The v2checker converts every numeric output to mpf before serialization,
without thresholding or replacing nonzero numbers. All24jets at all12points
then agree with the independent symbolic reference at50digits at both working
precisions. Horizon identities f=1,f_r=0,g=0,g_r=1 hold exactly in the tested
arithmetic. Full v2replay recomputes allcases and symbolic equivalence and
matches the report exactly. Masked entries:0.

## Reproduction

```bash
python3 scripts/sgb_stable_boundary_profile_check.py
python3 scripts/sgb_stable_boundary_profile_check_v2.py
python3 scripts/sgb_stable_boundary_profile_check_v2.py --verify
```

Exit statuses1,0,0. First failure is retained serialization mismatch, not an
unreported numerical discrepancy. The older unfactored numerical cancellation
failure and its exact-zero controls are also retained unchanged.

Artifacts:`data/derived/sgb-stable-boundary-profile-check-v1/` and
`data/derived/sgb-stable-boundary-profile-check-v2/`, including all precision
arrays, expected values and provenance. No existing fit or source was changed.

## Next

Compose the stable operator with the native constrained-basis evaluation in a
separate benchmark path. Verify boundary identities and fresh equation actions
for a bounded set of basis directions before constructing a full design. Keep
exact target, projected target and fitted outputs separate. The eventual refit
must use the unchanged independently generated artificial source, not A*z.
This implementation check does not establish global matrix conditioning,
fit convergence, physical accuracy or complete charge preservation.24reserved
physical-validation points remain untouched. No new physics.
