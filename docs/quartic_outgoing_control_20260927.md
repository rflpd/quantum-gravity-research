# Quartic Outgoing Boundary Series

## Result

The horizon-adapted local quartic axial operator now has a formal outgoing
large-radius recurrence. Two exact complex-frequency controls at ell=2,3
pass direct differential-equation residual checks through inverse-radius
order 10, using nine amplitude coefficients. No eigenfrequency was solved.

The fixed control is `M*omega=3/8-9i/100`, not a measured or inferred mode.
In the original areal-radius coordinate, coefficients 1 through 8 have no
first-order quartic correction; coefficient 9 is nonzero. In the shifted
coordinate, earlier corrections appear but exactly equal the coordinate
translation. This tests coordinate consistency, not an observable effect.

## Recurrence

For the frequency-independent master equation already derived locally, write
`phi=exp(i*omega*y)*F(R)` and `a=dR/dy`. Then

```
a^2*F_RR + (a*a_R+2*i*omega*a)*F_R - U*F = 0.
```

With `t=1/R`, this becomes `P*F_tt+Q*F_t-U*F=0`, where

```
P = a^2*t^4
Q = 2*a^2*t^3+a*a_t*t^4-2*i*omega*a*t^2.
F = sum(c_n*t^n), c_0=1.
```

At order `t^(n+1)`, the new coefficient multiplies `-2*i*omega*n`.
All products are truncated to first order in b1 before extracting the next
coefficient. The zero-frequency case is rejected. The leading coefficient
is `c_1=i*ell*(ell+1)/(2*omega)`, with an explicit opposite-sign control.

For `r=R+b1*h`, `h=5M/4`, translation predicts
`c_n_shifted=c_n_original-b1*h*(n-1)*c_(n-1)_original` through first order.
All nine coefficients satisfy this independently of the residual checks.
The outgoing phase is defined with the same additive normalization of y;
an arbitrary overall phase would otherwise change c_0.

## Evidence And Limitations

```
python3 scripts/quartic_outgoing_control.py
python3 -m unittest discover -s tests -p 'test_quartic_*control.py' -v
```

Thirteen tests pass across the transformation, horizon and outgoing modules.
The source audit validates the retained primary source/extraction before
calculation. Code, operator and PDF hashes and environment versions are
recorded in `data/derived/quartic-outgoing-control-v1/report.json`.
No new source retrieval, observations, packages or fits were used.

The first uncontrolled residual coefficient is retained, not silently set
to zero. Formal cancellation is not a convergence proof or an error bound.
For damped QNMs the outgoing exponential grows along the real radial axis;
a global calculation must control boundary contamination rather than infer
accuracy from these exact coefficient checks. Cubic effects and full
heavy-field matching remain absent from this quartic-only benchmark.

Next: qualify a global integration/matching method against a known GR mode,
varying boundaries and expansion orders before interpreting a coupling
derivative. Do not report a physical heavy-field shift from a successful
quartic-only root search.
