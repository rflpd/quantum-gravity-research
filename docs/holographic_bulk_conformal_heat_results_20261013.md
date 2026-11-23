# Boundary conformal-orbit heat subtraction

## Scope and prescription

This is a derived candidate for the boundary composite reference. It does
not replace the actual finite-wall bulk metric derivative, identify the
physical mixed inverse, or complete the selected modular diagram.

Use normalized O with Delta=3/2. Fix the homogeneous rotational extension
of C(x)=|x|^-3 and Fourier convention exp(-ik.x). Schwinger-parameter
continuation of the Gaussian transform gives

```
FT[(x^2)^(-Delta)] = pi 2^(2-2Delta)
                      Gamma(1-Delta)/Gamma(Delta) |k|^(2Delta-2).
C_hat(k) = -2pi |k| at Delta=3/2.
```

This extension has no radial logarithmic pole at this Delta. It is not a
positive covariance on ordinary Euclidean test functions: its quadratic
form is negative. All coincident quantities below are finite-part
Schwinger-function pairings, NOT positive variances. No conclusion about
reflection positivity follows from the sign alone.

On the specified conformal orbit g=e^(2sigma)delta choose
C_g(x,y)=e^(-Delta sigma(x)-Delta sigma(y)) C(x-y) as a distribution,
including coincidence. This is an additional prescription, not a result
deduced only from separated points. Normalized Weyl correlator rules and
the caution about contact definitions are discussed in
[Simmons-Duffin, equation101 and following footnote](https://arxiv.org/html/1602.07982v1).
We do not infer a chart-independent full curved prescription from it.

## Metric and regulator variation

Set a=ell^2/2 and H_g=exp(a Delta_g), fixed physical ell. In d=2,
delta Delta=-2 sigma Delta at the flat base. Differentiating heat evolution
gives the removable divided difference

```
delta H_(q+P,q) = 2q^2 [H(q)-H(q+P)]/[(q+P)^2-q^2] sigma(P).
```

Each leg also contributes -Delta H sigma from primary covariance.
Doubling the equivalent legs yields the response D(P) to sigma(P):

```
D(P)=2 integral d^2q/(2pi)^2 C(q) H(q) [
 2q^2 (H(q)-H(q+P))/((q+P)^2-q^2) - Delta H(q+P)].
```

The scalar heat operator includes its integral-kernel measure dependence;
do not append another internal volume variation. The external source
measure and any source transport multiply a zero base one-point after
the constant reference is subtracted and hence do not affect this test.
This does not excuse dropping those variations in a general bulk calculation.

Introduce a heat-time integral to remove the quotient and perform the
angular integral. The resulting d(v)=ell^3 D(v/ell), v=ell|P|, is the
Bessel integral frozen in the protocol. Its Gaussian moments give

```
c = <(H O)^2>_flat = -sqrt(pi)/(4ell^3),
D(0)=0,
D(P)=-sqrt(pi) P^2/(16ell)
       +sqrt(pi) ell P^4/256 + O(ell^3 P^6).
```

As an independent analytic route, I_n=integral C(q) exp(-2a q^2) q^(2n)
=c (3/2)_n/(2a)^n with the same Fourier measure. The quadratic coefficient
is 2[a Delta I0-a^2(1+Delta)I1+2a^3 I2/3]=ac/2.
The quartic coefficient is -ca^2/16. No numerical coefficient was fitted.

Since delta R(P)=2P^2 sigma(P), subtract the local reference

```
r_ell[g]=c-sqrt(pi) R_g/(32ell),
Q_ell=[(H_g O)^2-r_ell[g]]/sqrt(2).
```

Then delta<Q_ell>=sqrt(pi) ell P^4/(256sqrt(2))+O(ell^3P^6).
This is a regulator-determined divergent curvature subtraction, not the
arbitrary surviving finite mu JR in the previous negative control.
Do NOT subtract the entire generally nonlocal finite-ell U_g(x).

## Verification and preserved failure

Six production gates, fresh full replay with three input hashes, and three
focused tests pass. Bessel versus independent angular exponential
quadrature discrepancy is below3e-16 on the tested points; radial/time
refinement48/48 to80/80 is below9e-16. Constant-mode residual is2.07e-15.
After curvature subtraction, d(v)/v^4 with its quadratic part removed is
.00697511131, .00693660059, .00692689115 at v=.2,.1,.05, approaching
sqrt(pi)/256. These are fixed momentum checks, not empirical measurements.

Report: `data/derived/holographic-bulk-conformal-heat-v1/report.json`.
SHA256: `2d43ab700bd9768bd8bcde49ea52c0d278968f3bdf360ce5b97ca8c50fff4c40`.
First production attempt failed before serialization because a gate was a
NumPy bool_. Preserve `report.serialization-failed.empty.json` and
`script.serialization-failed.py` in that directory. Native-bool conversion
and serialization-before-open fixed the output path; no thresholds or
mathematical coefficients changed. Tests passed before and after the fix.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_conformal_heat.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_conformal_heat.py -v
```

## Internal review and remaining requirements

Curie (01a135a3-1d71-7020-9717-cb1305202227) independently checked the
heat derivative, both legs, Gaussian moment coefficients and curvature
sign. Read-only analytic review, no numerical rerun; completed and closed.
The reviewer emphasized distributional prescription dependence, the
nonpositive Euclidean pairing, and the difference between local curvature
subtraction and removing the full nonlocal expectation. This is not
external peer review. All command sessions completed.

The expansion proves fixed-P behavior. We have NOT established uniform
removal for cutoff-dependent probes, a full tensor Ward identity,
nonlinear Weyl covariance, or global/replica chart compatibility. A
generalized-free covariance alone does not construct a local stress tensor.
The actual wall-normal operator and radial contacts remain to be matched.

Next compare this independently derived local coefficient with the complete
finite-wall boundary functional, preserving both heat legs, radial momentum,
source normalization and regulator order. Any nonlocal discrepancy cannot
be repaired by this local term. Retain all canonical interior stress and
the full matter/QES ledger. No entropy coefficient or novelty is claimed.
