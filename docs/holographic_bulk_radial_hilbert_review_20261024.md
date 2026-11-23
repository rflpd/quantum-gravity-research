# Independent radial Hilbert-domain review

2026-10-24. **ACCEPT the proposed construction as an H1 weak Einstein
response to the actual continuous fixed-regulator source, and ACCEPT its
equality to the selected response modulo a proper H2 gauge.** The estimates
and uniqueness proof are given below. No unresolved endpoint estimate
remains for these two statements under the documented source assumptions.
This does not approve an explicit boundary or symmetric radial pairing
formula: its boundary exhaustion is a separate review.

The conclusion concerns the original complete-H3, nonperiodic source with
fixed positive heat/cap/radial widths, fixed boundary representative and
the declared geodesic preparation prescription. It uses its full conserved
stress, including the preparation normal components. It is not a theorem
about a shifted-wall source, periodic quadrature fields, removal of
regulators, or every possible extension of the source functional.

Inputs read were the [proposal](holographic_bulk_radial_hilbert_next_20261024.md),
the [accepted FG reduction](holographic_bulk_fg_einstein_reduction_20261024.md),
the regulated-coincidence
[argument](holographic_bulk_regulated_coincidence_argument_20261024.md) and
[review](holographic_bulk_regulated_coincidence_review_20261024.md), the
[October 15 source/domain review and corollary](holographic_bulk_finite_regulator_tt_domain_review_20261015.md),
the [preparation-tail argument](holographic_bulk_preparation_tail_argument_20261015.md),
the [trace-domain argument](holographic_bulk_trace_domain_argument_20261015.md),
and the [regulated gauge review](holographic_bulk_regulated_gauge_review_20261024.md).
The continuous collar/preparation definitions, cap filter, radial weight,
Dirichlet kernel and canonical stress in the corresponding scripts were
read only. The proof below derives the additional estimates from those
definitions; it does not assume the proposal's norm argument.

Only this file is written. No production script, numerical source job or
parent Fourier control was run. Small in-memory symbolic checks verified
the cutoff Taylor coefficients and the curvature contraction in the TT
gap. Detailed boundary pairing, Lorentzian interpretation and entropy are
outside this review.

## 1. Precise norms and hypotheses

Use radius-one Euclidean H3,

```text
g=z^-2(dz^2+dX^2),   Ric=-2g,   Box=nabla^a nabla_a,
E[h]=delta(G-g),    E[h]=kappa T,   kappa=8 pi G.
```

For a covariant tensor h put H_ab=z^2 h_ab. These are its components in
the global orthonormal frame e_0=z partial_z, e_i=z partial_i. The
connection coefficients in that frame are constants; in particular
nabla_(e_0)e_a=0. Consequently, with equivalent norms,

```text
||h||_H1(H3)^2
  ~ integral_0^infinity z^-3 [ ||H||_2^2
       +||z partial_z H||_2^2+sum_i ||z partial_i H||_2^2 ] dz.       (1)
```

All slice norms here use d^2X on the entire plane. This equivalence follows
in both directions by writing each covariant frame derivative as the
displayed frame derivative plus a fixed linear combination of H. Thus
control of ordinary derivatives without the factors of z would not be
the relevant criterion.

The actual source assumptions are:

- The center measure J has finite total variation and compact support;
  both caps and mixed legs may be included. For each fixed source family,
  f_b(X)=mask(X) H_ell(X-b) is uniformly Schwartz, including the finitely
  many center derivatives needed if a split family is considered.
- The original radial weight w has finite upper support R_c and its C2
  zero extension there. Its lower endpoint is retained: w(0) may be
  nonzero. Heat and radial widths stay strictly positive.
- The scalar leg uses the original half-line Dirichlet kernel, and the
  source uses the original preparation moments. The leading boundary
  representative and the source/reference prescription stay fixed.

These are the assumptions of the accepted continuous model, not new
regularity inferred from a finite momentum sum. The inspected cap filter
is smooth with bounded derivatives, so its product with the translated
Gaussian has the asserted Schwartz seminorms. The inspected radial
profile is C2 at its joins; infinite radial smoothness is not assumed.

Let c=-sqrt(2), N=sqrt(2 pi), and write

```text
q_f=P(z,D)f,                       L_f=sqrt(z) q_f,
P(z,p)=-N integral_0^Rc g_p(z,s) w'(s) ds,
g_p(z,s)=[exp(-p|z-s|)-exp(-p(z+s))]/(2p),
g_0(z,s)=min(z,s).
```

The total tensor is the finite center integral of
c S(L_f,L_g)+Pprep(f,g), with S the polarized canonical scalar stress at
mass squared -3/4. Crucially, Pprep_ij=0, but its normal components are
not zero. Below S_ij denotes the FG forcing
2 kappa(delta_ij T_kk-T_ij), not this canonical scalar stress.

## 2. Actual-source estimates, including the L1 input

The inequalities |g_p(z,s)|<=min(z,s) and |partial_z g_p(z,s)|<=1
give |P|<=Cz and |P_z|<=C uniformly in p. Thus for every finite m,

```text
||q_f(z)||_Hm + ||q_f(z)||_Wm,infinity <= C_m z,
||partial_z q_f(z)||_Hm + ||partial_z q_f(z)||_Wm,infinity <= C_m,
                                                   0<z<=z0.      (2)
```

Supremum bounds follow by taking two extra spatial Sobolev derivatives
in two dimensions. Here and below constants depend on fixed source
seminorms. The actual equation, including its collar forcing, is

```text
q_zz=-Delta_X q+N w' f,
q_zzz=-Delta_X q_z+N w'' f.                              (3)
```

It supplies the needed bounded second and third ordinary radial
derivatives in every fixed spatial norm. Dividing q by z is harmless:
q(z)/z=integral_0^1 q_z(tz)dt. That identity and (3) also control its
first two radial derivatives near zero.

For one real leg the tangential canonical stress can be written without
singular cancellations as

```text
S_can,ij
 = z q_i q_j
   -(delta_ij/2)[z(q_z^2+|grad_X q|^2)+q q_z-q^2/(2z)].    (4)
```

Polarization gives the mixed-leg formula. Applying Leibniz' rule with
two L2 factors proves L1 bounds; one supremum and one L2 factor proves
L2 bounds. Equations (2)-(4) therefore give, for every spatial multiindex
alpha and for j=0,1,2,

```text
||partial_X^alpha (z partial_z)^j S_ij(z)||_1
 +||partial_X^alpha (z partial_z)^j S_ij(z)||_2 <= C_alpha,j z.
                                                               (5)
```

The same assertion holds in supremum norm. The factors in (4) show
explicitly why the spatial forcing is O(z), even though the total source
has Tprep_zz=O(1). Two radial derivatives of (4) use q_zzz and w'',
which are available; no derivative beyond the declared radial regularity
has been used.

For the opposite endpoint, the exact Dirichlet formula gives

```text
qhat_f(z,k)=exp[-p(z-R_c)] a_f(k),
a_f(k)=P(R_c,p) fhat(k),                       z>=R_c,
||a_f||_infinity<=C ||f||_1.
```

For z>=max(2R_c,1), Fourier integration and Plancherel yield, for any
ordinary radial/spatial derivative of total order r,

```text
||partial^r q_f||_infinity <= C_r z^(-2-r),
||partial^r q_f||_2        <= C_r z^(-1-r).                 (6)
```

Indeed the controlling integrals are respectively
integral_0^infinity p^(r+1) exp[-p(z-R_c)]dp and
integral_0^infinity p^(2r+1) exp[-2p(z-R_c)]dp. Derivatives of sqrt(z)
give

```text
||partial^r L_f||_infinity <= C_r z^(-3/2-r),
||partial^r L_f||_2        <= C_r z^(-1/2-r).              (7)
```

Every stress term contains either two first derivatives of L or
z^-2 times two L's. Using two L2 factors, or one L2 and one supremum
factor, proves

```text
||partial_z^j partial_X^alpha S_ij(z)||_1
                                      <= C z^(-3-j-|alpha|),
||partial_z^j partial_X^alpha S_ij(z)||_2
                                      <= C z^(-4-j-|alpha|),
||partial_z^j partial_X^alpha S_ij(z)||_infinity
                                      <= C z^(-5-j-|alpha|).      (8)
```

Any finite j is allowed in this homogeneous exterior. The same exterior
bounds hold for all components of T, because preparation vanishes above
R_c. For present purposes j<=2 is enough. Finite middle radial intervals
are bounded by the multiplier estimates and (3). All bounds pass through
the center integral by its total variation. They control simultaneous
large z and large X, rather than only a fixed spatial ray.

For completeness, the source conservation used below is also specific
to these legs. With U,V,W the original preparation multipliers,

```text
U_z=-w'(z)[z P_z+P/2],     V_z=-w' P,     W_z=-2z V.
```

For a diagonal leg Pprep_zz=cN[f Uf+(1/2)div(f grad Wf)] and
Pprep_zi=cNz f partial_i(Vf). Differentiation gives

```text
partial_z Pprep_zz+partial_i Pprep_zi
 =-cN w' f(z q_z+q/2),
partial_z Pprep_zi-Pprep_zi/z=-cN z w' f partial_i q.
```

These are exactly minus the canonical bulk divergence divided by z^2,
since (Box+3/4)L=N z^(5/2) w'f. Polarization proves the mixed identities.
The preparation moments vanish at R_c and q,q_z match there, so no
interface distribution is introduced. This proves the required full
distributional conservation without discarding the collar. The same
moment bounds give Tprep_zz=O_L2(1), Tprep_zi=O_L2(z), and Tprep_ij=0.
Together with (5),(8) these also recover Ttotal in geometric L2(H3).

## 3. The radial moments and their endpoint derivatives

Define the following Bochner integrals in the plane:

```text
Q=(1/2) integral_0^infinity t S(t)dt,
R2=-(1/2) integral_0^infinity S(t)/t dt,
R(z)=(1/2) integral_z^infinity (t-z^2/t) S(t)dt.           (9)
```

For Q the L1 integrand is O(t^2) at zero and O(t^-2) at infinity;
for R2 it is O(1) and O(t^-4). The L2 estimates are stronger at
infinity, and all spatial derivatives have the same integrability.
Minkowski's inequality therefore proves

```text
Q, R2 in L1(R2) intersection Hm(R2) for every finite m.    (10)
```

In particular Qhat is bounded and continuous, including at zero
momentum. This is an additional L1 proof; it does not follow merely
from Ttotal being geometric L2. No Schwartz claim is needed for the
propagated legs or Q, which may have polynomial spatial tails.

At the lower endpoint, subtracting the two convergent moments gives
the exact identity

```text
R(z)=Q+z^2 R2+E3(z),
E3(z)=-(1/2) integral_0^z t S(t)dt
       +(z^2/2) integral_0^z S(t)/t dt,
E3'(z)=z integral_0^z S(t)/t dt,
E3''(z)=integral_0^z S(t)/t dt+S(z).                     (11)
```

Consequently, in L1, every fixed spatial Hm, and the corresponding
supremum norms,

```text
||E3||+||z E3'||+||z^2 E3''|| <= C_m z^3.                (12)
```

This establishes an expansion with derivative remainders, not just a
pointwise boundary value. There is no logarithm because S/t is bounded
at zero for this source.

Differentiating (9), with the lower-limit integrand equal to zero, gives

```text
R'=-z integral_z^infinity S(t)/t dt,
R''=-integral_z^infinity S(t)/t dt+S(z),
(partial_z^2-z^-1 partial_z)R=S.                        (13)
```

Using (8), for j=0,1,2 and z sufficiently large,

```text
||partial_X^alpha z^j partial_z^j R||_1 <= C z^(-1-|alpha|),
||partial_X^alpha z^j partial_z^j R||_2 <= C z^(-2-|alpha|),
||partial_X^alpha z^j partial_z^j R||_infinity
                                                   <= C z^(-3-|alpha|).
                                                               (14)
```

For example the L2 integral for R is bounded by
C integral_z^infinity (t+z^2/t)t^-4 dt=C' z^-2. The derivative bounds
follow directly from (13), without differentiating an asymptotic
statement. In particular R, zR_z and z partial_X R all have slice
L2 order z^-2 at the upper endpoint. Its contribution to (1) there
is O(z^-7).

The accepted FG component reduction now applies with justified endpoint
conditions. For h_R,ij=z^-2 R_ij and h_R,za=0, the spatial equations hold
by (13). Write their constraint residuals as

```text
V_i=E_zi[h_R]-kappa T_zi=z v_i(X),
C=E_zz[h_R]-kappa T_zz=c0(X)-(z^2/2)partial_i v_i(X).
```

Equations (8),(14), including two spatial derivatives, show

```text
||V/z||_2=O(z^-5),                  ||C||_2=O(z^-4).
```

Thus v=0 and then c0=0. These are norm limits of the actual constraint
residuals, sufficient also distributionally; pointwise decay of R alone
would not suffice. Hence h_R solves all six bulk equations for the full
original source. Its lower-end non-L2 boundary value Q is the remaining
obstruction, which the next step removes.

## 4. The momentum cutoff and the exact infrared cancellation

Use the inverse Fourier convention exp(i p.X), p=|p|, n=p/p and
t a perpendicular unit vector. At p>0 define

```text
sigma=Qhat_TT/2,
e=((Qhat_LL-Qhat_TT)/2)n+Qhat_LT t,
epsilon=i e/p,
s=pz,                 chi(s)=exp(-s)(1+s+s^2/2).
```

Here e is just an auxiliary angular contraction, not an orthonormal
bulk frame vector. Both e and sigma are bounded angular maps of Qhat.
The value assigned at the single point p=0 is irrelevant to a continuous
Fourier integral; no delta-supported mode is added.

The vector xi=chi(pz)xi0, with xi0^z=z sigma and
xi0^i=epsilon_i-(z^2/2)i p_i sigma, is well-defined as an ordinary
Fourier inverse on every finite interior radial interval. At low p,
epsilon is at most C||Q||_1/p, which is locally L1 in two momentum
dimensions. At high p, (10), or the positive-z exponential cutoff,
controls all needed moments. Spatial and radial derivatives therefore
define a smooth interior vector. The vector need not be L2, and it is
not being declared a proper gauge.

Direct differentiation of this vector gives the full rescaled Lie
derivative, in forms where the cancellation is explicit:

```text
H_g,ij=chi(s)[-Qhat_ij+s^2 n_i n_j sigma],
H_g,zz=2s chi_s(s) sigma,
H_g,zi=i chi_s(s)[e_i-(s^2/2)n_i sigma].                 (15)
```

In particular partial_z chi=p chi_s cancels the entire 1/p in
epsilon in the mixed metric component. The z^2 part of xi0 does not
leave another inverse power: it contributes the displayed s^2 term.
Normal components cannot be deleted from (15); they are required for
this to be a Lie derivative and thus a vacuum Einstein variation.

For the proposed profile,

```text
chi_s=-(s^2/2)exp(-s),
chi=1-s^3/6+O(s^4),
H_g,zi=-(i/2)s^2 e_i+O(s^3 |Qhat|),
H_g,zz=-s^3 sigma+O(s^4 |Qhat|).                       (16)
```

The O estimates can be taken global in s by increasing their constants:
the relevant polynomials times exp(-s) are bounded, and for s>=1
lower polynomial powers are dominated by higher ones. Angular
projectors need not be continuous at p=0; only boundedness is used.
The derivatives used in (1) multiply by i p_i or differentiate s.
No derivative in the momentum direction is needed.

## 5. Full near- and deep-radial H1 bounds

Set H=R_tangent+H_g and h_new=z^-2 H. In the tangential components,
the cancellation must be made before taking a near-boundary norm:

```text
H_ij=(R_ij-Q_ij)+(1-chi)Qhat_ij
                       +chi s^2 n_i n_j sigma
    =z^2(R2_ij+B_ij)+O_Hm(z^3),
Bhat_ij=p_i p_j sigma.                                (17)
```

The Fourier and spatial quantities in the first line are understood
after Fourier transformation as appropriate. The remainder follows
from (12), |1-chi|<=C s^3 and
|s^2(chi-1)|<=C s^3. For example its L2 bound uses
||E3||_2+C z^3 || |D|^3 Q||_2. Applying z partial_z gives the same
order; applying a spatial derivative uses one additional spatial
Sobolev norm, available from (10). These global multiplier inequalities
control the high-momentum region pz>1 as well: there is no illegitimate
termwise small-pz expansion under the integral.

From (15),(16), and their s derivatives, one obtains the slice bounds
near zero

```text
||H_tangent||_2+||z partial_z H_tangent||_2 = O(z^2),
||H_mixed||_2+||z partial_z H_mixed||_2     = O(z^2),
||H_zz||_2+||z partial_z H_zz||_2           = O(z^3),
||z partial_X H||_2                        = O(z^3).     (18)
```

For the last line one may use Q in H4 and R2 in H1, together with
(12) in H1. These are deliberately sufficient, not optimal hypotheses.
For instance |s H_g,zi|<=C s^3 |Qhat| and
|s H_g,zz|<=C s^3 |Qhat| globally. The bounded connection terms in
(1) do not spoil these powers. The full lower-end H1 density is
O(z), hence integrable. In particular the lower-end cancellation is
valid for derivatives as well as for H itself, and H tends to zero
in spatial Sobolev norms. The leading boundary representative is fixed.

At large z, each component of H_g has the form
M(s,n)Qhat(p). The multipliers M, s partial_s M and sM are bounded
by a fixed polynomial in s times exp(-s), uniformly in n. Since
||Qhat||_infinity<=||Q||_1, polar integration gives

```text
||H_g(z)||_2^2
 +||z partial_z H_g(z)||_2^2
 +sum_i ||z partial_i H_g(z)||_2^2
 <= C ||Q||_1^2 integral_0^infinity p (1+(pz)^K)exp(-2pz)dp
 <= C' ||Q||_1^2 z^-2.                                (19)
```

This proves all three O(z^-1) slice estimates proposed for the
correction. Its upper-end H1 density is O(z^-5). The radial tail's
density is O(z^-7) by (14), and finite intermediate radial intervals
are controlled by the same bounds and spatial Sobolev regularity.
Equation (1) proves h_new in H1(H3).

For perspective, boundedness of these multipliers and Q in L2 alone
would already give a bounded upper-end slice norm, sufficient for
integrability against z^-3 dz. The stronger L1 result proves the claimed
z^-1 decay and makes the vector's low-p inverse Fourier transform
unambiguous. It is not necessary to pretend the vector itself is L2.

Because h_g is a genuine interior Lie derivative, E[h_g]=0.
There is no momentum delta from (15), and the radial source has the
matching regularity described above. Thus

```text
h_new in H1,                     E[h_new]=kappa Ttotal
```

holds distributionally on the complete manifold. The individually
non-Hilbert pieces h_R and h_g have been used only to establish their
Hilbert sum. No weak proper-gauge argument has been applied to xi.

Two real failure mechanisms clarify the assumptions. A fixed radial
cutoff gamma(z), in place of chi(pz), gives a mixed term gamma'(z)i e/p.
For example Qhat=exp(-p^2) diag(1,0) is Schwartz but e has a nonzero
limit on an angular set of positive measure; the slice norm then
contains integral_0 dp/p and diverges wherever gamma' is nonzero.
Also chi_s(0)=0 alone is insufficient: chi(s)=exp(-s)(1+s) has
chi_s=-s exp(-s), giving H_mixed~z |D|e and a logarithmically divergent
lower radial norm for generic nonzero e. For generic data the useful
condition is chi_s=O(s^2), equivalently both first and second derivatives
of chi vanish at zero. The proposed profile satisfies it. These are
counterexamples to weakened cutoff prescriptions, not to (15).

## 6. Uniqueness modulo a proper H2 gauge

The following statement is independent of the preceding Fourier
construction: **every H1 distributional vacuum Einstein perturbation
on complete H3 is a Lie derivative generated by an H2 vector.** Proper
here means the H2 closure of compact smooth vector fields. It is a
Hilbert-space definition, not a claim of pointwise endpoint behavior
for every vector in that class.

Let k in H1 solve E[k]=0 and define the L2 covector

```text
tau=tr k,                  F_a(k)=nabla^b k_ab-(1/2)nabla_a tau.
```

For a covector v, raising its index when taking a Lie derivative,

```text
F_a(Lie_v g)
 =Box v_a+[nabla^b,nabla_a]v_b
 =(Box-2)v_a=-A1 v_a,             A1=-Box+2.             (20)
```

The commutator is Ric_a^b v_b=-2v_a. This fixes the sign: the gauge
correction is k'=k+Lie_v g with v=A1^-1 F(k), not its negative.

On all H1 covectors use the complete-manifold form

```text
b(v,w)=<nabla v,nabla w>+2<v,w>.
```

It is coercive, so the L2 right-hand side F(k) has a unique weak
solution v in H1. In particular ||v||_2<=||F(k)||_2/2. The solution
has global H2 regularity, not only local regularity: cover H3 by
fixed-radius geodesic balls with uniformly finite overlap. Constant
curvature and positive injectivity radius give uniform metric and
connection bounds on doubled balls. Interior elliptic estimates for
the rough covector Laplacian give

```text
||v||_H2(B) <= C (||A1 v||_L2(2B)+||v||_L2(2B)).
```

Squaring and summing over the cover yields
||v||_H2<=C(||F(k)||_2+||v||_2). Local weak regularity first justifies
each estimate; finite overlap makes the global sum legitimate. This
is why no unproved extra condition at a Poincare endpoint is needed.
Smooth exhaustion cutoffs with bounded first and second derivatives,
followed by smoothing, approximate this v in H2 by compact smooth
covectors. Thus v is proper in the stated sense.

The map v -> Lie_v g is continuous H2 -> H1. Diffeomorphism covariance
gives E[Lie_v g]=0 first for compact smooth v, then by continuity
E:H1 -> H^-1 for this v. Equation (20) holds weakly, so k' is H1,
vacuum, and F(k')=0.

The trace calculation does not use the physical scalar inverse's
mass-three equation. At the Einstein background,

```text
delta R=div div k'-Box tau'+2 tau',
tr E[k']=-(1/2)delta R,
F(k')=0  ==>  delta R=-(1/2)Box tau'+2 tau'.
```

Hence the vacuum trace equation is exactly

```text
(-Box+4)tau'=0,             tr E[k']=-(1/4)(-Box+4)tau'.  (21)
```

Because tau' is H1, test (21) against tau' using compact smooth
approximation. It gives ||grad tau'||_2^2+4||tau'||_2^2=0.
Thus tau'=0, and de Donder then implies div k'=0.

For this H1 TT tensor, the Einstein equation is

```text
(-Box-2)k'=0.                                         (22)
```

Here is the needed TT gap, including its sign. For a symmetric tensor
u the constant-curvature contraction is

```text
[nabla_a,nabla^b]u^ac=-3 u^bc+g^bc tr u.
```

Integration by parts therefore gives, with exhaustion justified by H1,

```text
integral (nabla_a u_bc)(nabla^b u^ac)
 =||div u||_2^2+3||u||_2^2-||tr u||_2^2.
```

For TT u, put D_abc=nabla_a u_bc-nabla_b u_ac. Expanding its square
then yields

```text
||nabla u||_2^2-2||u||_2^2
 =||u||_2^2+(1/2)||D||_2^2 >= ||u||_2^2.               (23)
```

The integration-by-parts errors are bounded by tail integrals of
|u||nabla u| and |u|^2 and vanish. No density assertion for compactly
supported TT tensors is necessary: use ordinary tensor cutoffs and
pass to the limit. The distributional equation (22) extends to all
H1 tests by continuity; testing with k' gives a zero left side in
(23). Thus k'=0 and

```text
k=-Lie_v g,                            v in H2_proper.  (24)
```

The argument does not require positivity of the full gravitational
quadratic form. Its three positive ingredients are the covector form,
the gauge-fixed scalar trace operator, and the TT gap.

## 7. Comparison with the selected response and disposition

Retain the already selected complete-H3 response

```text
R_op(T)=-kappa g(-Box+3)^-1 tr T
                           +2 kappa L_TT^-1 P2 T,
L_TT=-Box-2 on the closed L2 TT space.                  (25)
```

For conserved L2 T, the accepted source/domain theorem and its corollary
give E[R_op(T)]=kappa T. Its scalar part is H2 by scalar elliptic
regularity, and its TT part is in the TT form domain and H2 by the
same global elliptic argument. In particular R_op(T) is H1. The
trace in (25) is the complete physical trace, including the collar
and preparation contributions; this review does not replace it by
the homogeneous-leg trace.

Apply (24) to k=h_new[T]-R_op(T). It proves that these are the same
response modulo a proper H2 gauge. For any other conserved L2 tensor
T1, compact vector approximation in H1 gives

```text
<T1,Lie_v g>=-2<div T1,v>=0,
<T1,h_new[T2]>=<T1,R_op(T2)>.                           (26)
```

All pairings in (26) are well-defined full-space L2 pairings. This is
an abstract Hilbert pairing identity; it does not split h_new into
its separately non-Hilbert radial and PBH pieces inside a boundary
integration by parts. In particular (26) neither erases the boundary
term of the nonproper xi used in (15), nor verifies a proposed explicit
boundary term or symmetric radial form. Those conclusions require
the separately assigned boundary analysis.

There are no outstanding global estimates for (9)-(26) in the declared
continuous fixed-regulator model. The precise limitations are these:

- The original total source and its Ward identity must be used. Replacing
  its collar legs by shifted-wall legs, omitting preparation, or changing
  the source/reference prescription is outside the proof.
- The construction is a representative of the selected weak response
  class. Pointwise equality in the selected gauge, a finite global
  diffeomorphism, and classical geodesic-functional admissibility for
  every H1 metric or H2 gauge vector have not been asserted.
- All source constants may diverge as regulator widths shrink. A
  discrete zero mode or a periodically repeated source is not the
  continuous p=0 value; it does not satisfy this theorem's domain.
- Finite-point constraints and Fourier controls test implementations.
  They do not replace the plane and radial norm estimates here, and
  do not certify an integrated response's numerical error.

The parent reports terminal passing synthetic controls for
[the conformal/radial family](../data/derived/holographic-bulk-radial-control-v1/report.json)
(12 gates, including omitted-boundary and omitted-normal-component
failures), and for
[the distinct infrared family](../data/derived/holographic-bulk-radial-infrared-v1/report.json)
(7 gates, including Gaussian packets with epsilon of order 1/p).
The parent also reports 8 passing checks in the
[actual-source normal-constraint pilot](../data/derived/holographic-bulk-radial-source-v1/report.json),
with a largest quoted inside-collar normal error 8.70e-7 and outside
error 5.5e-13. These are parent-reported finite controls, not independent
reproductions or certified global numerical errors. In particular the
much smaller radial-order difference does not certify the total error.
No integrated actual-source response was evaluated in this review.

**Bounded disposition:** the H1 construction and uniqueness modulo proper
H2 gauge are proved for the actual ideal continuous source with the
retained assumptions above. Promotion of a particular explicit boundary
or symmetric response formula still depends on its separate boundary
review; subsequent numerical production retains its own approximation
and error-control obligations.
