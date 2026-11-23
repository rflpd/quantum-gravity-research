# Next gate: full two-invariant magnetic response

The known plane-wave calibration branch is closed. The new strong-field
lead survived a background calculation but failed a missing-invariant
response audit. This is a concrete change in strategy: start from the full
constitutive Hessian, not an S-only beta matrix or an increased scan size.

## Immediate work

1. Derive a convention map to the retained Nomura/Yoshida2111.06273v2
   general type-I matrix, Eqs.9-14. Their action has minus L; ours has a
   positive loop correction added to minus Maxwell. Fcal=S_canonical/4,
   Gcal=P_canonical/4; do not confuse magnetic charge q with loop charge q.
   Keep both metric/electromagnetic variables and canonical normalization.
2. Verify the local constitutive identification before radial integration:
   `L_F=1+delta_epsilon_S_only` and
   `L_F-2Fcal L_GG=1+delta_epsilon_parallel` in the same canonical field
   convention. Their angular potential has the factor
   `L_F/(L_F-2Fcal L_GG)`. This is an analytic candidate map to verify,
   not yet an implemented master-system result or a Love number.
3. Reproduce the Maxwell/RN and complete weak-field Dirac limits with
   BOTH quartic invariants. Check the spherical second variation or
   another independent equation derivation, source/response normalization,
   symmetry and boundary conditions. Do not omit Riemann/gradient terms
   merely because the constant-field model is easier to compute.
4. State whether a reorganized expansion allowing lambda*chi~1 while
   lambda and lambda*log(chi) are small is justified. Check known higher-
   loop/derivative terms from primary sources. The failure of a small-
   Maxwell-correction expansion does not alone exclude this possibility.
   Use only a small frozen nonextremal pilot if a controlled regime remains.
5. Then define one exterior source/response observable and integrate across
   the field transition. Specify ADM mass/charge or corrected-horizon
   parametrization, finite matching scale, static subtraction convention,
   and comparison to an independent solver. Do not call an inner-region
   logarithmic coefficient a distant measurable Love constant.

## Stop conditions and novelty

If omitted terms cannot be bounded, preserve an unresolved prediction.
If the full two-invariant system reproduces prior results, retain it as
known physics and move to a sharply identified open problem. A paper-scope
correction is not a quantum-gravity theory. Search prior work before claiming
novel response or a new constraint. Lifetime and astrophysical existence of
magnetic dark-sector black holes remain unestablished. Do not invent a
monopole spectrum or identify any observed source with this hypothetical
model. No new telescope acquisition, high-spin shortcut, broad scan, paid
work, installation, author-code execution or outreach is needed for this gate.

Existing primary-source paths and hashes are in
`data/index/strong_field_love_audit_v1.json`. Reuse them before fetching more.
Four independent cases need four workers; use up to32 for genuinely
independent tasks only once such a larger calculation is justified.
