# n=2 exterior map, frame and pullback energy

2026-10-30. FINAL; geometry and integral comparison complete.
Sole new file. Deadline10:28 UTC. No agents.
Target: GT4 geometry and integral comparison, not a physical cut theorem.

## EG1. Uniform bottom geometry on the entire original gapped banks

Use normalized cell0 boundary h(zeta)=(zeta+sqrt(zeta^2-a^2))/2, with
the root asymptotic to zeta on the slit plane and ORIGINAL bank labels.
It satisfies zeta=h+a^2/(4h), |h|>a/2. On |Im zeta|>=g its derivatives
of every fixed finite order are bounded, h' is bounded away from zero,
and h=zeta+O(1/zeta), h'=1+O(1/|zeta|^2) at infinity. Indeed
1/h'=1-a^2/(4h^2) gives |h'|>=1/2; upper/derivative bounds follow
from compactness away from the slit endpoints plus this infinity expansion.

Write d=|h'|, ell=h''/h', H=1+r^2|ell|^2/4. The exact forward map is
U=r d/H, Z=h-r^2 h' conjugate(ell)/(2H). Consequently U/r is uniformly
positive and bounded for0<=r<=R on both gapped banks, in THIS normalized
cell chart. A different cell is its fixed target isometry, not a claim
that its height in the same Poincare chart has the identical bound.

With M=[[Re S,-Im S],[-Im S,-Re S]], S=3a^2/[2(a^2-zeta^2)^2],
the exact pullback metric is r^-2[dr^2+A(r,X)^2 dX^2],
A=I-r^2 M/2, k=r^2|S|/2<=3r^2/(16g^2).
Choose r_b<=g, then shrink it as needed below. On0<r<=r_b,
k<=3/16 and 247/256<=det A=1-k^2<=1. Thus
E^*dV=(1-k^2)r^-3 dr dX, with uniformly comparable volumes and no fold.

## EG2. Bottom multiplicity is bounded, not inferred from the determinant

Let j(Z)=Z+a^2/(4Z). For sufficiently small uniform r_b the displayed
Z differs from h(X) by O(r^2), so |Z|>=a/4 and j(Z) lies in the same
bank enlarged to |Im zeta|>=g/2. Define the target flattening
F(U,Z)=(U/d(j(Z)),j(Z)), using the same slit-plane d there. Then
F composed E=(r+O(r^3), X+O(r^2)); its full first derivative is I+O(r)
uniformly on the two banks. These error bounds follow by differentiating
the exact map, using the uniform finite derivative bounds in EG1.
Shrink r_b until ||D(F composed E)-I||<=1/2.

Each domain (0,r_b) times {y>=g}, or {y<=-g}, is convex. Integrating
the derivative along a straight segment shows F composed E is co-Lipschitz
there, hence E is injective on each bank. The flattened y coordinates
differ from original y by at most C r_b^2<g/2, so the two bank images
cannot coincide either. Thus bottom multiplicity is at most ONE per cell.
Finite target-isometric cells give multiplicity at most their number;
their images may overlap and are not silently counted only once.

## EG3. Images avoid the ENTIRE critical set; positive-r infinity

Let C_+ be any fixed compact neighborhood of the entire critical image
on which the exterior scalar cutoff need not equal1. It includes every
bank and cell, not only the cell presently parameterized. For each of
the finitely many target isometries I_j, I_j^-1(C_+) is interior compact.
Its normalized height has positive minimum m_j. Since U<=C_d r, choose
r_b still smaller so C_d r_b<min_j m_j/2. Every bottom image I_j E(r,X)
then avoids C_+, uniformly over the WHOLE bank. In fact the height ratio
gives a positive hyperbolic separation. This remains true on a slightly
larger collar, as required for cutoff/derivative arguments.

For |X| large and0<=r<=R the exact normalized map satisfies
E(r,X)=(r,X)+O(1/|X|), DE=I+O(1/|X|^2), with corresponding finite
derivative expansions, uniformly in r. Choose L large enough that its
far images avoid every I_j^-1(C_+), and k<=1/2 there. These are explicit
consequences of h=zeta+O(1/zeta), ell=O(|zeta|^-3), not of a global inverse.

The far map is injective on the gapped-bank union once L is sufficiently
large. If two far labels have equal images, E-Id=O(1/L) makes their
Euclidean distance O(1/L). Opposite banks are then impossible (gap2g).
Their joining segment lies in the same convex bank and has |X|>L/2.
There DE-I is uniformly smaller than1/2; integrating along the segment
contradicts distinct labels with equal images. This works for0<r<=R,
in particular the positive-r endpoint strip r_b<=r<=R. Thus each cell
has multiplicity at most one on this far domain; finite sums have bounded
multiplicity even if their target images overlap.

The full supported forward map is proper over interior compact targets:
normalized horizontal infinity leaves every compact set; on bounded X,
U/r is positive and bounded, so r->0 reaches only the conformal boundary.
Each inverse-isometric target compact has the same property. This does
NOT assert injectivity in the intervening fold-containing region.

## EG4. The actual radial parallel frame and derivative estimate

On the bottom and far regions A is invertible with uniformly bounded
inverse. Set T=r partial_r and e_i=r(A^-1)_{ji} partial_Xj. This is
orthonormal for the exact pullback metric. It is RADIAL PARALLEL, not
merely a bounded rotation of an orthonormal frame: A commutes with A_r,
and the horizontal radial Christoffel matrix is A^-1 A_r-I/r.
Differentiating r A^-1 along r partial_r cancels that Christoffel term
exactly. Thus nabla_T e_i=0 and nabla_T T=0. Its target pushforward is
the chosen radial parallel frame; subsequent fixed target isometries
preserve every statement. No uncontrolled X-dependent frame gauge is used.

The coframe is dr/r and A_ij dXj/r. Its structure coefficients depend on
A,A^-1,r A_r and r partial_X A, all uniformly bounded in these regions.
Consequently the orthonormal connection coefficients are uniformly
bounded. On the bottom, A_X=O(r^2), A_r=O(r), and its shape matrix is
-I+r A_r A^-1=-I+O(r^2), uniformly over the full bank. On the far strip
the same bounds follow from the finite infinity expansions and r<=R.

For F_alpha=<grad L(E),E_*e_alpha>, the covariant chain rule gives
r partial_Xj F_alpha = Hess L(E_*r partial_Xj,E_*e_alpha)
                       + <grad L,nabla_(E_*r partial_Xj) E_*e_alpha>.
Since r partial_Xj=A_ij e_i, this proves
 |F|+r|partial_X F| <= C (|grad L|+|Hess L|) composed with E.
Also r partial_r F_alpha=Hess L(T,e_alpha) in target notation, by
radial parallelism. Thus positive-r strips have the full W1,2 comparison,
including the radial derivative. These inequalities extend from smooth
L to H2 on the relevant open target region by approximation and the
bounded-multiplicity area formula; no generic Sobolev trace is taken.

## EG5. Integral comparison, including overlaps and every finite cell

Let eta be the scalar exterior cutoff, equal to1 off C_+, and choose the
bottom/far domains as in EG3. For each cell use its isometric pushforward
frame and original labels. Write G=|F|+r|partial_X F|. EG4 and the exact
volume formula give, with d_0>0 the uniform lower determinant bound,
 integral_domain r^-3 G^2 dr dX
 <= C/d_0 integral_domain [(|grad L|+|Hess L|)^2 composed E] E^*dV
 <= C m/d_0 integral_image (|grad L|+|Hess L|)^2 dV
 <= C m/d_0 ||eta L||_H2^2.
Here m is the actual multiplicity bound, at most one per individual
bottom/far cell domain, or the number of cells after summing. If domains
are added with overlap, their finite covering multiplicity is counted as
well. The area formula is applied to local diffeomorphisms on precisely
these regular regions, never inverted through a fold. This proves an
integral estimate, not just a pointwise metric comparison.

On the WHOLE bottom bank it gives exactly
 H(X)^2=integral_0^{r_b} r^-3 (|F|+r|partial_X F|)^2 dr,
 H in L2(dX), uniformly in original centers when the scalar H2 norm is.
On r_b<=r<=R, |X|>L, the weights and r factors are uniformly equivalent
to constants; the additional radial estimate in EG4 gives F in W1,2
of original labels. The bounded-X positive-r remainder is a compact
endpoint region; T4--T6 supply its W1,3/2 control with all folds retained.
These domains partition estimates only; no source or endpoint is removed.

## EG6. ES1--ES3 scalar receipt and GT4 interface

Read ES1--ES3 completely at SHA256
f44c098decb70efdf6b4ac1c0ab31325cfc0c2337207aa108447a79993902db7.
ACCEPT: compact fold forcing in L6/5 and regular forcing in L2 give
global H^-1 forcing. The scalar gap makes P_phi coercive on H1, so the
actual proper L is H1. The exact commutator
P_phi(eta L)=eta mu-(Delta eta)L-2 grad eta.grad L is L2 when eta's
transition avoids the entire critical image. Since eta L is L2, the
complete elliptic domain gives global H2. There is no assumption that
L itself is H2 through the fold and no suppressed boundary homogeneous
solution. Finite isometries and original compact centers preserve the
uniformity used in this estimate. EG1--EG5 discharge ES3's geometric
hypotheses and the displayed GT4 pullback-energy obligation.

## EG7. Complementary endpoint review and final scope

Targeted read of the working EP1--EP4 endpoint review, captured SHA256
4c367ebfaeb45705c7da4446067190c90b0fe807d66e93aa41c8dcf27fb1619a.
This is a working-version receipt, not a claim about later appended text.
Its EP1 geometric premises now follow from EG1--EG5. Its normalization
B_perp=sqrt(pi) f(r^-1 C_r-r D_r) and
partial_s B_parallel=-2sqrt(pi) f E_r follow from the original FM
a_t, sqrt(2) and sinh Jacobi factors. The two lower-limit terms in
partial_s B_perp+B_perp cancel. Its EP3 weighted Cauchy--Schwarz and
L2 times L3 -> L6/5 conversion have the stated exponents. Its EP4
shape correction is exactly -I+r A_r A^-1 from EG4, and
ds dX=r^2 dV/det A on each regular branch. Symmetric mixed slots retain
their factor2. These checks accept the stated interface and bottom
coefficient formulas; the complementary review owns the full endpoint
assembly and its eventual exterior preparation verdict.

PROVED HERE: actual uniform bottom and horizontal-infinity geometry,
bounded multiplicity, properness over interior compact sets, avoidance
of ALL compact cell caustics, radial parallel frame derivative bounds,
and the integrated GT4 pullback estimate. ES1--ES3 are accepted at their
exact hash above. Every original bank, cell, endpoint and compact center
remains; splitting the estimates changes no physical source or C0.

This does not upgrade the compact fold source to H^-1. A finite indefinite
full-K pairing, if the complementary exterior assembly closes, does not
by itself supply the old coercive H1 seam-source Gaussian domain, a
physical state or cut, ordered/RT extension, replica continuation, or
entropy. Those implications require their own arguments.

## Operations and input receipts

Fresh direct10:15:59.685835 UTC51%;10:17:08.014891 UTC51%.
Further direct checks (UTC):
10:18:53.989344 50%, gap105.974453 s;
10:19:34.617014 50%, gap40.627670 s;
10:22:09.090055 50%, gap154.473041 s, VIOLATION during derivation;
10:22:16.971105 50%, gap7.881050 s;
10:22:52.848544 50%, gap35.877439 s;
10:24:01.720938 50%, gap68.872394 s.
The154.473041 s lapse is explicitly recorded; the watcher does not cure it.
Watcher10044 confirmed live10:16:01.471981 UTC51% and inspected.
Read checkpoint heads, full GT1--GT5 and FG1--FG6; targeted C1--C5.
GT SHA63d90a3e88ee7ae054dfd7f38c41c1bab5c991f657c04d6ca23d39ed09f4912d.
FG SHAf3f33cf4131a89f0a4eb05dae0c3febfe2520ab158923182028be1ce0d7012be.
C SHA1f0535591fce9809585a01022258a7b99903ec33edb1af9bf82e2b94f51df494.

Final direct receipts:10:25:19.219058 UTC50%, gap77.498120 s;
10:25:39.918110 UTC50%, gap20.699052 s. Maximum direct gap154.473041 s
is the one recorded violation; all other gaps<=105.974453 s.
Watcher10044 repeatedly inspected through10:25:14.711577, all readings
continue, and stopped10:25:39 with confirmed exit130. No unknown or
threshold occurred. Research and owned processes stopped before10:28.
No agents, external literature, scripts, tests or frozen-file edits.
Only this review was written; final hash is reported separately.
