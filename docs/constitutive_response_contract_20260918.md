# Frozen missing-invariant constitutive test

Post-reading test of scope, not a claim of new physics or a paper refutation.
No new source acquisition. Reuse the full Dirac proper-time action in
Bastianelli0812.4849v1 Eq.1.1, the independent S^2/P^2 operator basis in
Noumi2601.20962v2 Eq.1, and the displayed S-only perturbation equations in
Barbosa2602.00349v2 Eqs.4.15-4.25,4.50. PDF equations, not HTML numbering.

Use S=2(B^2-E^2), P=-4 E dot B in a local orthonormal frame; the sign of
P does not affect this parity-even test. The magnetic background has P=0,
but a parallel electric perturbation has delta P=-4B delta E. Thus the
quadratic response cannot generally be recovered from L(S,0) alone.

## Independent calculations

With chi=abs(qB)/m^2 and epsilon=qE_parallel/m^2, expand the full product
`(chi*t)coth(chi*t) * (epsilon*t)cot(epsilon*t)` to second order in epsilon,
BEFORE imposing E=0. The charge subtraction contributes at the same order.
In canonical electric normalization define lambda=g^2/(12pi^2), g=e|q|:

```
delta dielectric_parallel = lambda J(chi)
J(chi) = integral_0^infinity exp(-t) [chi*t*coth(chi*t)-1] dt/t
       = log(a)-digamma(a)-chi, a=1/(2chi).
```

Verify the digamma result with an independent positive proper-time integral
at45 digits; use a regular Bernoulli series at small argument.
The weak-field limits from the TWO-invariant quartic polynomial are

```
L4 = q^4 [(B^2-E^2)^2 + 7(E dot B)^2]/(360pi^2 m^4)
full parallel response/lambda = chi^2/3 + O(chi^4)
S-only response/lambda = -2chi^2/15 + O(chi^4).
```

Compute the S-only result by differentiating the already checked magnetic
H, holding B fixed and replacing B by sqrt(B^2-E^2). It is
`-3(2H+chi H')/2`. Check its H' via an explicit differentiated integral and
an independent high-precision numerical derivative. Their difference is
the missing P-curvature of the Lagrangian, not an arbitrary added variable.
Also check finite differences of the quartic polynomial itself.

Frozen chi values0.01,1,100,10000;45 digits, residual1e-30 for independent
high-precision integrals; weak-field relative tolerance1e-4; strong-field
asymptotic `(J-chi+log(2chi)-EulerGamma)*chi -> -pi^2/12` at chi10000 with
relative tolerance1e-4. Frozen relative dielectric correction screen0.1
for the12 previous recipes. Do not change the earlier ledger: report this
additional test separately. Negative controls: remove P^2 from the quartic
action; and impose P=0 before varying. Both must disagree with the full
parallel susceptibility.

This is a local constitutive calculation, not a corrected BH Love matrix.
Even a large positive dielectric correction is not a ghost or instability
claim. It invalidates a SMALL correction to the Maxwell fluctuation
operator in this channel, not necessarily the all-orders-in-field one-loop
action or a suitably reorganized expansion. Higher-loop and derivative
control still need separate checks. No claim that large susceptibility
directly gives an observable, and no lifetime model.

Resource cap:4 one-thread workers,600s primary plus600s replay,2MB ledger,
zero new source bytes. Preserve failed checks. Do not replace any published
matrix by our local susceptibility; first derive the full coupled equations.
