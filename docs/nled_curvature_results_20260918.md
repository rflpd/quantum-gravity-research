# Magnetic RN curvature and gradient action: checked background evaluation

Status: PROGRESS, not a discovery. The active research goal is not complete.
The previously omitted one-loop curvature/gradient action now has an actual
all-magnetic-field evaluation on the SAME classical RN background family.
This closes a background-action calibration step, not the full EFT or
scattering-validity gate. No new observations or downloads were used.

## Method and provenance

Frozen [contract](nled_curvature_contract_20260918.md),
`config/discovery_nled_curvature_v1.json`,
`scripts/nled_curvature_action.py`, `tests/test_nled_curvature_action.py`.
Machine-readable audit: `data/index/nled_curvature_audit_v1.json`.

The retained primary source is [Bastianelli/Davila/Schubert0812.4849v1](https://arxiv.org/abs/0812.4849v1),
Eq4.6,5.1, Appendix A/B. It supplies the one-loop leading-curvature and
two-gradient action, nonperturbative in the field, not all curvature orders.
All five groups of terms are included: second field derivatives, Ricci,
field-Riemann, remaining Riemann terms, and the complete gradient-squared
worldline integral. The middle gradient product is dB*B*dB as printed.
No covariantly constant field assumption. Charge is absorbed into F.

This evaluates the Euclidean local string-inspired (SI) density, using
f=1-(1+eta)/r+eta/r^2, eta1/2, mRplus1000. Radii are1.5,3,10;
chi_h0.01,1,100. These are dimensionless model cases, not measured sources.
Evaluation of a one-loop insertion on classical RN does not yet include
the resulting correction to the background or its perturbation equations.

Rational orthonormal-frame tensors were checked against a separately
implemented coordinate connection and numerical covariant differentiation.
Sparse exact contractions are projected onto magnetic parallel/perpendicular
blocks. mpmath50-digit quadrature uses two Gauss orders24/40 and resolved
worldline endpoint panels. Proper time0..80, with a separate80..120 check.
No poles of an electric background or retarded prescription are evaluated.

## Concrete results

The table gives the local insertion divided by m^4. These are NOT absorption
probabilities, corrections to Newton's constant, or observable error bounds.

| r/Rplus | chi_h | Complete insertion/m^4 | Ratio to magnetic EH loop density |
| --- | --- | --- | --- |
|1.5|0.01|-1.37269721711e-15|-0.0125000564|
|3|0.01|5.25488701510e-17|0.122499967|
|10|0.01|7.14173614912e-20|2.53749999|
|1.5|100|6.04386002526e-9|4.13486122e-10|
|3|100|8.08243733721e-10|1.99762066e-9|
|10|100|4.85764766671e-12|2.33017594e-8|

At r1.5,chi_h100, deleting both derivative groups changes the density by
-3.22524606899e-7, reversing its sign. The small complete answer reflects
cancellations; the sum of local terms must not be used as an operator norm.
The weak-field far-zone ratio can exceed one because the denominator
starts at F^4 while the derivative/curvature terms start at F^2. This is
not a breakdown of Maxwell theory, a large observed effect or a discovery.

An exact independent weak-field simplification provides another check.
Writing B=chi_h/r^2, and displaying the mRplus=1 coefficient inside the
source's -1/(8*pi^2*m^2) normalization, the result is

```text
C_SI = B^2[-1/(15 r^2)+(1+eta)/(15 r^3)+eta/(18 r^4)]
D^2 = 12 f B^2/r^2,   F box F = -4 B^2 f'/r.
C_SI-C_DH = -div(F nabla F)/180
           = -B^2[12f/r^2-4f'/r]/180.
```

SI and Drummond-Hathrell local densities differ by a total derivative even
at weak field. Their different pointwise values are not a disagreement in
the physical action with the boundary terms correctly accounted for.

## Verification

- Four geometry cases, including an eta holdout: maximum component
  discrepancy1.336383e-51 at50 digits; Bianchi, Ricci, divergence and
  Appendix A.3-A.5 identities pass. Additional independent holdout in tests.
- Six weak-field integrand comparisons: maximum relative error5.722752e-12,
  consistent with the deliberately finite test field, below frozen1e-8.
- Nine density cases pass both orders; maximum piece-normalized spread
  2.602752e-14. Largest piece-normalized80..120 tail1.804815e-35.
  These are empirical numerical checks, not rigorous tail/error bounds.
- Supplementary60-digit tanh-sinh u integration at z0.1,8,44.4444,400 agrees
  with Gauss40; maximum relative difference4.507329e-12 at z400. This
  checks another quadrature method, not another derivation of Eq4.6.
- Green-function weak expansions/exchange, zero-field Newton term,
  sparse-vs-dense contractions, exact mass scaling, field-sign symmetry,
  a deliberately omitted-gradient failure, and SI/DH boundary difference
  are tested. No silent rescaling or fitted coefficients.
- All435 main tests pass in71.227s. The separate native/ringdown suite was
  not rerun. Fourteen focused tests also pass.

Primary `data/derived/nled-curvature-v1/curvature_20260918T224707913243Z.json`,
26383bytes, SHA256fc58465e12e730c49505dc2a69399bebd3017517c92caebdd3a4deca3f720b52.
Runtime37.089362s,9 actual workers, each1 native thread. Replay
`curvature_20260918T224754694188Z.json`,26382bytes,
SHA2561e765f4ed7b78bc9950e2601a6dcb3cea47c9c79671b883608ab14b7ace7e6bd,
37.367990s. All scientific fields exactly reproduce, excluding creation
time, runtime and worker telemetry. There was no failed primary batch.

## What remains open

This is NOT the off-background two-invariant Hessian. Operators that vanish
on a magnetic background can still affect electric/gravitational waves.
The full coupled variation, kinetic/background changes, order reduction,
boundary/horizon matching and higher-curvature/derivative/loop remainder
remain uncomputed. The earlier0.00488323 absorption contrast is still a
conditional local-model result, not a certified full-theory prediction.
Lifetime, measurement reach and unique quantum interpretation remain open.

Counted acquisition remains2,181,846,815bytes. No installs, paid services,
outreach, public release or deletion. All calculation processes ended.
Next: [off-background variation and propagation gate](nled_curvature_variation_next_gate_20260918.md).
The existing exact cross-scattering identity is still unimplemented.
