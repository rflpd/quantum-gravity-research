# Original-source half-horizon force: reviewed domain and entropy scope

2026-10-30. Final scoped synthesis, frozen with the accompanying receipt.
The full bulk reconstruction objective remains active and incomplete.
This is progress on its original n=1 matter/shape input, not a physical
entropy value, independent external peer review, or new physics.

## Accepted source-specific calculation

Keep the minimally coupled real scalar m^2=-3/4 in radius-one AdS3,
original radial/heat/cap profiles, same-center quadratic source and fixed
C0. Let J include the original positive ket and reflected bra exactly once.
For action S_E+lambda int dJ(c)(O_c^2-C0_cc)/sqrt(2), the exact first
state derivative is

 t_kk=-sqrt(2) int dJ(c) [k.partial L_c]^2,
 L_c(Y)=<phi(Y)O_c>_0.

This is a complex BILINEAR square on the continued source branch, not
an absolute square. The reflected full source makes the result real,
without proving a sign or a nonzero value. Vacuum subtraction and
normalization remove the disconnected fixed-background terms. The
minimal stress is retained; its conformal-value mass is not permission
to insert improved stress or a new phi^2 cut interaction.

For source(r,X,y), |y|>=g and0<=r<=R, the original image kernel gives
L_c=z^(3/2)A_c, with

 A_c=N/(4pi) int r tau(r) f_c(X,y) int_-1^1 D_v^(-3/2)dv dr dX dy,
 D_v=(x-X)^2+(y-it)^2+z^2+r^2+2zrv, N=sqrt(2pi).

The preparation gap bounds |D_v| below by3g^2/4 throughout the closed
finite observation wedge. All fixed finite observation derivatives of
A_c are uniformly bounded over the original compact source centers.
The actual Gaussian weights remain real functions of source coordinates;
they are not analytically continued or replaced by compact truncations.

## Exact horizon, normalization, and finite-interval representation

At RT let x0=a tanh(ell), z0=a sech(ell), a=tan(pi/8).
The parallel frame has n=z0 partial_t and outward m=z0(x0 partial_x+
z0 partial_z)/a. Put k_+=(n-m)/sqrt(2), k_-=(n+m)/sqrt(2).
Both null vectors have k_+.k_-=-1. For alpha>=0, c_aff=sech(ell)/sqrt(2)
and p=(1+c_aff alpha)^-1, the future affine ray is

 (t,x,z)=(a(1-p),x0 p,z0 p).

The past ray has negative t and initial tangent -k_-. Their transverse
measure is exactly d ell. The finite Poincare tip is at infinite affine
parameter, so replacing the integral by a finite time integral without
its Jacobian would be incorrect. With

 B_c(p,ell)=(3/2)A_c(a(1-p),x0 p,z0 p)
                 +p partial_p A_c(a(1-p),x0 p,z0 p),

the canonical future stress functional is

 q_+(ell)=-2pi int_0^infinity t_kk d alpha
   =2pi a^3 sech(ell)^4 int dJ(c) int_0^1 p^3 B_c(p,ell)^2 dp.

For the past ray the coefficient is minus2pi a^3 sech(ell)^4 and
A_c is evaluated at -a(1-p). Thus q_- has the opposite outer sign.
For chi=chi_n n+chi_m m the LOWER normal covector is

 k_n=(q_++q_-)/sqrt(2), k_m=(-q_++q_-)/sqrt(2),
 delta_shape S=int d ell(k_n chi_n+k_m chi_m).

Raising the time-normal index changes its sign. A Euclidean positive
pairing is not silently substituted for this Lorentzian dictionary.

For the actual FULL reflected G5 source, A_c(-t)=conjugate A_c(t) and
the full source integral of B_c^2 is real. EC4 independently accepts
q_-=-q_+, k_n=0, k_m=-sqrt(2)q_+. This uses both matched banks and is
not a property of a bank selected in isolation. It supplies no sign.

Numerical differentiation of A_c is unnecessary: x0^2+z0^2=a^2 gives

 D_v(p)=A0+p B_v,
 A0=X^2+(y-ia)^2+r^2,
 B_v=2(a^2-x0 X+iay+z0rv),
 B_c=3N/(8pi) int r tau f_c A0 int_-1^1(A0+p B_v)^(-5/2)dv dr dX dy.

The same continued branch and original integrals are retained. NS4
independently checked this later simplification; it is not an amendment
to the already frozen parent candidate. Here c_aff is an affine rate,
c a source-center label, and B_v a denominator coefficient, not B_c.

## Bounds and admitted limits

For every fixed finite m, |partial_ell^m q_+|<=C_m sech(ell)^4.
The same holds for q_-. Consequently cosh(ell)^delta q belongs to
H^m and L1 for0<=delta<4; in particular it is an anchored H^-1 force.
An affine cutoff alpha=A leaves absolute tail at most

 C sech(ell)^4/[1+A sech(ell)/sqrt(2)]^4.

Dominated convergence controls affine exhaustion and both RT endpoints
in weighted L2. Original same-center source partitions converge in these
norms; no radial bottom, Gaussian tail or preparation endpoint is dropped.

The actual G3 resolvent R_lambda=(I+sqrt(2)lambda Csrc)^-1 gives the
vacuum-subtracted two-point covariance

 Delta G_lambda(Y1,Y2)=-sqrt(2)lambda L(Y1)^t R_lambda L(Y2).

The transpose remains bilinear. On a smaller closed two-sided lambda
neighborhood, bounded R_lambda and R_lambda-I=O(lambda) prove a strong
state difference-quotient error O(|lambda|) in every fixed weighted H^m
above. This is a genuine original free-state stress derivative, at the
fixed preparation regulators, not merely a formal Wick insertion.

## Entropy interpretation and full-goal limit

NG5 admits q as the shape derivative of the FIRST-LAW LINEARIZED entropy
on compact profiles under its inherited canonical scalar cut/excision
prescription. The bounded functional has a continuous H1 extension.
The additional independent EC challenge accepts that limited scope and
proves a uniform transfer of the actual-source LOCAL excision estimate:

 ||Delta W_lambda||_Ck<=C_k|lambda|,
 |Delta <TT>_conn|<=C|lambda|(distance^-3+1),
 |local_cut_term|<=C|lambda| epsilon(1+|log epsilon|).

The first state derivative has the same cutoff bound without |lambda|;
the difference-quotient error has an extra |lambda|. Gaussian Wick
contractions use vacuum times Delta W and Delta W squared. Thus the
canonical LOCAL state-dependent cut contribution tends to zero uniformly
near the original state. This controls an actual contact limit, not an
assumed interchange of all entropy limits or all modular integrals.

For the requested perturbative coefficient the sufficient order is:
differentiate at EACH original common smooth regulator first, then take
the regulator limit of the COMPLETE coefficient. Relative entropy has
zero first-state derivative at each such regulator, including its shape
derivative. A theorem on nonlinear unregulated entropy differentiability
is therefore NOT a prerequisite. EC2's stronger uniform modular/BKM
shape bound is recorded as an optional route, not a compulsory obstacle.

The remaining mandatory gate is EC3: prove convergence of the ORIGINAL
regulated stress/shape coefficient INCLUDING its cut/contact terms to q.
Its actual connected TT response needs uniform control at distances of
order the cutoff from the cut, together with the bulk modular integral
and original transmission/domain variation. The whole-space HF/NS kernel
does not bound a conditional/interface covariance by itself. A physical
brick wall or a new cut interaction would change the question. The
primary's half-modular boundary term cannot be discarded because the
corresponding full-modular boundary term cancels.

NEXT: use the original conditional precision/Schur formulas S2--S10 and
the actual interface map to derive this regulated contact response, then
test its coefficient limit or identify its required finite term. Keep the
gravitational WN5 lateral/regulator/cut comparison in the same ledger.
Do not repeat the established horizon geometry, stress bounds or generic
first-law/Schur algebra. No large numerical campaign is justified yet.

The n=2 auxiliary mean is not the n=1 physical metric. The full state/
reference mapping, physical selected graviton volume PLUS surface,
original gauge/lateral/cut remainder, missing single-scalar metric-contact
and matter terms, and renormalized entropy sum remain open. No unknown
term has been inferred from the frozen replica coefficient. The finite
stress functional does not close any of those gaps by itself.

## Frozen inputs and operations

- Parent candidate:974aeab399f046a7ba9fd59e282d24802764b4b421875415847f6c30975f5130.
- Geometry review:9df62de2e6dcf25b8a88dbeaeb66e37a7dc17e0b351d7f10cee81795d3663673.
- Scalar review:41209fbe30ee9612e40acc90872410c79489814b089f49fb7bd232808d6a732d.
- Entropy-cut challenge:e6abefa83cd58999bba5d49f3bb165317764bb22ff0026f2a00ddbe4c2ba159f.

The source, geometry and cut reviews were read and their hashes rechecked.
Both initial reviewers and their watchers were closed. The interrupted
explanation turn preserved these final reviews and continuation state:
operational progress, with no additional scientific claim. This resumed
turn continues the full goal through synthesis and a targeted cut challenge.
The prior geometry reviewer records146.990s and scalar reviewer124.685s
direct-quota lapses. Watchers do not excuse those lapses. Current reserve
is30%, with mandatory stop at35% or unknown. Parent resumed direct checks
12:03:33,12:04:11,12:05:00,12:05:52,12:06:36,12:07:18,12:08:59,
12:09:37,12:10:30 and12:11:20UTC stayed within120s; maximum101.172s.
Final cut reviewer maximum114.028s complied. The full final cut review
includes its explicit perturbative scope correction after the12:11
scientific-work deadline; it records no new derivation during closeout.
Both reviewers are closed. Parent watcher4008 was inspected live and
stopped with exit130. Latest direct12:11:20UTC38% weekly remaining;
recheck before continuation. No new numerical campaign or external
messages were run. One requested historical argument path was absent;
the actual saved protocol/review were located. The goal is incomplete.
