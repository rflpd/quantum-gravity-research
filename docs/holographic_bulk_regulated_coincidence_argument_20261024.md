# Coincidence and gauge pairing in the original fixed-regulator source

2026-10-24. The previous goal turn made progress: the separated crossed
metric and its compact-interior Laurent limit passed numerical checks and
separate analytic reviews. The present question is whether the already
declared regulated source has that singular limit. The October9 point-split
interior/trace-layer result and October15 continuous-domain theorem are
reused, not rediscovered. No full entropy or regulator removal is claimed.

## Exact source functional and polarization

Fix the existing positive heat width ell, compact normalized radial profile
w(z) supported in 0<z<R_c, cap mask chi, boundary representative g0 and
boundary-anchored geodesic normal operator O_w[g]. The leading pure-source
functional uses A=integral J(b) [O_w(f_b)]^2, where
f_b(X)=chi(X) H_ell(X-b). Its fixed-g0 reference is a c-number and its
interior metric variation is zero under the stated prescription.

Introduce a centered within-cap split a n through

```
A_a = integral db J(b) O_w(f_(b+a n/2)) O_w(f_(b-a n/2)).
```

The heat/cap operators and geodesic extension remain the same. This is an
auxiliary regulated family whose a=0 member is the original local source,
not a change to the opposite-cap crossed graph or a new physical state map.
The cap acts in X and is held fixed: differentiating the center b must not
differentiate or translate that mask.

Let N=sqrt(2pi), c=-sqrt(2), P the existing half-line Dirichlet multiplier,
L_f=sqrt(z)P f, j_f=N z^(5/2)w'(z)f. Define symmetric bilinear stress
mathcal T(f,g)=c S(L_f,L_g)+mathcal P(f,g). Polarizing the actual previously
derived preparation tensor gives

```
P_zz(f,g) = (cN/2){ f Ug+g Uf
                     +(1/2) div[f grad(Wg)+g grad(Wf)] },
P_zi(f,g) = (cN z/2){ f partial_i(Vg)+g partial_i(Vf) },
P_ij(f,g) = 0.
```

U,V,W are the fixed radial tail multipliers in the preparation-tail
argument. At f=g these reduce exactly to that original source. Direct
variation of A_a has one operator variation on each leg, yielding the
same polarization. The scalar and preparation divergences cancel:

```
div[c S(L_f,L_g)]_b = (c/2)(j_f partial_b L_g+j_g partial_b L_f),
div P(f,g) = -div[c S(L_f,L_g)].
```

For T_a=integral J mathcal T(f_+,f_-), put
S_a=c integral J L_+ L_- and
C_a=(c/2) integral J(L_+ j_-+L_- j_+). The complete trace remains

```
tau_a=-(Box-3)S_a/4+C_a/2+z^2 P_zz,a.
```

The preparation and inhomogeneous scalar terms cannot be removed by the
coincidence limit at fixed regulators.

## Strong convergence in the already qualified source space

The map b -> f_b is smooth into every spatial Schwartz seminorm on a
compact set of centers, at fixed ell>0. The existing multiplier estimates
and radial endpoint bounds extend by polarization to mixed legs. They
define continuous bilinear maps into L2(H3) for mathcal T and H2(H3) for
S. The constants depend on ell,w,chi and the source support.

For f_n=partial_(b,n)f_b and f_nn=partial_(b,n)^2f_b, Taylor expansion
therefore gives in these GLOBAL norms

```
T_a=T_0+a^2 T_(2)+O_L2(a^4),
T_(2)=(1/4) integral J[mathcal T(f_b,f_nn)-mathcal T(f_n,f_n)],
S_a=S_0+O_H2(a^2).
```

The same fixed-regulator endpoint estimates apply to all center derivatives
needed by the remainder. This is stronger than the earlier unregulated
compact-interior limit. It is not uniform as ell or the radial width vanishes.

Let A3=-Box+3 and G2=L_TT^(-1)P2 be the already qualified complete-H3
Friedrichs inverses. For these conserved L2 sources their selected response
is

```
R(T)=-8pi G g A3^(-1)tr T+16pi G G2 T.
```

This rewrites the October15 trace-plus-TT theorem; it does not change its
domain or omit psi_extra. The scalar term solves the COMPLETE trace.
P2 annihilates pure-trace tensors. Scalar and TT response pieces are
orthogonal in L2, ||A3^(-1)||<=1/3 and ||L_TT^(-1)||<=1. With
T_tf=T-g tr(T)/3 this gives

```
||R(T)||_2^2 <= (64pi^2 G^2/3)||tr T||_2^2
                    +256pi^2 G^2||T_tf||_2^2
              <= (16pi |G|)^2 ||T||_2^2.
```

Consequently h_a=R(T_a) converges to h_0 in L2 at order a^2. No a^(-1)
homogeneous subtraction belongs to this fixed-regulator Hilbert problem.
This excludes directly importing the unregulated separated metric family
as a regulator-uniform solution; it does not determine the endpoint defect
when the preparation regulators are subsequently removed.

The same operator representation supplies a precise common-domain pairing:

```
B(T1,T2)=<T1,R(T2)>
 = -8pi G<tr T1,A3^(-1)tr T2>
   +16pi G<P2 T1,L_TT^(-1)P2 T2>,
B(T1,T2)=B(T2,T1),
|B(T1,T2)|<=16pi |G| ||T1||_2 ||T2||_2.
```

This is a reciprocal Euclidean response form on the declared source space,
not yet its identification with the original Lorentzian graviton covariance
or the paper's modular cut. The conformal term is negative; no positive
probability covariance is asserted. The formula does not authorize a
one-sided spatial cutoff, omission of action surface terms on a finite
region, or an interacting entropy inference.

## The regulated gauge change and its preparation compensation

For a center-integrated S_a, the same estimates extend to H3: in the collar
P_zzz=p^2 P_z+N w'' supplies the third radial derivative; the C2 cutoff and
fixed spatial smoothing suffice. At infinity all additional orthonormal
derivatives retain integrable Poisson tails. Thus grad S_a is H2 and
Hess S_a is H1 in the fixed problem. Put

```
chi_a^flat=-2pi G dS_a,
Lie_chi_a g=-4pi G Hess S_a.
```

Here the superscript flat denotes the lowered covector, not flat spacetime.
This is the regulated analogue of the previous local finite gauge relation,
not a claim that R(T_a) equals the unregulated h_fin or h_TT.
H1 density of compact smooth vectors and div T_b=0 imply

```
<T_b,Lie_chi_a g>=0.
```

The physical bulk and preparation pieces need not vanish separately:

```
<T_bulk,b,Lie_chi_a g>
 = 4pi G <div T_bulk,b,dS_a>,
<T_prep,b,Lie_chi_a g>
 = -4pi G <div T_bulk,b,dS_a>.
```

At fixed regulators the source divergence is supported in the radial
collar. These forms explain how the explicit source vertex can compensate
a local bulk gauge change. On a finite region keep the outward boundary
term 2 integral_boundary n_a T^ab chi_b. On a wedge that term includes
the cut; this full-space identity does not compute the actual QES charge
or remove the stress-volume term in the paper's4.68.

The earlier unregulated vectors are not in these spaces. Their nonzero
bare boundary pairing and the new zero TOTAL full-space pairing do not
contradict each other. Passing between them still requires a common weak
limit of the sources, response, preparation vertex and boundary action.

## Required challenge and numerical scope

An independent analytic review must challenge the polarized functional,
global Taylor estimate, response bound/reciprocity and H3 gauge-domain
step. The companion finite-source pilot checks implementation of the
polarized source and its second center derivative at declared points.
It does not numerically prove the Hilbert estimates or regulator removal,
and it does not evaluate a missing matter/entropy contribution.
