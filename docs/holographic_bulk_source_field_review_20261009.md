# Source-Field Dictionary: Bounded Internal Review

October 9, 2026. Reviewer agent01a11ffe-0aa7-7532-a786-1b53174804fe
worked without production edits and is now closed. Internal AI challenge
is not external expert validation or a literature novelty audit.

## Analytic Challenge

Set a(d)=A-d, R(d)=sqrt(a(d)^2-B^2), ell(d)=acosh(a(d)/B).
Then R'=-a/R, ell'=-1/R, ell''=-a/R^3. Differentiating
-pi partial_d^2[(W(t+ell)-W(t-ell))/R] at d=0 gives

```text
-pi [ (W''plus-W''minus)/R^3
       -3A(W'plus+W'minus)/R^4
       +(Wplus-Wminus)(3A^2/R^5-1/R^3) ].
```

This matches 2pi partial_t [A-B cos(tau-it)]^-3, with the source-action
and causal conventions fixed in the preceding modular-source audit.
The reviewer also checked by independent high-precision differentiation
at five points, reporting agreement below3e-57 relative. Those exploratory
numbers are reviewer-reported, not an archived production dataset; the
saved report and reproducible unit tests support the numerical claim.
Production uses stable R=2sqrt(1+r^2 sinh^2(Y-Yb)), avoiding subtraction
of nearly equal A^2 and B^2. The source panels depend on Yb, not Y.

The source chart uses one conformal source factor, both reflected sources
once and no additional Jacobian. The angular average in the cylinder
implementation already supplies its /16; adding another factor is wrong.

## Implementation and Qualification

No blocking sign, normalization or implementation issue was identified.
Reviewer independently checked saved arithmetic and all nine provenance
entries. Six gates pass. The root route evaluates W and its derivatives
at roots instead of returning the Euclidean derivative, but shares source
nodes with the direct integral: its tiny residual is an algebra check.
Order128 cylinder values are not separately stored, so their refinement
requires recomputation. Relative differences are not certified bounds.

Reviewer approved the JSON-type wrapper and independently ran its three
tests. The original --verify remains broken and the wrapper is outside
frozen report provenance; supplemental hashes appear in the results.
Reviewer's last message had replay pending. Subsequently the parent
observed the full wrapper replay terminate with exit0, matching the saved
report and all provenance, with6/6 gates. No numerical tolerance relaxed.

Disposition: qualified sampled leading scalar/first-derivative agreement,
not uniform horizon control, higher-derivative qualification, a physical
metric operator dictionary or the full entropy reconstruction. Next work
must address physical boundary/constraint data and retain surface terms.
