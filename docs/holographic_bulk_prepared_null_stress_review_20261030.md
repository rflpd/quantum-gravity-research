# Original Gaussian preparation: half-horizon null stress

Independent bounded review, 2026-10-30. Sole owned file; no agents,
numerical campaign or source change. Started11:51:09UTC,40%; stop12:00UTC
or quota35%/unknown. State coupling is lambda; affine horizon parameter
is alpha. This concerns the ORIGINAL n=1 free G5 state, not the n=2 mean
or the Oct24 mixed state. Core proof saved before the deadline.

## NS1. Wick coefficient and original labels

With C=sqrt(2pi), O_c=C int dz' dX' tau(z')f_c(X')phi(z',X')/sqrt(z'),
Q_c=(O_c^2-C0_cc)/sqrt(2). The full measure J contains the original ket
and reflected bra ONCE. For action S_E+lambda int dJ Q, normalized
first variation of the minimal null stress is
 delta_lambda<T_kk>(Y)|0=-sqrt(2) int dJ(c)[k partial L_c(Y)]^2,
 L_c(Y)=<phi(Y)O_c>_0 on its inherited preparation branch.
The connected Wick contraction is 2(k partial L_c)^2 and Q divides by
sqrt(2); the action supplies the minus sign. Fixed C0 has no variation,
and normalization removes the disconnected vacuum term. Minimal stress
has T_kk=(k partial phi)^2; no improved-stress derivative is inserted.

Both factors retain the SAME center c before integration. Real source
reflection gives L_Rc(t,x,z)=conjugate L_c(t,x,z), and likewise for a
real k derivative. A paired contribution is twice the real part of the
square, not its absolute square. Thus the original full response is real,
without a pointwise sign assertion or an extra ket/bra multiplicity.
G5 supplies a smooth normalized real-lambda state on a two-sided
neighborhood of zero; negative lambda is not forbidden by this formula.

## NS2. Image cancellation uniform through the closed wedge

For |t|,|x|,z<=a, z>=0 and original support |y'|>=g, 0<=z'<=R, set
D_v=(x-x')^2+(y'-it)^2+z^2+z'^2+2zz'v, -1<=v<=1.
If |t|<g/2, Re D_v>=3g^2/4; otherwise |Im D_v|>=g^2.
This uses z^2+z'^2+2zz'v>=0. Hence |D_v|>=3g^2/4 uniformly.
The square-root branch is continued from positive Euclidean separation;
for a fixed bank and nonzero real t its imaginary sign fixes the side.
No source weight is analytically continued.

The ORIGINAL Dirichlet kernel is sqrt(zz')/(4pi) times the difference
of the direct and reflected inverse square roots. Its exact identity is
 G(Y;z',X')=(zz')^(3/2)/(4pi) int_-1^1 D_v^(-3/2)dv.
Consequently L_c=z^(3/2) A_c, where
 A_c=C/(4pi) int dz'dX' z' tau(z')f_c(X') int_-1^1 D_v^(-3/2)dv.
Every prescribed finite observation derivative of A_c is uniformly
bounded on this closed wedge and over original centers. Differentiate
the kernel only: numerators are fixed-degree polynomials in X',z', and
the displayed denominator bound plus Gaussian moments dominates them.
The original integral int_0^R z'|tau(z')|dz' is finite. Nonzero bottom
tau(0), joins at R/2,R and nonanalytic flat cap weights cause no derivative
loss here. This proves smooth A_c up to z=0, including the wedge tips;
L_c itself retains its normalizable z^(3/2) power.

## NS3. Exact affine integral and endpoint power

Use the stated future generator with s=sech(ell), x0=a tanh(ell),
z0=a s, c_aff=s/sqrt(2), u=1+c_aff alpha and p=1/u:
(t,x,z)=(a(1-p),x0 p,z0 p). Its initial tangent is
z0[partial_t-(x0/a)partial_x-(z0/a)partial_z]/sqrt(2),
the declared normalized future-inward null normal. Affine geometry and
the horizon's transverse measure have a separate independent review;
the following exact scalar calculation uses that parameter, without
changing the center label c into the constant c_aff.

Put Atilde_c(p,ell)=A_c(a(1-p),x0 p,z0 p) and
B_c=(3/2)Atilde_c+p partial_p Atilde_c. Then
 partial_alpha L_c=-c_aff z0^(3/2)p^(5/2) B_c,
 int_0^infinity (partial_alpha L_c)^2 d alpha
   =c_aff z0^3 int_0^1 p^3 B_c^2 dp.
The same calculation with absolute values bounds its absolute integral.
All prescribed ell derivatives of B_c are uniformly bounded: derivatives
of x0,z0 are bounded, and t=a(1-p) is independent of ell at fixed p.
Normalized derivatives of s^4 are bounded as well. Thus for every fixed m,
 |partial_ell^m int_0^infinity delta_lambda<T_kk>|0 d alpha|
   <=C_m sech(ell)^4.
The state variation is exactly NS1, with only ONE J integral.

Writing the result without this shorthand, the primary's future candidate
force is exactly
 F_+(ell)=-2pi int_0^infinity delta_lambda<T_kk>|0 d alpha
  =2pi a^3 sech(ell)^4 int dJ(c) int_0^1 p^3 B_c(p,ell)^2 dp.
The sqrt(2) from Wick cancels the affine normalization. Reflected-bank
reality is as in NS1; no positivity or nonzero-value assertion follows.
For all finite m and 0<=delta<4, cosh(ell)^delta F_+ belongs to H^m(R)
and L1(R). In particular F_+ is a continuous anchored H^-1 force.

Cutting the affine integral at alpha=A leaves a centerwise absolute tail
 <=C sech(ell)^4/[1+A sech(ell)/sqrt(2)]^4.
Dominated convergence gives strong weighted L2 convergence for delta<4;
RT endpoint exhaustion is controlled by the same integrable envelope.
Finite center partitions converge in these norms by center continuity
of the Gaussian moments. These are limits of the ORIGINAL source;
no radial bottom, Gaussian tail or preparation endpoint was removed.

## NS4. A derivative-free finite-interval kernel identity

The parent's later simplification is exact. With source coordinates
(r,X,y), x0^2+z0^2=a^2 cancels the p^2 coefficient and gives
 D_v(p)=A0+p B_v,
 A0=X^2+(y-ia)^2+r^2,
 B_v=2(a^2-x0 X+i a y+z0 r v).
Therefore the B_c used in NS3 equals
 B_c(p,ell)=3N/(8pi) int r tau(r)f_c(X,y) A0
                         int_-1^1 (A0+p B_v)^(-5/2)dv dr dX dy,
N=sqrt(2pi). Indeed D-p B_v=A0 in
(3/2)D^(-3/2)+p partial_p D^(-3/2). This reuses the SAME continued
branch and NS2 gap throughout 0<=p<=1. It does not differentiate the
rough radial joins or replace the original source measure. The symbol
B_v here is a denominator coefficient, distinct from the integrated B_c.

## NS5. Genuine state tangent versus an entropy-shape identification

G3 supplies an additional controlled way to take the state derivative.
On the original source Hilbert space let Csrc be its trace-class
covariance and R_lambda=(I+sqrt(2)lambda Csrc)^-1. The vacuum-subtracted
covariance continued in the two OBSERVATION slots is
 Delta G_lambda(Y1,Y2)=-sqrt(2)lambda L(Y1)^t R_lambda L(Y2).
This is a complex bilinear transpose, not a Hermitian replacement.
NS2's bounds make each continued L and its derivatives source-Hilbert
vectors. Continuation from the gapped observation strip follows the
original G5 ket/bra prescription; no source weight is continued.
The difference is smooth at coincidence, so point-split minimal stress
can be taken on this difference without a new vacuum counterterm.

On a smaller closed two-sided lambda neighborhood,
||R_lambda||<=C and ||R_lambda-I||<=C|lambda|. Consequently the error
between the state difference quotient of the half-horizon stress and
NS1's derivative is bounded by C|lambda| sech(ell)^4. The same bound
holds after any fixed finite ell derivatives, using products of the
source-vector derivative bounds in NS3. Thus the vacuum-subtracted
half-null expectation has a strong state derivative in the weighted
spaces above. This is a stress-state statement at the FIXED original
preparation regulators, not a removal of those regulators.

Calling -2pi times that derivative the entropy shape force still requires
the original first-law/shape exchange and reference/region identification.
This review does not prove joint continuum entropy differentiability,
the opposite-horizon sign, null-to-normal conversion, gravitational/cut
terms or a QES. Nonanalytic weights obstruct none of NS1--NS5 because
only the separated observation kernels were continued. No isolated
midpoint vector, n=2 auxiliary mean or mixed-state force was substituted.

## NS6. Parent receipt and exact remaining scope

Read HF1--HF4 completely and rechecked frozen SHA256
974aeab399f046a7ba9fd59e282d24802764b4b421875415847f6c30975f5130.
ACCEPT its image identity, uniform gap and observation derivatives,
normalized Wick coefficient, reflected-bank reality, compact p integral,
sech^4 endpoint power and entropy-interpretation qualification. HF3's
affine geometry/transverse measure is explicitly conditional on its
separate review; only the stated initial tangent and scalar change of
variable were checked here. In HF3 distinguish c_aff=sech(ell)/sqrt(2)
from the center c in A_c and dJ(c); no frozen-file edit is needed.
NS4 verifies the parent's subsequently supplied linear-denominator
identity. NS5 adds the strong free-state stress difference-quotient bound
using G3; it is not attributed to the frozen HF candidate.

The actual source-specific half-horizon stress functional therefore has
a controlled stronger-than-H^-1 domain. This is a positive feasibility
result, not merely an unspecified force assumption. Its physical entropy
interpretation still needs the declared first-law/shape limit and the
original normal/horizon, reference and state mappings. Nothing here closes
the combined gravitational sewing/contact remainder or evaluates entropy.

Read receipts:
- actual_gaussian_sewing_family_20261025, G2--G5:
  a8b4bc80b4919e93590787b797440ea23636b155b27bd71edc4f052332901114
- modular_source_kernel_20261025, source and two-angle state convention:
  98ef6b781ecbd23f3e4d223f827fb8cba05a25adc98837a2cb9cef7791f8cac0
- interior_normal_results_20261015, source normalization/IBP:
  89b7be662a413ca47f36adeb3bbb13d5b2de98a75cc5438618fb7d5558be7d6a
- optical_source_domain_20261026, original bottom/gap data:
  22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df

## Operations

Direct guards UTC:11:51:09.923610,11:52:06.642328,11:54:11.327641,
11:55:22.144979,11:56:17.634838,11:57:20.330914,11:58:02.970794.
The11:52:06--11:54:11 interval was124.685seconds, a cadence lapse.
The live45second watcher does NOT cure that lapse. All other listed
intervals were below120seconds; quota remained40--39%, above stop35%.
Only this owned file was written. No source, frozen file or script changed.
Physics stopped11:58:02UTC; remaining work is operational closeout only.
Watcher60294 was confirmed live and repeatedly inspected, then stopped
with terminal exit130 at11:59:02UTC. Final direct guard11:59:03UTC:39%,
decision continue. No owned process remains; closeout before12:00UTC.
