# Why the Frozen Inverse Is Not a Homogeneous Mode Sum

October 4, 2026. This bounded argument accompanies the
[prospective tensor audit](holographic_bulk_covariance_protocol_20261004.md).
It identifies a pointwise operator obstruction, not a failure of the
physical paper or a completed observable. No state or propagator has been
silently replaced.

## Exact Separated Projector

Our frozen convention is L=-Box-2, with L_X U=P2 for the Euclidean TT
inverse. D'Hoker et al., equations (5.24) and (5.34)-(5.40), give the
contraction along the geodesic joining two distinct points. The archived
primary text and its receipt are inputs of the numerical report.
[Primary source](https://arxiv.org/pdf/hep-th/9902042v1).

Set x=(1+cosh d)/2>1 and v=x(x-1). For n=3 their expressions reduce to

\[
 n^a n^b n^{c'}n^{d'}(L_X U)_{ab c'd'}
 =S_0+S_1
 =\frac{-3(2x-1)+8v+3}{32\pi v^{5/2}}
 =\frac{4x-3}{16\pi x^{5/2}(x-1)^{3/2}}>0.
\]

Thus the nonlocal right-hand side is not only a coincidence delta. The
statement holds at every separated Euclidean geodesic distance for the
specified projector, not just at sampled points. This is a specialization
of a known projector formula, not a claim of new physics or originality.

For X=(1,0,0), Y=(3/5,0,0), x=16/15. The raised geodesic normals are
n_X^z=1, n_Y^z=-3/5. Consequently

\[
 (L_X U)_{zz,z'z'}=\frac{S_0+S_1}{(3/5)^2}
 =\frac{178125}{16384\pi}=3.460629179473127\ldots .
\]

The direct calculation differentiates the FULL bitensor in all three
observation directions before specializing the point. Differentiating
only a radially restricted component would miss transverse derivatives.
Separate tests contract the full tensor residual against both geodesic
normals at all three observation points and compare with the formula above.

## Independent Coordinate Operator

Let h be a covariant symmetric matrix in the observation indices, with
the source indices fixed. For g=delta/z^2, define the constant skew matrices
C_i by (C_i)_{0i}=1, (C_i)_{i0}=-1 for i=1,2. Direct connection contraction
and its algebraically reduced form give

\[
 \Box h=z^2\sum_{i=0}^2\partial_i^2h+3z\partial_z h
 +\sum_{i=1}^2\{2z[C_i,\partial_i h]
                 +C_i^2h-2C_i h C_i+h C_i^2\}.
\]

The first implementation explicitly forms Gamma, its derivatives and
both tensor-index connection terms, including the derivative-index
connection. The second uses this matrix formula. Controls are Box g=0,
Box diag(0,1,-1)=-2 diag(0,1,-1), and Box H[F]=-3H[F] for two independent
solutions of (Box-3)F=0. A generic non-TT off-diagonal field is also checked.
Agreement is numerical at high precision, not an interval proof.

## Necessary Condition and Its Limits

If a tensor covariance is literally a sum or spectral integral of free
Einstein modes f_k with L f_k=0 in each argument, it is a bisolution wherever
the sum defines that distribution. Its holomorphic continuation, if one
exists in a connected separated analytic domain and commutes with the
local differential equation, also obeys that homogeneous equation there.
Our U fails this necessary condition. Multiplying by 32 pi G or changing
a normalization cannot remove the nonzero residual. A purely local
coincidence contact cannot cancel its smooth separated tail either.

The selected paper's equations (4.27)-(4.30) define the complex/causal
kernel and diagram; equations (4.31)-(4.33) use homogeneous Einstein modes
and a symplectic cut. The literal unmodified substitution of our complete
inverse into that mode representation is therefore not licensed.
[Primary paper](https://arxiv.org/html/2512.11754v2).

This does not show that a constrained propagator is invalid. A nonlocal
gauge-fixed field can have constraint/projector contributions which are
not captured by that literal mode sum. Neither does it determine whether
a Lorentzian discontinuity removes any such contributions, whether they
vanish after quotienting or allowed smearing, or how boundary degrees of
freedom and surface terms complete the physical observable. Those are
separate questions. In particular, a nonzero Euclidean residual is not
by itself a nonzero physical commutator or a failed gauge-invariant result.

Our actual source H[F] is TT but has L H[F]=H[F], not zero; its boundary
domain matters and its tensor norm need not be finite. We cannot assume
the usual compact interior TT test space annihilates the projector tail
for this source. The earlier full Green identity correctly retains
Q=L A. It must not be replaced by the homogeneous symplectic term alone.

## Consequence for the Approved Goal

The compact ordered zero remains valid within its declared inverse and
contact scheme. Its equality to the physical selected diagram is still
unproved. The next decisive calculation is the projector or constraint
contribution after the actual contour continuation and source/boundary
pairing, including the surface term. First identify the precise propagated
field, source domain and allowed gauge quotient. Do not simply delete P2,
its scalar branch, or a boundary remainder to force a desired answer.

This is an obstruction to one intermediate identification, not completion
of the selected-diagram reproduction or the full order-G reconstruction.
