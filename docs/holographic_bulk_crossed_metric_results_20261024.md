# Full crossed metric and its singular coincident limit

2026-10-24. This batch constructs and checks the complete linearized
Einstein response to the separated crossed scalar source. It extends the
previous scalar trace representative. It also identifies the explicit
homogeneous divergence that prevents simply merging its two external
points into the original local-Q source.

The numerical full-metric pilot passes all 14 gates; its separate analytic
model review is complete and accepts the stated solution, normalization
and one-sided pairing. The coincident-limit supplement passes all 7 gates;
its [separate analytic review](holographic_bulk_crossed_metric_coincident_review_20261024.md)
also accepts the formulas and proves convergence in every fixed finite
derivative norm on interior compact sets. These are
partial bulk results. A reciprocal regulated covariance, the actual
selected modular volume/surface diagram and full entropy remain open.

## The full metric is now explicit

Keep the canonical minimal real scalar with m^2=-3/4 in unit-radius AdS3.
For boundary points b!=c, R=|b-c| and C=R^(-3)/(2pi), use geodesic
cylindrical coordinates with A=1+r^2. The solution is

```
h_etaeta = -12pi G C,
h_rr = 12pi G C(1-A^(-1/2))/A^2,
h_phiphi = 0.
```

The [argument](holographic_bulk_crossed_metric_argument_20261024.md)
derives this from the actual polarized stress S(B_b,B_c), regular axis,
fixed boundary clock and diagonal areal gauge. The complete angular
Einstein equation is checked independently. Uniqueness is restricted to
this symmetric gauge class; it is not an all-gauge covariance theorem.

The [analytic review](holographic_bulk_crossed_metric_review_20261024.md)
derives all three Einstein components directly from the nonlinear
diagonal metric, verifies the source normalization and boundary stress,
and confirms the Poincare expression is regular on the joining geodesic.
This is a separately prompted model review, not human peer review.

The response has the expected separated boundary Ward coefficient D/2=3/4
after applying the two-external-leg normalization 2h/d_bc. Its comparison
to half the old primary metric checks the source normalization; it does
not equate the pure double-trace state with an affine mixture.

The metric is not simply a TT tensor added to the old trace solution.
In this gauge tr h=-12pi G F whereas tr(2psi g)=-6pi G F. The remainder
has a traceless Einstein source, but is not itself a TT metric without
a further gauge/domain construction. No extra trace piece is to be added
to the full response.

## Numerical and analytic evidence

The [prospective protocol](holographic_bulk_crossed_metric_protocol_20261024.md)
uses seven Poincare points, including the geodesic axis and multiple source
separations. A general three-coordinate Ricci implementation retains every
metric derivative. A different existing curvature helper checks the radial
representation and the previously qualified primary metric.

| Check | Largest discrepancy |
| --- | ---: |
| Full Poincare Einstein equation | 6.833e-15 relative |
| Two complex variation steps | 2.843e-15 relative |
| Real central metric variation | 1.004e-9 relative |
| Background curvature | 4.441e-16 relative |
| Pure-gauge Einstein control | 4.500e-15 absolute norm |
| Direct canonical stress trace | 6.108e-16 relative |
| Invariant source/metric contraction | 5.961e-16 relative |
| Independent radial Einstein calculation | 1.598e-15 relative |
| Earlier primary metric after Wick rotation | 1.037e-15 relative |
| Leading boundary tensor at z=1e-4 | 2.367e-7 relative |

Symbolic boundary trace, separated divergence and holomorphic Ward
normalization residuals are exactly zero. Keeping only the conformal trace
representative gives full-equation residuals between .438 and .953 in
these sampled norms: it cannot replace the full metric.

The [main receipt](../data/derived/holographic-bulk-crossed-metric-v1/report.json)
passes all 14 gates. Seven workers completed the run in65.774seconds,
including analytic jet compilation. The script is
[holographic_bulk_crossed_metric.py](../scripts/holographic_bulk_crossed_metric.py).
The command exited0; no production process from this run remains active.

## Pairing with an explicitly one-sided regulator

The invariant density is

```
S:h/G = 9pi C^2 A^(-5/2)(3-2A^(-1/2)).
```

Integrating the full-space response over its observation point z>=epsilon
gives the asymptotic, with delta=epsilon/R,

```
R^6 B_epsilon/G = (9/2)log(1/delta)-15/8-(63/2)delta^2+O(delta^3).
```

The logarithm and constant were derived before the numerical run. The
reviewer independently controls the endpoint and derives the next
coefficient -63/2. Independent incomplete-beta and geodesic-domain
integrations agree within4.622e-16 at the declared comparison cutoffs.
The 50/80-digit comparisons differ by at most1.576e-45. At delta=1e-5,
the log-subtracted value is -1.87500000315, consistent with the analytic
next term. These checks are not certified errors on a physical observable.

Reusing the frozen compact-source norm N and log-distance moment L gives

```
W_cross/G = 9N log(1/epsilon)+9L-(15/4)N+o(1),
coefficient of log(1/epsilon) = 1.6157658493417323e-5,
finite part in this convention = 3.7524098252569883e-6.
```

The relation W_cross=2B uses the established canonical half-vertex and
Wick factors. It does not make this one-sided pairing a common two-vertex
cutoff. Its finite part is also gauge/boundary-prescription dependent.
Agreement of the logarithm with a known binding coefficient is not used
as evidence that the full renormalized two-point function or entropy has
been reconstructed.

## Why the original local source needs a separate limit

The [prospective coincident supplement](holographic_bulk_crossed_metric_coincident_argument_20261024.md)
sets b,c at (+/-R/2,0). For a fixed interior point define
f=z/(z^2+x^2+y^2), q=x/(z^2+x^2+y^2), F=f^3/(2pi). Then

```
h_bc = K/R+h_fin+O(R),
K=6(df^2-dq^2),  E[K]=0,
h_fin=-6f^3(d log f)^2,
h_TT=3pi(Hess F-gF),
h_fin-h_TT=-4pi Hess F.
```

Thus the source stress has a finite traceless limit while its chosen
metric contains a divergent homogeneous response. In inverted coordinates
K includes a boundary spin-two term as well as a local pure-gauge term.
After the displayed subtraction and gauge conversion, the known mean
response reappears. Neither the divergent subtraction nor the singular
gauge is automatically allowed by the original source/action prescription.

The independent review makes that limitation explicit. For G=1,
S_bb:h_fin=-18pi F^2 whereas S_bb:h_TT=54pi F^2. Their difference is
the nonzero finite-region gauge boundary form -72pi integral F^2.
Local gauge equivalence therefore does not identify the bare pairings.
The active conversion from h_fin to h_TT uses -chi when
chi_a=-2pi partial_a F. Both relevant gauge vectors are singular at the
boundary insertion. The original opposite-cap source has a positive gap;
this auxiliary coalescence is not a limit within that fixed support.

The [supplement receipt](../data/derived/holographic-bulk-crossed-metric-coincident-v1/report.json)
passes seven gates. The homogeneous residual is at most3.478e-14; both
finite mean metrics satisfy the full source equation within7.120e-15
relative. Direct 50-digit evaluation of the original separated metric
at five separations per point converges to the derived subtracted limit;
the largest finest relative remainder is2.131e-5 at R=1e-5. Repeating
that subtraction at80digits changes it by at most2.476e-41 relative.
Three workers completed in6.905seconds; command exited0. The limit is
on compact interior sets, not under a boundary-divergent integral.

## Original diagram and completion limits

The [separate primary-paper audit](holographic_bulk_crossed_metric_modular_gate_20261024.md)
identifies a critical distinction: the crossed t/u attachment pattern is
not the selected mean s-channel Figure4(a). Figure4(b) is a reversed
placement of mean-source vertices, not this crossed block. The paper's
single-real-scalar matter contribution cannot be suppressed by introducing
a different large-flavor model.

The selected benchmark still needs its actual cap/fold mixed legs,
source-contracted symplectic cut, modular boundary-value identity, and
both the volume and surface contribution. Equation4.68 includes a
stress-volume term that cannot be discarded. The new conformal-boundary
pairing is not that QES surface charge. The full original goal and the
broader approved strategy comparison both remain incomplete.

## Provenance

All13 recorded main input/output hash entries and all7 supplement entries
matched the current files in the later audit. The five main JSONs total
21849bytes; the three supplement JSONs total31657bytes. A saved-tensor
contraction replay differs by at most5.552e-17 absolute from the recorded
values. Frozen derivations, scripts, tolerances and receipts were not edited.

```
main report       6ed97919595b39668a26052bc113baff5042662d0010040d3eae74b9a41ed29e
coincident report e4486d8719d6ef2d0257a9cdb784c175c88f8ee1b13878f5db8b00883c51faa2
```

Earlier trace review records are now updated to completed, including its
one-sided/common-regulator qualification. No old dense grid was restarted
and no new full audit of its672saved checkpoints is claimed.

All three reviewers used for this batch have completed their assignments
and are closed. Both numerical session handles returned terminal exit0.
The final closeout rechecked all20 recorded input/output hashes and the
new local result/decision links; the original goal remains active.
