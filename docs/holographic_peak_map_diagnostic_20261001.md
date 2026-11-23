# Driven interval map validity check

This records the elementary check performed during the execution outage.
It is not an entropy-error estimate or a new gravity result. The source
comparison is in [the citation note](holographic_citation_comparison_20261001.md).

For the circle Mobius Jacobian `1/F(theta)`, where
`F=cosh(2 sigma)+sinh(2 sigma) sin(theta)`, center an interval of angular
half-width r in (0,pi) at theta=-pi/2. For sigma>=0,

```text
F(-pi/2+u)=exp(-2 sigma)+2 sinh(2 sigma) sin(u/2)^2,
a=exp(2 sigma),
r_exact=integral_0^r du/F(-pi/2+u)=2 atan(a tan(r/2)),
q=(exp(4 sigma)-1) sin(r/2)^2,
a r/(1+q) <= r_exact <= a r.
```

The last inequalities follow by bounding the positive integrand on [0,r].
Thus `1-r_exact/(a r)<=q/(1+q)`. A sufficient bound for this relative
geometric discrepancy to be at most tau is
`sigma<=log(1+tau/((1-tau)sin(r/2)^2))/4`.

The outage-time JavaScript check used r=.01, sigma=0,1,2,3,4,5 and
4096-panel Simpson integration. Maximum absolute disagreement with the
closed form was below 1.8e-14. At sigma=3, the exact half-width is
2.2211149225 versus the linearized 4.0342879349: discrepancy 0.4494406551
relative to the linearization. This deliberately leaves the small-image
regime; it alleges no failure within the paper's stated approximation.
At tau=.01 the sufficient sigma limit is 1.5009987845.

The combination r exp(2 sigma), rather than r alone, controls this local
linearization near the peak. It does not establish necessity for all
entropy methods, transfer of our L4 theorem, or control of finite-G terms.
The calculation is not part of the local project regression test count.
