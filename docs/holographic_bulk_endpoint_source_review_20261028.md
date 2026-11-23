# Endpoint source density and its pairing domain

2026-10-28. Independent targeted review; only this new file written; no agents.
Initial live allowance85% at17:54:55UTC. Watcher41673 confirmed17:54:56UTC.
Core result: exact direct-row mean and finite-order source bound below;
angular placement is a separate obligation, not a classical full-cut claim.

## 1. Original covariance, including its normal contact

Use [G1--14](holographic_bulk_ordered_geodesic_row_review_20261025.md),
the [original normal variation](holographic_bulk_interior_normal_results_20261015.md),
and the [scalar spectral formulas](holographic_bulk_scalar_spectral_review_20261024.md).
Set N=sqrt(2pi), tau=-w', f=f_c=chi H_ell(.-c), psi_c=L_c/sqrt(z).
For p=|k|, the original flat Dirichlet covariance and actual leg are

```text
g_p(z,r)=[exp(-p|z-r|)-exp(-p(z+r))]/(2p), g_0=min(z,r),
psi_hat_c(z,k)=N f_hat(k) int_0^R tau(r)g_p(z,r)dr
             =N f_hat(k) int_0^R w(r)partial_r g_p(z,r)dr,
C0_cc=int d2k/(2pi)^2 f_hat(-k)f_hat(k) K_w(p),
K_w(p)=N^2 int dr ds w(r)w(s){delta(r-s)
             -(p/2)[exp(-p|r-s|)+exp(-p(r+s))]}.          (ES1)
```

The p=0 formula is the continuous limit. The delta term is the original
normal-derivative contact, not a new subtraction. Dirichlet psi(0)=0
and w(R)=0 justify the leg integration by parts; w(0) is NONZERO.
C0_cc is this fixed background number and has zero metric row variation.
At fixed classical metric direction, closing the two scalar legs of G3
gives (two rows)/sqrt(2)=sqrt(2), with no additional Wick factorial.

## 2. Coordinate current and density, derived from G1

Define the original radial operators, applied to the actual psi_c,

```text
U_c(z,X)=int_z^R w'(r)[r partial_r psi_c+psi_c/2]dr,
V_c(z,X)=int_z^R w'(r)psi_c dr,
W_c(z,X)=int_z^R (r^2-z^2)w'(r)psi_c dr.                (ES2)
```

The closed G1 row is A_c[h]=-sqrt(2) int dmu_c xi^mu partial_mu L_c.
Swap the radial triangle before integrating the tangential derivative:

```text
A_c[h]=sqrt(2)N int dz d2X {
 (z/2)f U_c h_zz+z^2 f partial_i V_c h_zi
                    -(z/4)f partial_i W_c partial_i h_zz},
j_zz=(sqrt(2)N z/2){f U_c+(1/2)partial_i(f partial_i W_c)},
j_zi(single mixed slot)=sqrt(2)N z^2 f partial_i V_c,
J^i=-(sqrt(2)N z/4)f partial_i W_c h_zz,
A_density=j_zz h_zz+j_zi h_zi+partial_i J^i.             (ES3)
```

On a finite spatial box the outward flux of J must be kept. Globally,
for admissible tests, the density is precisely the OLD preparation tensor

```text
P_cc,zz=-sqrt(2)N{f U_c+(1/2)div(f grad W_c)},
P_cc,zi=-sqrt(2)N z f partial_i V_c, P_cc,ij=0,
A_c[h]=-1/2 int dz d2X z[P_cc,zz h_zz+2P_cc,zi h_zi]
      =-<P_cc,h>/2.                                    (ES4)
```

Here sqrt(g)=z^-3 and raising both tensor indices gives z^4. This fixes
the factor2 in the invariant mixed contraction; ES3 counts h_zi once.
It agrees with [source-vertex formula(5)](holographic_bulk_source_vertex_review_20261024.md)
and [the preparation-tail tensor](holographic_bulk_preparation_tail_argument_20261015.md).
The complete insertion is K_bulk-P_cc=-T_cc. P_cc is already included
once in a completed b-cap; ES4 cannot be added there a second time.

## 3. Finite-order bound and an explicit exhaustion estimate

For p>=0, ES1 gives |g_p(z,r)|<=min(z,r) and |partial_z g_p|<=1.
Hence ||psi_c(z)||_H6<=C z||f_c||_H6 and
||partial_z psi_c(z)||_H6<=C||f_c||_H6 for0<z<R.
ES2 therefore bounds U_c,V_c,W_c uniformly in H6 on that interval.
The two-dimensional embedding H2 into Linfty bounds all derivatives
through order2 needed in ES4. Products give, with q(f)=||f||_H6+||f||_L1,

```text
||P_cc,zz(z)||_L2_X<=C q(f_c)^2,
||P_cc,zi(z)||_L2_X<=C z q(f_c)^2,
||P_cc||_L2(H3)<=C q(f_c)^2.                            (ES5)
```

Indeed the squared tensor norm times volume is z|P_coordinate|^2 dz d2X.
This recovers the [old finite-order source estimate](holographic_bulk_regulated_coincidence_review_20261024.md)
directly from the actual covariance. For the bounded original centers,
f_c and its first spatial derivatives have a common Gaussian envelope E(X).
The other factors in ES4 have uniform sup bounds, so enlarge E to obtain
|P_cc,zz|+z^-1|P_cc,zi|<=E(X). No Gaussian decay of the propagated psi
is assumed: the explicit unsmeared f factors supply this envelope.

Put m=z^2 h in the Poincare orthonormal frame. For m=z^(1/2)v_field,
Holder in the ORIGINAL REAL source coordinates gives, for any r>2,

```text
|A_c[h]|<=C ||1_(0,R)(z) z^(-1/2)E(X)||_L^(r') ||v_field||_Lr,
r'=r/(r-1)<2,
|A_c[h;0<z<delta]|<=C delta^(1/r'-1/2)||v_field||_Lr.    (ES6)
```

For r=6/(3-2sigma), the boundary error exponent is sigma/3>0.
Transverse cutoff errors decay with the Gaussian L^r' tail of E.
The upper collar introduces no face source, since all ES2 moments vanish
at R. Formula ES6 extends the derivative-free density from smooth metrics
by norm density, even when the original pointwise xi integral is undefined.
Center derivatives of any fixed finite order obey the same estimates,
so finite-variation center integration and same-center approximations
converge in this source-dual norm. This introduces no new boundary source.

## 4. Angular endpoint weight: the parent's continuity estimate is valid

The metric path keeps |y|>=g and0<z_E<=R, hence OS3 puts its whole support
in one CLOSED optical compact B. Euclidean orthonormal frame changes are
rotations. Set P_geom=(a^2-|X|^2-z_E^2)^2+4a^2 y^2, N=csch(v). ES5 gives

```text
N^3 |P_hatE| <= C N^3 z_E^2 E(X)
 = C N P_geom E(X)/(4a^2) <= C_B/v,
R_P(Y):=int_0^(2pi) N^3 |P_hatE(theta,Y)|dtheta <= C_B/v. (ES7)
```

The polynomial P_geom is absorbed by E uniformly in angle and center;
this needs no angular derivative or fixed-angle limit at chart infinity.
Assuming the separately assigned ordered placement reduces to a metric
at REAL(t,Y) with the inherited window bounded by C exp(-|t|), the row
is controlled by int dt dmu_opt exp(-|t|)v^-1|H_hat(t,Y)| on B.
For the weak pieces m=z_L^(1/2)v_field, the bounded Lorentz boost and
J=(a/(cosh(v)cosh(u)+cosh(t)))^3 give the exact sufficient dual weight

```text
K_EP=exp(-|t|)v^-1 z_L^(1/2)/J,
K_EP^p J <= C_B v^(-p/2)exp[(3p/2-3)|t|],
K_EP in L^p(dflat), 1<=p<2;
|endpoint row|<=C_(B,r)||v_field||_Lr(dflat), r>2.       (ES8)
```

Both boundary and time integrals have the strict threshold p<2.
Good pieces with |m|<=C z_L^2(1+|log z_L|)^M give the integrable majorant
v exp(-3|t|)(1+|log v|+|t|)^M; LC2--3 and BC4/BC7 supply that decay.
Boundary/time cutoffs converge by these majorants; Gaussian source tails
and center differences are controlled as above. No additional inverse
acting on the unconserved P_cc is needed. The open obligation is precisely
the ordered common-shift/placement identity before this real-metric bound;
ES4 alone cannot replace G3 by a scalar trace of the quantum full cut.
Final18:02UTC: EM1 source sign, EM3 density, EM4 field norm/exhaustion and EM5 limited scope ACCEPTED; EM2/common free-product placement remains conditional, full physical cut open.
Final parent SHA256:65c1a25ec6ec2894ffa46ff107c1ff187f2f0f488ff932ad371292fb5a1e411d; EM3--5 reread18:02:46UTC, proofs ES5--8 apply unchanged.
Final guard82% at18:02:45UTC; all owned watchers stopped. Direct-check lapse17:54:55--17:57:13 (138s); live watcher does not excuse it.
