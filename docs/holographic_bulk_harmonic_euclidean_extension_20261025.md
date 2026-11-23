# Qualified Euclidean extension of the harmonic candidate

2026-10-25. Parent supplement to the
[harmonic-cut candidate](holographic_bulk_harmonic_cut_candidate_20261025.md).
This reuses the established complete-H3 form theorem. It strengthens
the Euclidean statement; it does not select a physical Lorentzian
gravitational state or establish the cut/ghost/edge continuation.

The completed [action/cut review](holographic_bulk_cut_reduction_review_20261025.md)
accepts this extension's formulas and supplies two qualifications to
the earlier candidate. Its phrase "Only if" for F(h1)=F(h2)=0 is too
strong: this is sufficient, not necessary, for the added current to
vanish. Also the actual fixed-fold leg uses the causal difference
`F(R0)=2kappa(G_v^R-G_v^A) div(w_s K_C)`, not a globally sourced
advanced or retarded solution. The original candidate is preserved;
the review's H3 and H10 are the operative corrected statements.

## A full symmetric-source inverse, not only a conserved quotient

The [October9 domain argument](holographic_bulk_euclidean_domain_argument_20261009.md)
already proves, for every tracefree H1 symmetric tensor b on complete H3,

```
q_2[b]=||nabla b||^2-2||b||^2
      =||Codazzi(b)||^2/2+||div b||^2+||b||^2
      >=||b||^2.
```

This is not restricted to TT tensors. Its closed Friedrichs form
therefore supplies L_tf=-Box_E-2 on the FULL tracefree bundle with
||L_tf^-1||<=1. The scalar A4=-Box_E+4 has ||A4^-1||<=1/4.
Use those complete-manifold domains in candidate(2):

```
D_H,E=4kappa L_tf^-1 Pi_tf-(8kappa/3)g_X g_Y G4,
G4=A4^-1,
R_H[J]=D_H,E J/2.
```

The tracefree and trace subspaces are orthogonal. On a pure trace
g u the covariance eigen-operator is -8kappa G4, not
-(8kappa/3)G4: contracting g_Y with g_Y u contributes the factor3.
Consequently the full symmetric-source operator is bounded by

```
||D_H,E||_(2->2)<=4|kappa|,
||R_H||_(2->2)<=2|kappa|.
```

Its negative trace block is retained. These are operator bounds for
the inverse of the quadratic stationary form, not reflection positivity
or a positive Gaussian metric probability measure. All curvature,
action and trace-reversal conventions are those of candidate(1).
The block formula solves E_H R_H[J]=kappa J distributionally and
is the unique solution in the stated block operator domains.

## Exact bridge for the original conserved full source

The original actual-source tensor T, with its preparation part included,
is in the accepted conserved L2 space. Let tau=tr T, G3=(-Box_E+3)^-1,
and retain the old response

```
h_L=2kappa U_TT T+g f,       f=-kappa G3 tau.
```

Define chi=-G4 f/2 and v=d chi. Then

```
h_H=h_L+Lie_v g=h_L+kappa Hess(G4 G3 tau).                (1)
```

The old trace/TT estimates give h_L in H2. Scalar elliptic regularity
on complete H3 gives G4 G3 tau in H4, hence the displayed Hessian
in H2 and v in H3. Distributionally F(h_H)=0 and
E_H h_H=E h_H=kappa T, by the already displayed local identities.
The block-domain uniqueness above therefore identifies (1) with R_H[T].
Its trace is -4kappa G4 tau, using G3-G4=G3 G4.

For any other complete conserved L2 test source S,

```
<S,R_H[T]-R_L[T]>=<S,Lie_v g>=0.                         (2)
```

To justify (2), approximate v in H1 by compactly supported smooth
vector fields and use distributional div S=0. The pairing is continuous
in that norm because S is L2. Equivalently cutoff flux errors are
bounded by the L2 tails of S and v. This uses the complete-H3 domain;
it is not an argument that an RT face or a windowed source has zero
flux. The source includes P once, as required for conservation.

Thus the local harmonic operator gives a definite full unconserved-test
extension of the accepted conserved Euclidean form. A one-sided gauge
shift alone would not have defined that extension; the block inverse
and its domain do. The vector v is fixed by (1), not fitted separately
for two test sources. No new boundary stress or homogeneous solution
is added to force the pairing.

## What still does not follow

The bounds and uniqueness here concern Euclidean complete-H3 operators.
They do not prove a matched Lorentzian state, physical positive cut,
BRST/ghost boundary condition or gravitational subregion algebra.
Continuing a trace block with a negative quadratic form requires the
same declared contour prescription throughout. The vector response
to a window divergence in candidate(4) and the gauge-fixing current
in candidate(5) must survive that continuation together.

In a genuinely local causal realization, the real-fold metric kernel
with observation in the right wedge has no Cauchy support on the open
initial complement. This is a useful CONDITIONAL simplification of
candidate(6) for the bare real-fold interaction, not a result for our
finite spectral/transfer cutoff. Spectral truncation can destroy exact
microcausality. Keep the complementary-slice defect at that cutoff
until a support or limiting theorem is established. Internal imaginary
preparation and geodesic dressing require their own support analysis.

The constrained initial map in the
[momentum review](holographic_bulk_momentum_cut_review_20261025.md)
provides a concrete compatibility test: compare the harmonic continuation's
normal sources, slicing, TT data and RT traces with its equations(12)--(16).
Do not add that forced York map on top of an inverse which already
contains it. The full physical selected residual remains unevaluated.
