# Prepared tracefree cap: source projection and Cauchy contacts

2026-10-26, bounded review ending 11:08:48 UTC; completed for early handoff.
Algebraic core saved at 10:56 UTC. Only this new document is edited. All original source,
preparation, charged modes, action and reflecting-domain choices are kept.

**Core result.** Conservation removes the vector-square term of the FULL
Euclidean source response. It does not turn its remaining terms into
independent free TT and scalar cap fields. Below are the exact projected
sources, their nonlocal constraint roots, and the tensor Cauchy contact
missed by applying a Hessian to a homogeneous scalar continuation.
This gives a concrete obstruction to the naive scalar/TT energy reduction;
it is not a failure proof for the actual prepared-source range.

## 1. Complete-source identities before continuation

Use the complete H3 realizations in the
[resolvent review](holographic_bulk_harmonic_resolvent_review_20261025.md).
Let K denote the ORIGINAL completed conserved Euclidean source, including
its preparation subtraction once; tau=tr K, L0=-Box, Gm=(L0+m)^-1,
H=Hess, and Rv=Lie_v g. Work first with the actual full sum, not a bank
mask or a bulk-only source. Put

```text
phi=G3 tau,  chi=G4 G3 tau,
C=H-g Box+2g=H+g(L0+2),
div C=0,  tr C=2(L0+3),
K_s=(1/2) C phi,   K_TT=K-K_s.                         (PT1)
```

The commutator div H=d Box-2d proves both identities directly. Thus
K_TT is transverse and traceless, and on the complete common domain it
is exactly the orthogonal TT projection of a conserved K: pairing C phi
with any TT tensor vanishes by integration by parts. There is no additional
transverse vector source in this conserved-source decomposition.

Normalize the mean response as h=R_H K=D_H K/2. Then

```text
h=h_T+h_s,
h_T=2kappa U_TT K,
h_s=kappa(H chi-g phi),
E_H h_T=kappa K_TT,   E_H h_s=kappa K_s,
F h_T=F h_s=0,
tr h=-4kappa G4 tau.                                  (PT2)
```

This agrees with the proposed D_H K formula, including its factor two.
Indeed H^dagger K=0 distributionally, B^dagger K=tr K for B=g-HG4,
and R^dagger K=0. It is not permissible to apply these cancellations to
one Euclidean bank, a spatial restriction, or K_bulk without its original P.

For the parallel tracefree projection Q_tf and S_s=H-g Box/3,

```text
Q_tf K=K_TT+(1/2)S_s G3 tau,
Q_tf h=2kappa U_TT K+kappa S_s G4 G3 tau,
(-Box_tensor-2)S_s=S_s(L0+4).                           (PT3)
```

These are Euclidean operator identities. The TT projector is nonlocal:
even where K vanishes, K_s and K_TT generally do not vanish separately.
Consequently neither term in (PT2) is an independently homogeneous field
off the original source support. Here the actual source is already nonzero
in the preparation gap, so that gap does not supply homogeneity either.

## 2. What the homogeneous cap inherits from each sector

Let C_Sigma take the value and first normal jet of a Euclidean FIELD,
including the original two-bank Wick time-index pullbacks. Thus the source
map in the domain review is A_E K=C_Sigma R_H K; no second inverse is applied.
Let U_H be the same reflecting homogeneous tensor evolution. Define
m_T=U_H C_Sigma h_T and m_s=U_H C_Sigma h_s.
Then m=m_T+m_s is the original homogeneous cap, and

```text
E_H m_T=E_H m_s=0,
tr m_T=0,
F m_T|Sigma=F m_s|Sigma=0,
nabla_n F m_T|Sigma=2kappa n^a(K_TT)_ab,
nabla_n F m_s|Sigma=2kappa n^a(K_s)_ab.                 (PT4)
```

The last two equalities are the already established constraint-root
identity applied to the explicit projected sources. They use their
continued initial traces, not a newly independent state or matter field.
Summing gives exactly 2kappa n^a K_ab. In particular m_T is tracefree,
but is generally NOT spacetime transverse despite the name of its
Euclidean source projector.

Let w=F m and B_v=-Box_oneform+2. The exact operator identities are

```text
F P=B_v F,  P R=R B_v,
B_v w=0,
w|Sigma=0,  nabla_n w|Sigma=2kappa q,  q_b=n^a K_ab,
div m_tf=w+(1/6)d(tr m).                               (PT5)
```

Thus the same original stress constraint fixes a generally nonzero
homogeneous vector root after the source has been removed from the
observation equation. Removing the Euclidean vector-square source term
does not remove this vector Cauchy datum.

On the totally geodesic initial slice, write phi_0=phi|Sigma and
phi_1=nabla_n phi|Sigma. In future normal components,

```text
(K_s)_nn=(1/2)(Delta_Sigma-2)phi_0,
(K_s)_ni=(1/2)D_i phi_1,
q_TT=q-q_s.                                            (PT6)
```

These are explicit scalar constraint loads, with A0=-Delta_Sigma+2
the original H2 scalar constraint operator. The second normal derivative
of phi cancels in (K_s)_nn. The nonlocal loads in (PT6) must be added
before identifying the original local q; neither can be set to zero.

## 3. Exact contact missed by free scalar substitution

There is a useful exact local reconstruction of m_s. Continue phi and chi
to a real initial collar with the same banks. Their equations are

```text
(L0+4)phi=tau+phi,    (L0+4)chi=phi,
P(g f)=g(L0+4)f,     P(H f)=H(L0+4)f.                  (PT7)
```

Let phi_h and chi_h be homogeneous mass4 scalar solutions having the
same value and first normal derivative as phi and chi. Then
m_naive=kappa(H chi_h-g phi_h) does solve P m_naive=0, but in general
it has the WRONG tensor Cauchy data. At a totally geodesic initial cut,
in local Gaussian normal coordinates, define p_chi=chi-chi_h. Its first
two jets vanish and

```text
p_chi|Sigma=partial_n p_chi|Sigma=0,
partial_n^2 p_chi|Sigma=phi_0,
partial_n^3 p_chi|Sigma=phi_1.                          (PT8)
```

The same zero first jets for phi-phi_h give no contribution from its
metric multiple. The missing tensor data, including their signs, are

```text
Z|Sigma=kappa phi_0 n_flat tensor n_flat,
(nabla_n Z)|Sigma=kappa[phi_1 n_flat tensor n_flat
                                  -2 n_flat sym D phi_0],
m_s=kappa(H chi_h-g phi_h)+Z,   P Z=0.                 (PT9)
```

Here n_flat=g(n,.) has n_flat(n)=-1; sym denotes the symmetric product
with its usual factor 1/2. Thus Z_nn=kappa phi_0, Z_ni=Z_ij=0 initially,
and (nabla_n Z)_nn=kappa phi_1,
(nabla_n Z)_ni=kappa D_i phi_0, (nabla_n Z)_ij=0.
These data are nonzero in general. The identity follows by matching
the two tensor Cauchy jets and using the same local homogeneous uniqueness;
it does not require a global positive tensor energy theorem.

An immediate Ward check is

```text
F m_naive=(kappa/2)d phi_h,
F Z|Sigma=-(kappa/2)d phi|Sigma.                        (PT10)
```

This restores F m_s|Sigma=0. Omitting Z would violate even the initial
harmonic condition. Its subsequent root, together with m_naive, is (PT4).
This contact is the failure of a second-order differential intertwiner
to commute with taking *sourced* scalar Cauchy data and then replacing
their equation by a homogeneous one.

The contact Z has zero initial spatial metric and ADM extrinsic-curvature
perturbation on this totally geodesic slice: its spatial value and spatial
normal jet vanish, and its mixed value vanishes. It nevertheless has
nonzero lapse and mixed-normal first-jet data. Thus initial ADM neutrality
does not allow it to be omitted from the harmonic evolution or its Ward
condition. No assertion that all normal-frame/RT joint terms vanish is made.

## 4. Conserved analytic approximants for the completed source

The parent's additional initial Gaussian norm allows an exact repair of
the conservation caveat in its approximation PT8. This uses the existing
complete-H3 source projector, not a new state or an RT projector. Define

```text
P_c=I+F^dagger A_v^-1 R^dagger,   A_v=-Box_oneform+2,
R^dagger P_c=0,  P_c K=K for div K=0.                  (PT11)
```

This is the adjoint harmonic projector in R2 of the frozen resolvent
review. Its boundedness also holds on the parent's
X_(2,alpha)=H2 intersect z^alpha H2, 0<=alpha<1 (the latter notation means
z^(-alpha)J belongs to H2). To see the weighted assertion explicitly,
A_v>=4 and the scalar-weight Agmon identity give

```text
Re <w^2 v,A_v v> >= (4-alpha^2)||w v||_2^2,
w=z^(-alpha).
```

The usual elliptic step is the same complete-H3 bounded-coefficient
conjugation already used in D8--D9: derivatives of log w are bounded.
It gives A_v^-1:w^-1 H1 -> w^-1 H3. The first-order operators R^dagger
and F^dagger then give P_c:X_(2,alpha)->X_(2,alpha), bounded. Weight
commutators are only lower-order terms with bounded geometric coefficients.
All these maps commute with translations and Fourier multipliers in x.

For 0<sigma<a<ell^2/4 let J=exp(a D_x^2)K. The parent's source estimate
puts J in X_(2,alpha), and it remains conserved. Choose ordinary compact
smooth J_n converging to J in that norm, and set

```text
K_n^c=P_c exp(-a D_x^2)J_n,
div K_n^c=0,
||exp(sigma D_x^2)(K_n^c-K)||_X
 <= ||P_c||_X ||exp[-(a-sigma)D_x^2](J_n-J)||_X
 <= C ||J_n-J||_X ->0.                                 (PT12)
```

Thus there is a conservation-preserving approximation in the actual
Gaussian source norm. P_c introduces noncompact y,z tails; these are
controlled in X, not asserted absent. The approximants are not new
factorized physical preparations and do not separately preserve a cap
support gap. They approximate the same completed tensor. Their initial
data converge through the existing full-source map; the two bank traces
are recombined in the original order. A further Lorentzian convergence
claim still needs TD7 or TD8. This construction repairs conservation in
the initial approximation only, not that evolution estimate.

## 5. Independent parent Gaussian-norm audit

Accepted parent:
[prepared tracefree argument](holographic_bulk_prepared_tracefree_argument_20261026.md),
PT1--PT8, SHA256

```text
6ad6a4f70c9f3c4bab8cae7120660107ae5a6590242dd481540d65bca4a10fe7
```

I read the actual source() and factors() implementation as well as the
saved D2--D9 and AF1 bounds. The fixed x heat factor has ell=.16; the cap
depends only on the real y variable. A complex translation x->x+i s
multiplies each original input by exp[s^2/(2ell^2)] and its phase, while
fixed finite derivative seminorms cost only a polynomial in |s|. The
complete source, including P once, is bilinear, so its norm grows at most
polynomially times exp[s^2/ell^2]. No radial smoothness beyond the stated
C2 collar is used by the order-two source estimate.

This is the complex-linear/bilinear extension of the real analytic source
formula. The numerical implementation's `.real` operations, used to recover
real Fourier outputs at real x, must not be applied after the complex
translation. In particular no new conjugation of one translated factor
is inserted. The original source uses S(L,L) and the corresponding bilinear
P, not a replacement Hermitian modulus of a translated leg.

For each weighted geometric derivative the Parseval identity is exactly

```text
int ds exp[-s^2/(2sigma)] ||K_s||_X^2
 =sqrt(2pi sigma) int dk exp(2sigma k^2)||K_hat(k)||_X,k^2.
```

The right side is the squared norm of exp(sigma D_x^2)K, times the
displayed constant. Comparing the left Gaussian with exp[2s^2/ell^2]
gives sigma<ell^2/4=.0064, with no endpoint assertion. Ordinary x shifts,
the Euclidean inverse, Wick index maps and the initial normal jet commute
because their coefficients and the chosen weight depend only on z (and
the cut is the original fixed Euclidean time slice). Spectral truncation
and the existing X2-to-Y2 estimate therefore prove the parent's initial
Gaussian estimate. It is not inferred from the cap gap.

The parent's compact-approximation warning is correct. PT12 above supplies
one conserved noncompact alternative, but does not promote compact tested
evolution to that stronger topology automatically. No correction to the
accepted parent is required. Six parent mechanical checks were reported
as passing; they were not rerun here and are not a continuum propagation
proof.

## 6. Remaining scope

PT1--PT10 give the concrete reduction and contact obstruction, reusing the
accepted Euclidean resolvent identities. They do not prove
TD7 or TD8 from the [energy-domain review](holographic_bulk_tensor_energy_domain_review_20261026.md).
In particular a scalar form-energy estimate does not control a Hessian
without the required additional domain compatibility, and Z still evolves
under the full tensor operator. One cannot discard Z or the vector root
to manufacture a physical TT positivity argument. The actual full-source
range may nevertheless admit a stronger bound; that remains separate.

The additional Gaussian norm is now accepted with the receipt above.
It transfers to the Euclidean scalar potentials and the complete source
projectors because they commute with x translations. It does not supply
arbitrary inverse-radial weights or a bound on the homogeneous tensor
contact Z. In particular PT9 is a local Cauchy reconstruction; a global
claim that its separate Hessian image belongs to the inherited tensor
domain would need its own boundary compatibility proof. Only their same
original full sum has the already assigned cap meaning. The exact
outstanding real-time question is therefore still
TD7 or TD8 on this narrower, conserved, Gaussian-in-x preparation range,
with the original radial coefficients and the compact-region pairing.
No positive physical TT norm, actual-cap failure, physical entropy or
selected E/L value is inferred.

## Operational receipt

AGENTS.md and both checkpoint files were read. Live quota checks at
10:50:58 and 10:51:54 UTC reported 69%; 10:53:47, 10:56:16 and 10:57:20
reported 68%; 10:58:16 and 11:01:16 reported 67%; 11:02:38 and 11:03:26
reported 66%, all above the 35% stop threshold. The 10:53:47--10:56:16
and 10:58:16--11:01:16 composition intervals exceeded the requested
two-minute guard cadence; they are recorded rather than described as compliant.
No agents, external theorem search, new script, numerical source campaign
or frozen-file edits. A small exact symbolic check verified the scalar
source trace, response trace, tracefree source coefficient, all three
initial Ward-contact slots, and the corrected initial scalar trace; all
residuals vanished. It created no script and did not rerun parent checks.
Final review checks: twelve equation labels unique, code fences balanced,
all actual Markdown links resolve, and the accepted parent hash unchanged.
