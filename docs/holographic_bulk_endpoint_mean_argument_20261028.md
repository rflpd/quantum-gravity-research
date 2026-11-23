# Direct endpoint rows: selected mean projection and boundary norm

2026-10-28. Working argument under independent placement and source
reviews. Keep the original prepared source, same-center pair, normal
weight, fixed C0, both banks and original ordered metric covariance.
This concerns the DIRECT two geodesic rows in a specified leading
free-product contraction. It does not reorder the quantum source word
or establish the full physical gravitational cut algebra.

## EM1. Close the scalar pair without moving the metric line

At a common faithful finite free-product regulator, write the ordered
three-slot row G3 of the
[geodesic review](holographic_bulk_ordered_geodesic_row_review_20261025.md).
Its metric insertion is at p0=(s,X_j),0<s<r_j, with actual angle theta0.
The two scalar insertions are at their distinct angles theta1,theta2.
Take the selected contraction joining those two c scalar slots to each
other, retaining the metric slot in its ORIGINAL position relative to
the b metric vertex. Free scalar and metric factors commute; two metric
factors need not. This reduction is performed in each unchanged word W.
The retained metric contraction is D_W, with all its branch labels.

The scalar contraction is the original ordered Euclidean covariance,
including its derivative-slot and normal contact prescription. Both
direct rows give the known first variation

```text
A_c,row[h]=Tr_scalar A_c,row[h]
 =-sqrt(2) integral dmu_c(p) xi^mu[h](p) partial_mu L_c(p)
 =-1/2 integral_H3 dV_E P_cc^(ab) h_ab.                 (EM1)
```

This is precisely G14 and the old source-vertex identity, now used in
the resolved metric slot of W. Neither an independently normalized
conditional scalar state nor a metric-dependent subtraction is used.
Fixed C0 has zero direct derivative. No extra P is added to the b-cap,
whose completed K_b already includes its own preparation contribution.

In a non-factorizing constrained cut, G11--G12's actual metric/scalar
brackets remain extra terms. EM1 does not set them to zero. Nor does
it remove the quantum metric commutators of OC9--OC14 when different
words are compared. Closing each scalar pair is not a license to
replace D_W by a freshly geometrically ordered covariance.

## EM2. Midpoint reanchoring on the same spectral word

Let m=(theta1+theta2)/2. For a metric modular-frequency component nu,
the three-slot midpoint expression contains exp((theta0-m)nu)h_nu.
The closed scalar pair is invariant under common real modular flow,
so contributes zero total modular frequency in this selected projection.
At finite regulator the exact multiplier is

```text
F_m(nu)=integral_R W_m(t)exp(i nu t)dt
       =-beta nu exp(m nu)/expm1(beta nu), beta=2pi,
W_theta(t)=1/[4 sinh^2((t+i theta)/2)], F_m(0)=-1,
exp((theta0-m)nu) F_m(nu)=F_theta0(nu).                (EM2)
```

Thus this particular scalar-closed row can be anchored at its METRIC
angle theta0. This is an algebraic multiplier identity before taking
limits, not a contour shift through another source operator. Differentiated
slots must be combined before this step: differentiating m also shifts
every relative argument, and partial_m F_m=nu F_m cancels those common
shift terms as in G13. The metric angle is never replaced by theta_j.

The Fréchet map has G13's minus sign, while EM1 has the geometric minus.
Consequently the projected direct modular row has the finite formula

```text
(delta K_c)_row,mean
 =+1/2 integral dtheta dmu_opt N^3 P_hat,c(theta,Y)
             : integral_R dt W_theta(t) h_hat_E(t,Y)
   -Tr(A_c,row) I.                                      (EM3)
```

Here P_hat is the original Euclidean orthonormal-frame tensor, and
h_hat_E(t,Y) denotes the SAME metric operator analytically identified
with the real static field using the inherited tensor Wick map. All
tensor Jacobians and Wick factors are retained in this pairing. There
is no derivative of the cap mask at a complex point. The source density
and its theta are real Euclidean labels. The reference centering term
is written explicitly; it vanishes for a centered free metric, not
for an arbitrary external c-number metric direction. Formula EM3 is
not a construction of a positive state for the harmonic conformal mode.

## EM3. A sufficient original-source density bound

The old preparation moments give P_zz=B_c(X)+O(z_E^2),
P_zi=z_E C_c,i(X)+O(z_E^3), P_ij=0, with the actual fixed C2 weight.
Each term contains f_c or its finite derivatives multiplied by bounded
scalar-leg moments. Gaussian moments yield rapid plane decay uniformly
in the compact center set. Thus for enough finite M,
|P_frame,E|<=C_M z_E^2(1+|X|)^(-M) on0<z_E<=R.
Its support stays in |y|>=g and z_E<=R. The optical image is in the
same fixed closed rectangle B as OS3, and theta has the same positive
distance from0 and2pi. Euclidean orthonormal frame rotations are bounded.

Using z_E=a sinh(v)/D_theta, N=csch(v), and
a/D_theta=sqrt(P_polynomial)/(2a), all remaining inverse D_theta powers
are polynomial in the original X,z_E and are absorbed by those moments.
It follows that the integrated density obeys

```text
R_c(v,u)=integral dtheta N^3 |P_hat,c(theta,v,u)|
                  <= C_c/v,       (v,u) in B,            (EM4)
```

with uniformly bounded C_c for actual centers. Since |W_theta(t)| is
bounded by C_gap exp(-|t|), a sufficient direct-row pairing norm is

```text
N_EP(H)=integral_R dt exp(-|t|)
                    integral_B v^-1 |H_hat(t,Y)|dmu_opt. (EM5)
```

No inverse on the nonconserved P tensor is introduced. This is a direct
source/field pairing. The frame Wick factors do not change the absolute
norm. The original radially anchored moment, including z_E=0, is retained.

## EM4. The actual cap belongs to this direct-row pairing domain

Use the accepted decomposition q_P=q_good+q_weak on the finite Poincare
wedge. The weak sum is r_hom-D(LQ_app), with
|q_weak|<=C_a z_L^(1/2)|w_field| and Ext(w_field) in H^sigma(R3),
0<sigma<sqrt(5)-2. On the fixed closed optical rectangle B the boost is
uniformly bounded in real time. With D_t=cosh(v)cosh(u)+cosh(t),
z_L=a sinh(v)/D_t and J=(a/D_t)^3, the exact measure change is
dT dx dz_L=J dt dmu_opt. Thus EM5 for q_weak is bounded by the flat
integral of |w_field| against

```text
K_EP=exp(-|t|) v^-1 z_L^(1/2) J^-1.
integral K_EP^p dT dx dz_L
 <= C_(B,p) integral_0^V v^(-p/2)dv
                integral_R exp[(3p/2-3)|t|]dt < infinity,
                                                   0<p<2. (EM6)
```

The comparisons use sinh(v) comparable to v on B and D_t comparable
to exp(|t|); the bounded u integral and cosh(v) factor are included.
Set r=6/(3-2sigma)>2 and p=r/(r-1)<2. Flat Sobolev and Holder give

```text
N_EP(q_weak)<=C_(B,sigma)||Ext(w_field)||_H^sigma.       (EM7)
```

Boundedness alone is insufficient for q_good because of v^-1. The
stronger radial behavior is available: a is z_L^2 times a bounded
chiral coefficient; gamma and full trace are O(z_L^Delta), Delta>3;
and Q_app is O(z_L^2(1+|log z_L|)^M) on the whole finite wedge.
For Q_app, its pre-front/corner values are z_L^(3+n) times bounded
profiles. On T/z_L>=R, the leading term is z_L^2 T^(n+1), with lower
powers in T/z_L and finite logarithms. Since |T| is bounded, these
give the displayed bound uniformly through T=z_L=0; the repaired
terms have radial powers at least3 and positive remaining time powers.
Finite coefficient H_x^1 norms control x uniformly. Hence

```text
|q_good|<=C z_L^2(1+|log z_L|)^M
 => N_EP(q_good)<infinity.                              (EM8)
```

Indeed z_L is comparable to v exp(-|t|) on B, so the bound is a finite
integral of v exp(-3|t|) times a polynomial in |t|+|log v|. The same
estimates hold for differences of all coefficients and remainder data
in the source-preserving topology. They retain the actual fractional
jets, full trace and Ward/contact rows, not a free TT replacement.

These estimates admit a continuous direct-row functional after the
finite EM2 combination. First prove EM3 on common smooth regulated
metric tests, with the original word and tensor Wick conversion.
Approximate q_weak in its H^sigma representation and q_good by the
proved coefficient topology. Alternatively the weighted L1 norm EM5
admits common compact smooth metric approximants by cutoff, dominated
convergence and interior mollification. EM4 and the uniform window
bound make the limit independent of this approximation and compatible
with the actual center quadratures. This is not a standalone limit
of exp((theta0-m)ad_H)h on a rough field before F_m is included.

## EM5. Scope and the still missing physical equality

The candidate supplies the continuum DIRECT-ROW MEAN functional on
the actual harmonic b-cap, conditional on the inherited common free
product row/covariance realization and the unaltered ordered W. It
keeps the two endpoint rows through -P_cc/2, with their metric path
angle and source contact. It is not the generic partial trace of an
interacting logarithmic resolvent: the contraction is made inside the
finite free reference modular integrand, where stationarity was used.

The accepted bulk matter vertex and this direct row retain different
original contour labels. Their continuous existence does not prove
that their sum equals the paper's selected E/L coefficient. Keep
OC9's interlacing correction, G11--G12's possible constrained-cut
brackets, normalization/reference variations and the physical surface
current as separate entries. Do not reclassify an imaginary preparation
row as the real spine, factor a joint resolvent, erase contact Z, or
add the preparation tensor twice. No numerical amplitude, complete
entropy correction, new empirical evidence or novelty is claimed.
