# Boundary-profile operator contract

## Symbolic audit

Using generic horizon field values/first radial derivatives and reference
kappa/omega, symbolic substitution gives corrected quantities exactly
(nullness,kappa,omega)=(0,kref,wref). The correction is homogeneous linear
in the field and its reference data. The reference values at u=0 are preserved;
therefore reapplication has zero defects and compliant fields are unchanged.

For f=3p^2/r^2-2p^3/r^3 and g=p^3/r^2-p^4/r^3:
f(p)=1,f_r(p)=0,g(p)=0,g_r(p)=1. Both decay as O(r^-2), so the correction
preserves constant and inverse-radius terms in H1/H2. H3/H4 are unchanged,
preserving an existing H3=H4axis relation. This is not a complete ADM-charge or
global regularity proof. Smooth/parity-compatible input is still required.

## Independent production-jet comparison

At rational spin a=3/5,exact horizon p=9/5,construct a nontrivial rational test
field and its correction symbolically. Independently differentiate all24jets
and compare with the production profiles/correction at12radius/angle points,
including the horizon. The maximum relative difference is7.490523859617409e-81.

Strict50digit equality across80/100digits FAILED at5entries whose symbolic
values are exactly zero. At100digits the calculation returns tails of order
1e-102..1e-101. All other entries match. Full reconstruction reproduces that
failure exactly. The original failed report is retained, not overwritten.

## Supplemental exact-zero controls

`sgb_boundary_profile_zero_controls.py` proves the5specific identities:
H2_r and H2_ru vanish at r=p because f_r(p)=0; H1_r vanishes at r=p,u=0
because the slope and omega defects vanish at the reference angle. The script
checks every other numerical entry still matches and bounds only these
certified-zero tails below1e-70. All controls and their replay pass.
This is a supplemental, explicitly scoped check, not conversion of the original
raw contract failure into a pass or a generic tolerance mask.

## Reproduction

```bash
python3 scripts/sgb_boundary_profile_contract.py
python3 scripts/sgb_boundary_profile_contract.py --verify
python3 scripts/sgb_boundary_profile_zero_controls.py
python3 scripts/sgb_boundary_profile_zero_controls.py --verify
```

Exit statuses1,1,0,0. The first two complete and retain/reproduce the failed
strict comparison. Artifacts in `data/derived/sgb-boundary-profile-contract-v1/`
and `data/derived/sgb-boundary-profile-zero-controls-v1/`. All exact expressions,
precision pairs, zero controls and provenance are local. No physics source or
fit was modified.

## Next

Before composing the operator with a global basis, create a separately versioned
numerically stable evaluation of the radial profiles: factor f_r and g to expose
their exact zero at r=p rather than subtracting nearly equal terms. Verify
symbolic equivalence and rerun the same production-jet checks. Keep the old
implementation/artifacts intact. Then test the composition on the unchanged
known-field source, with boundary identities and global residuals separately
checked. No qualified metric or new physics;reserved24points untouched.
