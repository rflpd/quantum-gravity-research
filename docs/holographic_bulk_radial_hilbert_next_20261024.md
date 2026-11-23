# Prospective radial construction in the original Hilbert class

2026-10-24. Unreviewed proposal after the accepted full FG component
reduction. No new metric, pairing, or entropy production has used this
construction. The next turn must challenge the estimates and boundary
identity before promoting it to a physical response or implementing a
large integral. It aims to replace an expensive tensor convolution with
radial integration plus a controlled boundary completion for the SAME
original source, not with the old shifted-wall model.

## Accepted starting point

The [FG reduction](holographic_bulk_fg_einstein_reduction_20261024.md)
gives, for the actual conserved source and kappa=8pi G,

```
S_ij=2kappa(delta_ij T_kk-T_ij),
R_ij(z,X)=(1/2) integral_z^infinity (t-z^2/t) S_ij(t,X)dt,
h_R,ij=z^-2 R_ij,  h_R,za=0.
```

Under its endpoint conditions R solves all six smooth bulk equations.
The original preparation has Tprep_ij=0, but its normal terms are encoded
by conservation; they cannot be dropped inside the collar. R generally
has a nonzero boundary value Q=R(0,X). Its fixed-g0 FG completion can
grow at the opposite end. A finite-wall cutoff construction already exists
in the October13 heat-regular argument, but its source/domain differ from
the present complete-H3 capped normal preparation.

## Candidate boundary extension with a momentum-dependent cutoff

Use Fourier convention exp(i p.X), p=|p|>0, n=p/p and a perpendicular
unit t. Resolve Q into Q_LL,Q_TT,Q_LT in this frame. The PBH data that
produce A=-Q are

```
sigma=Q_TT/2,
epsilon=(i/(2p))(Q_LL-Q_TT)n+(i/p)Q_LT t,
xi0^z=z sigma,
xi0^i=epsilon_i-(z^2/2)i p_i sigma.
```

Their uncut Lie derivative has rescaled tangential components
A+z^2 B, with B_ij=p_i p_j sigma, and vanishing normal components.
At low p, epsilon may be O(1/p). Thus simply multiplying xi0 by a
fixed radial cutoff can create a non-L2 mixed component; do not import
the old shifted-wall infrared cancellation without checking it.

Instead propose chi(s)=exp(-s)(1+s+s^2/2), s=pz, and xi=chi(pz)xi0.
Let H=z^2 h. The full correction is

```
H_g,ij=chi(pz)(-Q_ij+z^2 p_i p_j sigma),
H_g,zz=2z sigma partial_z chi(pz),
H_g,zi=partial_z chi(pz)[epsilon_i-(z^2/2)i p_i sigma],
h_new=z^-2(R_tangent+H_g).
```

Keep the normal components. chi=1+O(s^3) and chi'=O(s^2) at zero;
a cutoff with a nonzero first derivative would not have the required
near-boundary metric norm. No delta-supported zero-momentum mode is added.

The proposed sufficient input conditions are Q in L1(R2) and sufficiently
high plane Sobolev spaces, R2 and the needed radial/source derivatives in
L2, with the original low-z and large-z source estimates. For the actual
source, these conditions should be proved from the Poisson/Schwartz
estimates, not assumed from the old wall problem.

Proposed norm argument: near zero, R=Q+z^2 R2+O(z^3), so the tangential
Q cancels and the normal mixed correction is O_L2(z^2), radial O_L2(z^3).
At large z, Qhat is bounded near p=0 and every correction is a bounded
function of pz times Qhat and bounded angular projectors. Plancherel
therefore suggests ||H_g(z)||_L2_X=O(z^-1), also for z partial_z H_g and
z partial_X H_g. This gives an integrable O(z^-5) H1 radial density.
The O(1/p) in epsilon is cancelled by partial_z chi in the mixed metric;
the vector itself need not be L2. All derivative and endpoint estimates
need an independent proof. The construction is linear and uses a local
Lie derivative of a Fourier-defined smooth vector; no finite global
diffeomorphism is asserted.

## Proposed equivalence of source pairings to the selected inverse

If h_new is H1 and solves the same sourced equation as the already
qualified R_op(T), their difference k is H1 and solves E[k]=0.
A possible proof of uniqueness modulo a proper weak gauge is:

```
F_a(k)=nabla^b(k_ab-g_ab tr k/2),
A1=-Box+2 on covectors,
v=A1^(-1)F(k),
k'=k+Lie_v g,  F(k')=0.
```

The complete-manifold vector form is coercive; if its H2 regularity
applies, v is H2. The vacuum trace equation in this gauge gives
(-Box+4)tr k'=0, hence zero in L2. Then k' is TT and the established
TT gap gives k'=0. This would show k is a proper H2 gauge and

```
<T1,h_new[T2]>=<T1,R_op(T2)>
```

for conserved L2 T1, by the accepted weak gauge pairing. Verify the
de Donder signs, operator domains and weak regularity before using this
argument. It does not establish pointwise equality in a fixed gauge,
Lorentzian support, or a modular surface prescription.

## Candidate explicit conformal-boundary pairing

For the actual source let t0=lim Tzz and u_i=lim Tzi/z, supplied by the
preparation moments; the bulk normal stress has zero such limits. If the
full boundary exhaustion for xi is justified, conservation predicts

```
B(T1,T2) = integral_H3 dvol T1:h_R[T2]
           -2 integral_R2 [t0_1 sigma_2+u_1,i epsilon_2,i] d2X.
```

The sign is from the lower outward normal -z partial_z. In Fourier space
use conjugation on the first source. The boundary correction is generally
nonzero and is NOT the QES charge. Although R and its correction are not
separately L2 at the lower boundary, their individual stress pairings may
converge because Tprep_ij=0 and Tbulk_ij=O(z). The required lower, upper
and planar-infinity flux estimates are still unproved here. In particular,
the low-p vector need not be L2, so the earlier proper-gauge core theorem
cannot simply erase this boundary contribution.

## Concrete independent control before actual-source production

A useful Fourier-mode control, not a globally L2 plane source by itself,
is h0=2psi g with psi=z^2 exp(-a z) exp(i p x), a,p>0, and
T=E[h0]/kappa. Its full covariant components are

```
kappa Tzz=-p^2 psi-2psi'/z-2psi/z^2,
kappa Tzx=-i p(psi'+psi/z),
kappa Txx=psi''-2psi/z^2,
kappa Tyy=psi''-p^2 psi-2psi/z^2,
Tzy=Txy=0.
```

Here t0=-6/kappa and u_x=-3ip/kappa. Define

```
I_a=e^(-az)(z/a+1/a^2),
J_a=e^(-az)(z^2/a^2+3z/a^3+3/a^4),
Rxx=2(psi-I_a)-2p^2 J_a,  Ryy=2(psi-I_a),
sigma=-1/a^2,  epsilon_x=-3ip/a^4.
```

For profiles a,b at equal p, the direct conformal pairing per unit
Fourier amplitude predicts

```
B_ab=-12/kappa * (a^2+4ab+b^2+2p^2)/(a+b)^4,
boundary correction for T_a,h_R[T_b]
 =-12/(kappa b^2)-18p^2/(kappa b^4).
```

Check the full constructed metric, radial integral plus boundary form,
reciprocity under a<->b, and independence of two admissible chi profiles
against this direct expression without fitting. A real cosine convention
adds the corresponding plane-average factor1/2; do not mix conventions.
These formulas and the proposed implementation have not been independently
reviewed or numerically evaluated in the current batch. The original-source
normal-stress consistency test in the accepted FG memo remains necessary.
