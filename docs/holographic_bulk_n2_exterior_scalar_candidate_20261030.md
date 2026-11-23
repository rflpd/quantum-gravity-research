# Actual scalar H2 control outside the compact critical image

2026-10-30. Parent candidate for independent challenge. Fixed n=2,
original source, all banks/cells and original compact center measure.
This supplies a target-space estimate; it does not assume a source-map
pullback or prove the preparation tensor's exterior bound by itself.

## ES1. Global scalar form domain

Let C be the entire compact critical image and mu the original physical
forcing. The frozen GT1/CF estimates decompose mu into a compact fold
piece in L6/5 and a regular piece in L2(H3). For the latter, in each
cell's normalized coordinates mu=U^(5/2)nu: near the bottom its squared
volume density is O(U^2)dU, and its horizontal tails are Gaussian.
Away from the compact critical image all supported compact inverse
patches have bounded Jacobian; the far-label Jacobian approaches that
of the identity. Finite actual target isometries preserve these norms.

Thus mu belongs to global H^-1. This assertion uses the summed forward
source, including all preimages; it never divides by a zero fold Jacobian.
For P_phi=-Delta_g-3/4, the H3 scalar gap gives

 q_phi[u]=||grad u||_2^2-(3/4)||u||_2^2
          >=(1/4)||grad u||_2^2,

and controls the complete H1 norm. The proper inverse therefore gives
the actual L=P_phi^-1 mu in H1 globally, by form duality/coercivity.
Its boundary condition is the already chosen proper inverse; no new
homogeneous solution or boundary source is introduced.

## ES2. Cutoff commutator, retaining all terms

Choose a smooth eta that is zero on an open neighborhood of C, equals1
outside a larger compact neighborhood, and has its transition strictly
away from C. Then eta mu is globally L2, by ES1's regular-source bounds.
The distributional product obeys exactly

 P_phi(eta L)=eta mu-(Delta_g eta)L-2 grad eta . grad L.

The last two terms are L2 because eta has bounded compactly supported
derivatives and L is H1. Also eta L is L2. The complete elliptic domain
of P_phi on H3 consequently implies

 ||eta L||_H2 <= C_eta (||eta mu||_2+||L||_H1).

This includes all regions approaching the conformal boundary, large
height and horizontal infinity outside that compact neighborhood. It is
an INVARIANT target-space statement; one need not give the scalar field
a Gaussian tail or assume a pointwise normalizable boundary expansion.
The same argument holds for finite cell sums and uniformly over the
original compact center set. Multiplying by eta is a proof decomposition;
the physical L and preparation are not replaced by eta L.

## ES3. Exact interface to the remaining geometric task

On any label region mapping into eta=1, the target gradient and Hessian
of L have global L2 control. To infer GT4, the actual forward map must
have uniformly bounded multiplicity, hyperbolic volume comparable with
r^-3 dr dX, and a radial parallel frame satisfying

 |F|+r|partial_X F| <= C (|grad L|+|Hess L|) composed with E,
 F=components of grad L(E) in that frame.

If these hold on the whole bottom bank, the area formula gives the
required integral of r^-3(|F|+r|partial_X F|)^2. The positive-r horizontal
tail needs the corresponding comparison. Neither comparison follows
from ES2 alone. A near-boundary label region might otherwise map toward
another cell's caustic; the geometry review must exclude that uniformly.

This candidate proves no metric H2 source bound, physical RT trace,
ordered covariance, replica continuation or entropy coefficient.

Input receipts:
- GT1--GT5, full exterior review:
  63d90a3e88ee7ae054dfd7f38c41c1bab5c991f657c04d6ca23d39ed09f4912d.
- CF1--CF6, actual scalar covariance/domain:
  8f296a4a7e1007d7edaa6306243359ce675c5bba006e6bf7b669dd56ca5608b2.
- C1--C7, compact critical image and actual cells:
  1f0535591fce9809585a01022258a7b99903ec33edb1af9bf82e2b94f51df494.

No new source parameter, numerical campaign or frozen-file edit.
