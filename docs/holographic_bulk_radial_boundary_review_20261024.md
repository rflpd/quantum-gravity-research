**Independent bounded radial boundary-form review — 2026-10-24.**

**Accept the proposed boundary form, its minus sign and factor two, and
both synthetic source families under the fixed-regulator, continuous-plane
endpoint hypotheses below.** The full stress pairing is independent of
the admissible cutoff profile. The sourced FG constraints give a useful
alternative correction and a manifestly Hermitian radial form, including
the proposed symmetric kernel `min(z,t)/max(z,t)`. No extra planar-infinity
or upper-radial term survives for these sources. The lower conformal-boundary
term generally survives and cannot be erased by a proper-gauge theorem
applied to the original, possibly non-L2 vector.

**Identification with the selected original Hilbert inverse remains
conditional on the separately assigned metric-domain and uniqueness
proof.** This review does not prove that theorem, extend the metric to a
finite global diffeomorphism, or identify the conformal boundary with an
actual modular QES surface. A finite-region or wedge calculation must keep
its own faces and physical surface terms.

Only this review is written. The analytic inputs read were the
[prospective construction](holographic_bulk_radial_hilbert_next_20261024.md),
the complete [FG reduction](holographic_bulk_fg_einstein_reduction_20261024.md),
the [regulated gauge review](holographic_bulk_regulated_gauge_review_20261024.md),
the [fixed-regulator source/domain bounds](holographic_bulk_finite_regulator_tt_domain_review_20261015.md),
the [preparation moments](holographic_bulk_preparation_tail_argument_20261015.md),
their [independent endpoint review](holographic_bulk_trace_domain_independent_review_20261015.md),
and the [interior normal variation](holographic_bulk_interior_normal_results_20261015.md).
The source estimates are for the declared original continuous preparation,
with fixed positive heat/cap widths, the original C2 upper-compact radial
weight and its lower tail, and a finite source measure on compact centers.
They are not estimates for an unmodified periodic FFT source or the older
shifted-wall source. Constants need not be uniform under regulator removal.

Use radius-one Euclidean H3, real nonzero `kappa=8pi G`, and conventions

```text
g=z^-2(dz^2+dX^2),             E[h]=kappa T,
H=z^2 h,                      h_R,ij=z^-2 R_ij, h_R,za=0,
<T,h> = integral dz d2X z^-1 sum_ab conjugate(T_ab) H_ab.

f(X)=integral d2p/(2pi)^2 exp(ip.X) fhat(p).
```

The sum includes both copies of a mixed component. All displayed pairings
are antilinear in source 1 and linear in source 2. For real fields this is
the original real bilinear form. In a real bilinear Fourier convention the
first factor instead carries momentum `-p`; using two unconjugated `+p`
amplitudes is incorrect. Let `p=|p|`, `n=p/p`, and `t` be a perpendicular
unit vector. A component labelled `TT` below means `t_i Q_ij t_j`, not
the bulk transverse-traceless projection.

The radial solution and its boundary moments are

```text
S_ij=2kappa(delta_ij T_kk-T_ij),
R(z)=(1/2) integral_z^infinity (t-z^2/t) S(t) dt,
Q=(1/2) integral_0^infinity t S(t) dt,
R2=-(1/2) integral_0^infinity S(t)/t dt,
R=Q+z^2 R2+O(z^3).
```

The trace in `S` is spatial. For the original source `Tprep_ij=0`, so the
spatial forcing can be obtained from `Tbulk_ij`; this does not discard
`Tprep_zz,Tprep_zi` from conservation, the full equation, or the boundary
pairing. The full FG equations and the upper-end residual conditions in
the reduction are required when declaring this tail a solution.

For each nonzero momentum the vector data are exactly

```text
sigma=Q_TT/2,
epsilon=(i/(2p))(Q_LL-Q_TT)n+(i/p)Q_LT t,
xi0^z=z sigma,                  xi0^i=epsilon_i-z^2 partial_i sigma/2,
xi=chi(pz)xi0.
```

In physical space the products with `chi(pz)` mean Fourier multipliers,
not multiplication by an X-dependent scalar. The uncut tangential Lie
derivative has `A=-Q`, `B_ij=-partial_i partial_j sigma`. The full cutoff
correction is

```text
H_g,ij=chi(pz)(-Q_ij+z^2 p_i p_j sigma),
H_g,zz=2z sigma partial_z chi(pz),
H_g,zi=partial_z chi(pz)(epsilon_i-z^2 i p_i sigma/2).
```

Both normal expressions are required. They follow directly by
differentiating the full vector and are not optional FG data. Locally
`E[Lie_xi g]=0`; no assertion about a Hilbert gauge quotient is needed
for that differential identity.

For the estimates here, a sufficient admissible class is smooth real
`chi` with `chi(0)=1`, `chi(s)=1+O(s^3)`, `chi'(s)=O(s^2)`, and rapid
decay at infinity together with its needed derivatives. Both

```text
chi_m(s)=exp(-s) sum_(j=0)^m s^j/j!,     m=2,3,
d chi_m(pz)/dz=-p exp(-pz)(pz)^m/m!
```

belong to this class. These are sufficient hypotheses, not a claim that
the pairing alone requires the full near-zero metric-domain conditions.

**The source endpoint bounds suffice for the flux calculation without
putting the vector in L2.** Here all slice norms in the next formulas
apply to covariant coordinate components, not orthonormal components.
The established leg bounds give, near zero,

```text
||Tbulk_ab(z)||_1 + ||Tbulk_ab(z)||_2 = O(z),
||Tbulk_zi(z)||_1 + ||Tbulk_zi(z)||_2 = O(z^2),
Tprep_zz=t0+O(z^2),             Tprep_zi=z u_i+O(z^3),
Tprep_ij=0.
```

The preparation remainders hold in L1 and in the needed spatial Sobolev
norms. Indeed the moment multipliers and their spatial derivatives acting
on the smoothed leg are bounded, while each preparation term has an
explicit Schwartz factor or its derivative. The moment identities
`U'=-w'(z)(z P_z+P/2)`, `V'=-w'P`, `W'=-2z V`, with `P=O(z)`, give the
stated remainders. Thus for the total source

```text
Tzz -> t0 in L1,               Tzi/z -> u_i in L1.
```

The extra power in the bulk mixed component follows from
`partial_z L=O(z^(1/2))` and `partial_i L=O(z^(3/2))` in the requisite
slice norms; there is no mixed background metric term. It is needed to
justify that only preparation contributes to `u` for this source.

At large z the preparation vanishes. The Poisson estimates give
orthonormal leg and first-derivative L2 norms `O(z^-1/2)` and supremum
norms `O(z^-3/2)`. Products, with the additional coordinate conversion
`T_cov=z^-2 T_orth`, imply

```text
||T_ab(z)||_1=O(z^-3),
||T_ab(z)||_2=O(z^-4),          ||T_ab(z)||_infinity=O(z^-5).
```

These estimates include the whole plane at each z. Spatial derivatives
have the corresponding bounds, with additional upper-end decay. The
L1 bound uses the product of two leg L2 bounds; it is not inferred from
an L2 bound for T on a plane of infinite area. Uniform estimates on the
finite middle radial interval complete the statement.

Consequently the displayed moments satisfy `Q,R2 in L1 cap H^s(R2)`
for each needed finite spatial order s. Near zero their integrands in
L1 and H^s have orders `t^2` and `1`; at infinity the L1 integrands have
orders `t^-2` and `t^-4`. In particular `Qhat` is bounded at low p and
has enough weighted Fourier integrability at high p. Also

```text
R=Q+z^2 R2+O(z^3),             R'=2z R2+O(z^2),
||R(z)||_2=O(z^-2),            ||R'(z)||_2=O(z^-3) at infinity,
||R(z)||_infinity=O(z^-3) at infinity.
```

The lower expansions hold in the required slice norms. These are
stress-pairing and radial-integration estimates, not a replacement for
the separately assigned H1 metric proof.

At low momentum `epsilonhat=O(Qhat/p)` is locally integrable in two
dimensions, since `d2p=p dp dtheta`; it need not be square integrable.
High-frequency Sobolev bounds give integrability there as well. Thus
epsilon is a bounded continuous field defined by its Fourier integral.
No delta-supported zero mode or arbitrary constant vector is added.
Sigma and the spatial derivatives used here are bounded too. Fourier
integration with the cutoff gives

```text
near z=0:  ||xi^z||_infinity=O(z),  ||xi^i||_infinity=O(1),
at infinity: ||xi^a||_infinity=O(z^-1).
```

For the upper estimate the three relevant Fourier integrals scale as
`z integral p dp |chi(pz)|`, `integral dp |chi(pz)|`, and
`z^2 integral p^2 dp |chi(pz)|`; each is `O(z^-1)`.
Only boundedness of Qhat is needed in these integrals. The same reasoning
gives `||H_g(z)||_infinity=O(z^-2)` at infinity. Near zero its tangential,
mixed and radial components are respectively `O(1),O(z^2),O(z^3)`.

These bounds also prove absolute convergence of the two separate
pairings `<T1,h_R[T2]>` and `<T1,Lie_xi2 g>`, despite their metrics not
separately being L2 at the lower end. Their lower radial absolute
densities are bounded: the tangential one uses `Tij=O_L1(z)`, while the
normal gauge terms have densities `O(z^2)`. Their upper densities are
bounded by `O(z^-7)` and `O(z^-6)`, respectively. This justification
depends on the stated source estimates, not merely on conserved L2
source membership.

**A direct exhaustion gives the proposed boundary term.** On a finite
region, conservation of the complete first source gives

```text
integral_Omega dvol conjugate(T1):Lie_xi2 g
 =2 integral_boundary dS n_a conjugate(T1^{ab}) (xi2)_b.
```

For a horizontal face define

```text
F12(z)=2 integral d2X z^-1 conjugate(T1_zb(z)) xi2^b(z).
```

The horizontal boundary contribution on `delta<z<Z` is
`F12(Z)-F12(delta)`: the lower outward unit normal is `-z partial_z`.
There is no missing power of z: raising the stress, lowering xi and
including the induced measure gives exactly `z^-1 T_zb xi^b`.

Planar infinity can be removed with a smooth cutoff `eta_L(X)` whose
gradient is bounded by `C/L`. Its possible error is bounded by

```text
(C/L) integral_0^infinity dz z^-1
       sum_(i,b) ||T1_ib(z)||_1 ||xi2^b(z)||_infinity.
```

This integral is finite uniformly in the horizontal cutoffs: near zero
the spatial-spatial contribution is `O(1)` and the spatial-normal
contribution `O(z)`; at infinity both are bounded by `O(z^-5)`.
Therefore the error tends to zero, including joint planar/radial
exhaustions. This is an integrated exhaustion proof, not an unsupported
claim about flux on every sharply chosen coordinate cylinder.

The upper face obeys `|F12(Z)|<=C Z^-5`, so it vanishes. At the lower
face, dominated Fourier convergence gives

```text
xi2^z/z -> sigma2 uniformly,
xi2^i -> epsilon2_i uniformly.
```

The source L1 limits therefore give

```text
F12(0)=2 integral d2X [conjugate(t0_1) sigma2
                       +conjugate(u1_i) epsilon2_i].
```

The `-z^2 partial_i sigma/2` part of xi contributes zero to this limit;
retaining it before taking the limit was nevertheless necessary. There
is no interface term at the preparation endpoint: the original moments
vanish there and the total source is distributionally conserved across
it. Thus, writing `C12` for the correction,

```text
C12=-2 integral d2X [conjugate(t0_1) sigma2
                       +conjugate(u1_i) epsilon2_i],

B12=<T1,h_R[T2]>+C12=<T1,h_R[T2]+Lie_xi2 g>.
```

Fourier transformation of C12 uses measure `d2p/(2pi)^2` and conjugation
on both first-source factors. Its apparent `1/p` term is integrable at
zero. The sourced constraints below in fact imply `uhat=O(p)` for these
sources because R2 is L1. None of this permits declaring epsilon L2.

For two admissible profiles, their vectors have the same limiting sigma
and epsilon. Apply this same finite-region identity to their difference:
the planar and upper terms vanish and the lower term is zero. Hence

```text
<T1,Lie_(xi_chi-xi_chitilde) g>=0.
```

This proves profile independence at the pairing level. It does not
assume that either original vector belongs to the proper-gauge core.

**The sourced constraints remove epsilon from the correction and prove
reciprocity.** To distinguish source labels from a radial Taylor
coefficient, write `P_r=R2[T_r]`, `Q_r=Q[T_r]`, and `R_r=R[T_r]` in the
next formulas. Define the spatial trace reversal and sesquilinear form

```text
J A=delta tr A-A,              J^2=Id, J*=J,
K(A,B)=integral d2X conjugate(A):J B
      =integral d2X [conjugate(tr A) tr B-conjugate(A):B].
```

J is the operator called P in the parent's symmetric-form proposal;
it is denoted J here to avoid confusing it with P_r. In two spatial
dimensions it is an isometry on symmetric matrices. The full sourced
FG boundary constraints give

```text
M_i[P_r]=kappa u_r,i,
tr P_r+D[Q_r]/2=-kappa t0_r,
M_i[A]=partial_j A_ij-partial_i tr A,
D[A]=partial_i partial_j A_ij-Delta tr A.
```

Do not replace these by the vacuum constraints on P_r. Use
`partial_i epsilon_j+partial_j epsilon_i=-Q_ij+2sigma delta_ij`
and integrate by parts on the plane. The same cutoff argument applies
since P_r is L1 and epsilon is bounded. One obtains

```text
integral [conjugate(t0_1) sigma2+conjugate(u1) . epsilon2]
 =-(1/(2kappa)) {K(P1,Q2)+integral conjugate(D Q1) sigma2}.
```

Here `Dhat[Q]=p^2 Q_TT=2p^2 sigmahat`, including its positive sign.
Therefore the corrected boundary expression is

```text
C12=(1/kappa) K(P1,Q2)
       +(2/kappa) integral d2X conjugate(grad sigma1).grad sigma2
   =(1/kappa) K(P1,Q2)
       +(1/(2kappa)) integral d2p/(2pi)^2 p^2 conjugate(Q1_TT) Q2_TT.
```

This verifies the parent's proposed `beta12`, with its J/P notation.
It removes the singular vector from evaluation. The second term must
not be dropped: it comes from `D[Q]/2` in the sourced Hamiltonian
constraint. The transverse projection defining sigma remains nonlocal
on the plane, although it is a bounded angular Fourier multiplier.

For the bare radial term, `T_sp=J(LR)/(2kappa)`, where
`L=partial_z^2-z^-1 partial_z`. Since `LR/z=partial_z(R'/z)`, radial
integration by parts yields

```text
A12:=<T1,h_R[T2]>
 =-(1/kappa) K(P1,Q2)
   -(1/(2kappa)) integral_0^infinity dz/z K(R1'(z),R2'(z)).
```

The upper endpoint is zero by the slice estimates; the lower endpoint
is exactly `-K(P1,Q2)/kappa`. The derivatives on R1 and R2 here are
radial derivatives of the two responses, not Taylor coefficients.
Combining with C12 gives

```text
B12=-(1/(2kappa)) integral_0^infinity dz/z K(R1',R2')
       +(2/kappa) integral d2X conjugate(grad sigma1).grad sigma2.
```

Both terms are manifestly Hermitian. In particular the bare radial
antisymmetry is exactly canceled by the correction's `K(P1,Q2)` term;
there is no separate reciprocity defect. This is Hermiticity, not a
positivity assertion: K is indefinite. The radial integral converges
with lower density `O(z)` and upper density `O(z^-7)`. If
`D_r^2=integral dz/z ||R_r'||_2^2` and `G_r=||grad sigma_r||_2`, then

```text
|B12| <= D1 D2/(2|kappa|)+2 G1 G2/|kappa|.
```

The parent's further symmetric reduction is also correct. Substitute

```text
Q_r=kappa integral_0^infinity t J T_r,sp(t) dt,
P_r=-kappa integral_0^infinity J T_r,sp(t)/t dt,
R_r'(z)=-2kappa z integral_z^infinity J T_r,sp(t)/t dt.
```

Using `J^2=Id`, `J*=J` and
`integral_0^min(s,t) z dz=min(s,t)^2/2` in the derivative form gives

```text
B12=-kappa integral d2X integral_0^infinity dz dt
          [min(z,t)/max(z,t)] conjugate(T1_sp(z,X)):J T2_sp(t,X)
    +(1/(2kappa)) integral d2p/(2pi)^2
          p^2 conjugate(Q1_TT(p)) Q2_TT(p).
```

All factors and the minus sign agree with the parent proposal. An
independent way to see the cancellation is that the bare tail has
kernel `kappa(t/z-z/t)` on `t>z`, while `K(P1,Q2)/kappa` adds
`-kappa t/z` on the whole quadrant. The resulting kernel is `-kappa z/t`
on `t>z` and `-kappa t/z` on `t<z`.

These exchanges are absolutely justified for the stated sources:
`f_r(z)=||T_r,sp(z)||_2` is `O(z)` at zero and `O(z^-4)` at infinity,
so `integral f_r(z) dz` is finite. The absolute double integral is at
most `integral f_1 integral f_2`, since the kernel is at most one and
J is an isometry. The unsimplified moment exchanges are also finite
because `integral f_r(z)/z dz` and `integral z f_r(z) dz` converge.
The Fourier boundary integral converges because Q is H1. This form
avoids gauge-vector evaluation and cancellation between separately
large radial and boundary terms. Its use still presupposes that the
spatial source is the original one and that the full conserved source
and its endpoint constraints have been retained.

**The conformal Fourier control independently reproduces every stated
coefficient.** Set `a,p>0`, `psi_a=z^2 exp(-az) exp(ipx)` and
`h0_a=2psi_a g`. The conformal Einstein identity is

```text
E[2psi g]=-Hess psi+g(Box psi-2psi).
```

Suppress the common Fourier factor. It gives

```text
kappa T_a,zz=exp(-az)(-6+2az-p^2 z^2),
kappa T_a,zx=-ip exp(-az)(3z-a z^2),
kappa T_a,xx=exp(-az)(a^2 z^2-4az),
kappa T_a,yy=exp(-az)((a^2-p^2)z^2-4az),
T_a,zy=T_a,xy=0,
t0_a=-6/kappa,                    u_a,x=-3ip/kappa.
```

Define

```text
I_a=integral_z^infinity psi_a(t)/t dt
   =exp(-az)(z/a+1/a^2),
J_a=(1/2) integral_z^infinity (t-z^2/t) psi_a(t) dt
   =exp(-az)(z^2/a^2+3z/a^3+3/a^4).
```

Here the factor one half in the definition of J_a is essential.
The vector `eta^z=z I_a`, `eta^i=partial_i J_a` satisfies
`I_a'=-psi_a/z`, `J_a'=-z I_a`. Adding its Lie derivative to h0 removes
both normal metric components and gives

```text
R_a,ij=2(psi_a-I_a)delta_ij+2partial_i partial_j J_a,
R_a,xx=2(psi_a-I_a)-2p^2 J_a,
R_a,yy=2(psi_a-I_a),
Q_a=diag(-2/a^2-6p^2/a^4,-2/a^2),
R2_a=diag(3+p^2/a^2,3),
sigma_a=-1/a^2,                 epsilon_a,x=-3ip/a^4.
```

The boundary constraints check explicitly:
`tr R2_a+D Q_a/2=6=-kappa t0_a` and
`M_x[R2_a]=-3ip=kappa u_a,x`. The eta boundary data are the negatives
of sigma and epsilon. All six FG equations follow either by this full
gauge conversion or by substitution in the accepted component operator.

For clarity the complete cutoff metric for source b is

```text
H_b,xx=R_b,xx+chi(pz)(2/b^2+6p^2/b^4-z^2 p^2/b^2),
H_b,yy=R_b,yy+2chi(pz)/b^2,
H_b,zz=-2z partial_z chi(pz)/b^2,
H_b,zx=ip partial_z chi(pz)(z^2/(2b^2)-3/b^4),
H_b,zy=H_b,xy=0.
```

For profiles a,b at the same p, direct conformal contraction gives

```text
B_ab=(2/kappa) integral_0^infinity dz z exp(-(a+b)z)
                   [-6-6az+2(a^2-p^2)z^2]
    =-12/kappa * (a^2+4ab+b^2+2p^2)/(a+b)^4.
```

Conjugating the first mixed component gives
`conjugate(u_a,x) epsilon_b,x=+9p^2/(kappa b^4)`. Consequently

```text
C_ab=-12/(kappa b^2)-18p^2/(kappa b^4),
A_ab=B_ab+12/(kappa b^2)+18p^2/(kappa b^4).
```

The asymmetry of A_ab is real and is removed by C_ab. A failure to
conjugate u reverses the momentum part of this correction. Independent
radial integration of `T_a,xx R_b,xx+T_a,yy R_b,yy`, divided by z,
gives precisely A_ab. The manifestly Hermitian derivative formula gives
the same B_ab; its sigma term alone is `2p^2/(kappa a^2 b^2)`.

There is also a profile-by-profile analytic check, not just a comparison
of two numerical integrations. For any such chi define the single-mode
flux

```text
F_ab(z)=2chi(pz)[conjugate(T_a,zz) sigma_b
                +conjugate(T_a,zx)/z
                    (epsilon_b,x-z^2 ip sigma_b/2)].
```

Direct differentiation using the displayed stress gives identically

```text
F_ab'(z)=z^-1 [conjugate(T_a,zz) H_g,b,zz
              +2conjugate(T_a,zx) H_g,b,zx
              +conjugate(T_a,xx) H_g,b,xx
              +conjugate(T_a,yy) H_g,b,yy].
```

Thus the gauge-only integral is `F_ab(infinity)-F_ab(0)=C_ab`, and the
full cutoff pairing is B_ab for both profiles and the stated admissible
class. Single plane waves here are densities, not global L2 sources.
A real cosine convention contributes the plane-average factor one half;
it is not included in these complex Hermitian amplitudes. Also this
family has epsilon `O(p)`, so it alone does not exercise the singular
infrared vector.

**The anisotropic Gaussian-packet supplement does exercise that vector,
and its stated formulas pass an independent analytic check.** Let
`q_a=(1+az)exp(-az)`, let the fixed global matrix be `A=diag(1,-1)`, and
write it in the momentum-aligned frame as

```text
c=cos(2theta), s=sin(2theta),
Q=[[c,-s],[-s,-c]],             tr Q=0, Q:Q=2,
R_a=q_a Q,                     q_a'=-a^2 z exp(-az),
L q_a=a^3 z exp(-az),           R2_a=-a^2 Q/2.
```

Set `T_a=E[z^-2 R_a]/kappa`. The full FG equations directly yield

```text
kappa T_a,zz=p^2 c q_a/2,
kappa T_a,zL=ip c q_a'/2,       kappa T_a,zT=-ip s q_a'/2,
kappa T_a,ij=-(a^3 z exp(-az)/2) Q_ij,
t0_a=p^2 c/(2kappa),           u_a=-ip a^2(c,-s)/(2kappa),
sigma=-c/2,                    epsilon=i(c,-s)/p.
```

It is a conserved manufactured source by the linearized Bianchi identity.
Spatial stress is O(z), its normal limits have exactly the displayed
orders, and its radial upper decay is exponential. No scalar-preparation
identification is asserted.

Because `Q:Q=2`, the bare radial integral is elementary:

```text
A_ab=-(a^3/kappa) integral_0^infinity exp(-(a+b)z)(1+bz) dz
    =-a^3(a+2b)/(kappa(a+b)^2).
```

The two boundary products are
`conjugate(t0_a) sigma=-p^2 c^2/(4kappa)` and
`conjugate(u_a).epsilon=-a^2/(2kappa)`. Hence

```text
C_ab=(a^2+p^2 c^2/2)/kappa,
B_ab=(a^2 b^2/(a+b)^2+p^2 c^2/2)/kappa.
```

The symmetric derivative formula independently gives the same result:
`K(Q,Q)=-2` makes its radial term
`a^2 b^2 integral z exp(-(a+b)z) dz/kappa`, and its boundary term is
`p^2 c^2/(2kappa)`. This checks the signs without a fitted target.

Multiply the fixed global Fourier tensor by
`g_w(p)=exp(-w^2 p^2/2)`, with positive widths w1,w2, and let
`beta=(w1^2+w2^2)/2`. In physical space the source is a Gaussian and
its spatial derivatives times the displayed radial functions. Its
geometric L2 radial density is O(z) or faster at zero and exponentially
decaying at infinity, so the packet source is globally L2. Meanwhile

```text
|epsilonhat_w(p)|^2=exp(-w^2 p^2)/p^2,
integral d2p/(2pi)^2 |epsilonhat_w|^2
 =(1/(2pi)) integral_0^infinity exp(-w^2 p^2) dp/p = infinity.
```

The divergence is logarithmic at zero. Multiplying the original vector
by chi(pz) does not remove it at any fixed positive z, since chi tends
to one as p tends to zero. Its leading mixed metric correction instead
contains `p chi'(pz) epsilon`, which has no `1/p` singularity. The
general flux proof above therefore applies while an L2-vector core
argument for this original vector does not.

For the full packet pairing use

```text
integral d2p/(2pi)^2 exp(-beta p^2)=1/(4pi beta),
integral d2p/(2pi)^2 exp(-beta p^2) p^2 cos^2(2theta)/2
 =1/(16pi beta^2).
```

The second identity uses the angular integral `integral cos^2(2theta)
dtheta=pi`. Thus the proposed global packet normalization is correct:

```text
B_packet=(1/kappa)[a^2 b^2/(a+b)^2/(4pi beta)+1/(16pi beta^2)].
```

Its bare and correction parts are respectively
`-a^3(a+2b)/(4pi kappa beta (a+b)^2)` and
`[a^2/(4pi beta)+1/(16pi beta^2)]/kappa`. Reciprocity includes swapping
both source parameters and their widths. Profile independence follows
from the flux proof; finite-momentum numerical checks are not being
used to prove the infrared limit or the completed metric's Hilbert domain.

**Validation and remaining limits are separate.** In-memory independent
SymPy calculations, with bytecode writing disabled, returned exact zero
for the conformal radial FG residuals, for the general-chi density minus
flux derivative, for the direct conformal integral minus A_ab+C_ab,
for the constraint simplification, and for the derivative-form conformal
pairing. They also returned exact agreement for the anisotropic bare,
boundary, completed and Gaussian-integrated expressions. These are
algebra and analytic-integration checks; no production calculation or
parent numerical job was run by this reviewer.

The parent's frozen
[conformal protocol](holographic_bulk_radial_control_protocol_20261024.md)
and [receipt](../data/derived/holographic-bulk-radial-control-v1/report.json)
were read, along with the control script. They record 27 Fourier-density
cases and 12 passing checks: completed errors at most 2.33e-15,
reciprocity 2.35e-15, and a bare-radial discrepancy up to 0.947797 under
the stated normalized error. Generic connection variation, including
normal cutoff components, has exact zero residuals; omitting the normal
components or subtracting Q alone supplies nonzero wrong-metric controls.
These are consistent with, and do not replace, the proofs above.

The separately frozen
[infrared protocol](holographic_bulk_radial_infrared_protocol_20261024.md)
and [receipt](../data/derived/holographic-bulk-radial-infrared-v1/report.json)
were also read. They record 12 modes, two packet integrations, all seven
checks passing, maximum mode error 1.34e-17 and packet error 4.32e-19.
No numerical repeat was needed for this independent analytic verification.

The parent additionally reports a terminal finite-point actual-source
normal-constraint pilot, with eight checks passing in
[its receipt](../data/derived/holographic-bulk-radial-source-v1/report.json):
maximum normal discrepancy 8.70e-7 at the quoted interior point and
5.5e-13 at the exterior point; omitting preparation fails inside the
collar. The very small radial-order change does not bound all source or
integration errors. These are parent-reported finite-point diagnostics,
not a global constraint certificate or an integrated actual-source
response. The parent's
[prospective symmetric memo](holographic_bulk_radial_symmetric_form_20261024.md)
and [five-check receipt](../data/derived/holographic-bulk-radial-symmetric-v1/report.json)
are separate artifacts; the kernel formula itself is independently
derived above rather than accepted from those checks.

No missing term or sign is found in the proposed completed pairing.
The terms particularly liable to omission are the mixed-component factor
two, first-source conjugation, the preparation normal limits, both normal
cutoff metric components, and the positive-sign Fourier boundary term
from `D[Q]/2` after constraint reduction. Removing any of them changes the
calculation. The original preparation tail and the complete conserved
source remain part of the statement even when the symmetric numerical
form uses only spatial stresses and Q.

The analytic boundary and reciprocity conclusions are established for
the stated fixed-regulator continuum class. The remaining identification
is precise: if the separately constructed completed metric is H1, solves
the same distributional Einstein equation as the selected original
inverse, and their difference is a proper gauge by the separately
assigned uniqueness theorem, then the accepted conserved-source weak
pairing gives `B12=<T1,R_op(T2)>`. Those premises are not proved or
silently inferred here from synthetic modes. No regulator limit, actual
integrated-response value, Lorentzian prescription, completed modular
volume/surface identity, or entropy result follows from this review.
