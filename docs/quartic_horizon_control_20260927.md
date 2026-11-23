# Quartic Horizon Boundary Control

## Result

For the retained local quartic axial equation, shifting to
`r=R+(5M/4)*b1` places the horizon at `R=2M` through first order.
The metric functions, transformed radial speed and transformed potential
all vanish there through the retained order. The unshifted expansion instead
leaves a speed residual `-5/8` per unit b1 and a potential residual
`-5*(J-3)/(32*M^2)`, where `J=ell*(ell+1)`.

This is a boundary-series result, not a QNM frequency or a discovery.
The source horizon displacement and metric are from
[Cardoso et al. 1808.08962v3](https://arxiv.org/abs/1808.08962v3),
Eqs. (5)-(6) and following paragraph. Retained bytes/extractions are checked
by the existing source audit. The horizon value was also checked online.

## Derivation

Use the previously derived frequency-independent equation for phi,
with `dR/dy=a(R)` and effective potential U. At fixed R, the first-order
corrections include `h*f'` in a and `h*U0'` in U, with `h=5M/4`.
They must not be omitted when changing the horizon location.

Writing `z=R-2M`, `a=A*z+B*z^2+...`, `U=C*z+...`, exact differentiation gives

```
A = 1/(2*M) - b1/(4*M)
B = -1/(4*M^2) - 9*b1/(4*M^2)
C = (J-3)/(8*M^3) - 11*b1*(2*J+21)/(64*M^3).
```

The metric route separately gives the same A from
`sqrt(ft'(rH)*fr'(rH))` expanded to first order; the Liouville frequency
weight contributes no additional horizon-slope change at that order.
This is an algebraic crosscheck, not an external independent reproduction.

For time dependence `exp(-i*omega*t)`, the ingoing solution is
`phi=z^p*(1+c1*z+...)`, with

```
p = -i*omega/A
c1 = [C-A*B*p*(2*p+1)]/[A^2*(2*p+1)].
```

Direct substitution into `a^2*phi''+a*a'*phi'+(omega^2-U)*phi=0`
cancels the leading and next coefficients. Omitting the B contribution
leaves the nonzero residual `A*B*p*(2*p+1)`.
The resonance `2*p+1=0` requires separate treatment; these formulas do not
provide that treatment. Coupling products and ratios must be expanded to
first order, rather than treating the truncated EFT as exact at finite b1.

## Reproduction And Limits

```
python3 scripts/quartic_liouville_control.py
python3 scripts/quartic_horizon_control.py
python3 -m unittest discover -s tests -p 'test_quartic_*control.py' -v
```

Nine focused tests pass using Python 3.12.3 and SymPy 1.12. The shared
symbolic expressions were extracted into a helper without changing the
previous nine exterior controls. The earlier report was regenerated to
record the new code hash. New report:
`data/derived/quartic-horizon-control-v1/report.json`.

No downloads, packages, data fits or global mode integrations were run.
The full test suite was not rerun. Next: asymptotic outgoing series and a
convergence-controlled global solve for the local benchmark. Its comparison
to the full heavy-field model still requires the cubic sector and matching;
this calculation does not replace those requirements.
