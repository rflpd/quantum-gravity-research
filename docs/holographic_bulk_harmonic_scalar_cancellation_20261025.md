# Harmonic scalar cancellation before continuation

2026-10-25, interval6. Parent algebraic supplement to the full
[harmonic resolvent candidate](holographic_bulk_harmonic_resolvent_candidate_20261025.md).
It changes neither the inverse, the original source nor the gauge.
It combines its longitudinal-vector and scalar terms before analytic
continuation. No term is omitted because it is called gauge.

## Exact common-domain reduction

Use the complete-H3 scalar L0=-Box, Gm=(L0+m)^-1 and covector
codifferential delta=-div. Define the orthogonal one-form projectors

```
P_L=d G0 delta,       P_T=1-P_L,
A_v=-Box_vector+2,    A_v d=d(L0+4),
S_s=Hess-g Box/3.
```

The scalar L0 is invertible on the complete-H3 normalizable L2 domain;
the old scalar/domain construction supplies the common realization.
These H3 one-form projectors are not the H2 harmonic-one-form choice
in the separate initial momentum constraint.

For the vector-square term of the full kernel,

```
A_v^-2 P_L=d G0 G4^2 delta,
2kappa R A_v^-2 P_L R^dagger
                         =8kappa Hess G0 G4^2 Hess^dagger.
```

The factor4 inside the last line comes from R d=2Hess and
delta R^dagger=2Hess^dagger. The fixed resolvent identities are

```
G0 G4^2=(G0-G4)/16-G4^2/4,
G3 G4=G3-G4,
G3 G4^2=G3-G4-G4^2.
```

Thus the scalar G4^2 terms CANCEL after this longitudinal component
is combined with -2kappa B G3 B^dagger. They are not dropped separately.
The resulting exactly equivalent complete inverse is

```
D_H=4kappa U_TT+2kappa R A_v^-2 P_T R^dagger
       +2kappa S_s Z_s S_s^dagger-(8kappa/3)g G4 g^dagger,
Z_s=-G3+G0/4+3G4/4=3G0 G3 G4.                            (1)
```

For an explicit check of all cross terms, use

```
Box Z_s=-3(G3-G4),
Box^2 Z_s=-9G3+12G4.
```

Expanding S_s in (1) gives the original g--Hess cross terms and
-2kappa g G3 g^dagger, as well as the combined Hess--Hess term.
No source conservation was assumed in this operator reduction.

There is also a direct normalized-sector check. On scalar eigenvalue
lambda of L0,

```
S_s^dagger S_s=(2/3)L0(L0+3),
(-Box_tensor-2)S_s=S_s(L0+4).
```

Hence inversion of the tracefree scalar-derived tensor block gives
`6kappa S_s G0 G3 G4 S_s^dagger`, exactly the third term of (1).
The pure-trace block remains negative and separate. The vector-derived
tracefree block contains the remaining transverse vector square.
All pieces are already in the same full symmetric harmonic inverse;
there is no additional propagating scalar or fitted physical mode.

## What this changes in the continuation

The proposed vacuum continuation can use (1). Scalar quantities then
require only the already known masses0,3,4 with the same branches.
For their product use the displayed partial fraction combination,
not a product of causal or Wightman kernels. Only the transverse
vector square requires a mass derivative:

```
A_v^-2 P_T=-partial_mu[(-Box_vector+mu)^-1 P_T]|mu=2.
```

The normalizable analytic family and transverse projector must be
kept fixed consistently. Equivalently use the full-vector family and
the EXACT longitudinal subtraction above before taking the limit.
This reduces the continuation work; it does not prove the original
source's contour limit or the physical cut/edge identification.

## Independent published comparison, with a parameter dictionary

[Faizal, arXiv:1112.4369v1](https://arxiv.org/abs/1112.4369v1)
uses a different gauge parametrization. Substitution of n=3, radius1,
alpha=1,beta=-2 into its equation6 gives our E_H. Its inverse convention
then implies D_H=2kappa G_paper. In equations44--46 the combination
`n+(n-1)beta-(n-2)alpha beta/2` vanishes for that specialization, yielding
`X=-4G4/3`, `Y=0`, and `Z=-G3+G0/4+3G4/4`. These match the scalar
sector in (1). This is a specific equation-level cross-check, not an
acceptance of every printed normalization or a physical-cut theorem.
The paper uses Euclidean vacuum continuation and fastest boundary
falloff; it does not calculate our extended prepared source or entropy.

The [versioned PDF](../data/derived/holographic-bulk-harmonic-literature-20261025/1112.4369v1.pdf),
[text](../data/derived/holographic-bulk-harmonic-literature-20261025/1112.4369v1.txt)
and [retrieval receipt](../data/derived/holographic-bulk-harmonic-literature-20261025/faizal-retrieval-v1.json)
are retained. This supplies prior-literature context for the decomposition,
not evidence of novelty. The original candidate remains preserved.
