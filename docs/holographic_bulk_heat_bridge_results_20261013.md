# Boundary-primary and physical graph reference bridge

## Exact dictionary

This reconciles two previously independent derivations. It is not a new
curvature counterterm or a full physical mixed-inverse construction.
Use the [conformal heat candidate](holographic_bulk_conformal_heat_results_20261013.md)
and the physical pure-AdS graph family in the
[old trace argument](holographic_bulk_nonuniform_trace_argument_20261012.md).
Keep the declared radial contact subtraction, including its curvature
transport, before taking the normal-width limit at fixed heat and wall.

For scalar O squared, c=-sqrt(pi)/(4ell^3), and Jomega=integral J omega:

```
delta integral sqrt(g) J <(H O)^2> = Jomega*(D_boundary+2c),
D_boundary = -2pi*(H+C)-2c,
D_graph = D_boundary+2pi*zeta*B.
```

H,C,B are the unrestricted-plane kernels in the October12 trace argument.
The -2c removes the external source measure variation, not another
internal heat-kernel measure term. This conversion is essential even
though both descriptions include both heat legs. At p=0 it gives D=0.
Divide by sqrt2 for unit Q; the positive-action source derivative of
log Z has the opposite sign. Do not add another radial curvature H/2
term: the DN finite part already includes it.

The old reference contains -2pi*R/(64sqrt(pi)*ell), which equals
-sqrt(pi)*R/(32ell), exactly the newly derived boundary coefficient.
The advance is an independent boundary derivation and convention match,
not discovering a coefficient absent from our earlier ledger.

## Limits and negative control

Boundary-only identity and curvature subtraction leaves

```
R_boundary_only = sqrt(pi)*ell*p^4/256+O(ell^3*p^6)
 +zeta*p^2/(8ell^2)
 +zeta*p^4/(128)*(log(16/(p^2*ell^2))-EulerGamma-3)
 +O(zeta*ell^2*p^6*abs(log(abs(p)*ell))).
```

Taking zeta=a*ell^2 therefore leaves a*p^2/8. Different a produce
different finite answers despite identical vanishing cutoffs. This is
a scheme/limit artifact, not an anomaly or physical response.

The already derived graph extrinsic/logarithmic terms subtract
zeta*p^2/(8ell^2)+zeta*p^4*log(1/(mu*ell))/64. At fixed zeta,p,mu:

```
lim_(ell->0) R_full
 =zeta*p^4/128*(log(16mu^2/p^2)-EulerGamma-3).
lim_(zeta->0) lim_(ell->0) R_full = 0.
```

Normal width is removed FIRST at fixed positive ell,zeta. Momentum and
renormalization scale stay fixed. Boundary-only subtraction instead works
with wall-first removal, but has no path-independent joint limit. We have
not proved arbitrary simultaneous limits or cutoff-dependent probe limits.
At fixed wall the full finite remainder is generally nonlocal; it was not
subtracted away to force zero. These statements refer to the declared
old graph scheme, not every possible off-shell completion.

## Numerical evidence

Nine comparisons of independent scalar and half-density quadratures give
maximum absolute difference1.65068e-12. The underlying integral identity
is exact; floating-point and truncated-radial quadrature are approximations.
Five gates, fresh replay including six hashes, and two focused tests pass.
No failed gate or report-writing error in this batch.

At ell=.01 and p=1:

| a in zeta=a ell^2 | Boundary-only response | Full response |
| --- | ---: | ---: |
| .5 | .06257251911 | .00006892132 |
| 1 | .12507580249 | .00006860691 |
| 2 | .25008236925 | .00006797809 |

Full residual magnitudes decrease on all four tested heat scales.
For the actual reflected source, Jomega=.05209691029077358;
64x128 to96x192 relative change4.21663e-13. The spurious integrated
O-squared limits are .003256056893, .006512113786, .013024227573.
For unit Q divide bysqrt2. These use the actual source Fourier weight
with the unrestricted-plane kernel, not finite-cap data at ell=.01.
Existing cap-removal arguments are fixed-momentum statements; this test
does not strengthen them into arbitrary-probe convergence.

Report: `data/derived/holographic-bulk-heat-bridge-v1/report.json`.
SHA256: `534b112ae6128118f8e2d92327274ce90c218778dfedb360d2b05e26e5f57a28`.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_heat_bridge.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_heat_bridge.py -v
```

## Internal review and decision

Raman (01a135a8-cb69-7722-b743-206578228c87) independently reviewed
the measure correction, graph sign, both limit formulas, unit-Q/logZ
normalization, and correspondence with the October12 coefficient.
Read-only analytic review; no quadratures rerun. Completed and closed;
all command sessions terminal. No external peer review claimed.

Review conclusion: restricted, scheme-specified linear Weyl matching in
the ordered limit is supported. Numerical agreement is structurally
expected once covariance and heat transport agree; it does not prove
the coincident prescription, full Ward identity, or physical bulk inverse.

The old graph scheme fails on independent off-shell normal jets; later
sector-specific endpoint repairs and their geometric extension ambiguity
must be reconciled with this graph prescription, not bypassed. In
particular the two B_full representatives in
[the finite-part ledger](holographic_bulk_nonuniform_finite_argument_20261013.md)
agree on fixed-induced-metric probes but differ on graph variations.
Passing the present test does not select between them. Next resolve the
common boundary-domain/extension question using the established weak
Einstein/action endpoint ledger before treating the asymptotic boundary
response as the complete physical mixed correlator. Do not repeat
conformal heat or graph quadrature grids. The selected modular surface,
missing matter contribution and unfitted full entropy remain unfinished.
