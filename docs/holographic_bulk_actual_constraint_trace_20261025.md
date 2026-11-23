# Actual integrated source: constraint response and RT traces

2026-10-25, interval8. Parent construction for independent challenge.
This extends the interval7 source trace to the forced **auxiliary**
complete-H2 constraint response. It does not select the physical RT
Poisson, TT, slicing or charged data, and does not evaluate a selected
E/L diagram. Those distinctions are needed when matching physical legs.

Inputs are the [actual charge bounds](holographic_bulk_integrated_charge_bounds_20261025.md),
the [combined scalar domain](holographic_bulk_combined_source_domain_review_20261025.md),
and the accepted [ADM constraint inverse](holographic_bulk_momentum_cut_review_20261025.md).
Use the latter's action, signs, and complete-space Friedrichs realization.
The original heat/cap/radial source and its matched reflected bra are fixed.

## 1. Source class obtained from the original preparation

On the initial plane gamma=z^-2(dx^2+dz^2), write

```text
rho=z^2 tau_J,tt,
j=j_mod,x dx+j_mod,z dz,
A0=-Delta_gamma+2, G0=A0^-1,
A1=Delta_Hodge,1+2, G1=A1^-1.
```

The full integrated modular density is zero. The mean source rho need
not be zero. Let R=sqrt(x^2+z^2). Interval7 gives

```text
|rho|<=C z^3(1+R)^-6,
|j_z|<=C z^3(1+R)^-6, |j_x|<=C z^4(1+R)^-7.          (C1)
```

The same gapped image kernel can be differentiated a fixed finite
number of times in x: its source Gaussian has all x derivatives and
moments, with compact center measure. At z=0 the even expansion of
L/z^(3/2) is differentiable in z. Consequently the differentiated
versions of C1 hold, with one inverse power of (1+R) per x derivative;
a z derivative lowers the explicit z power by one or adds one inverse
power of (1+R). No extra radial derivative of the original C2 source
weight is used: observation derivatives act on the separated kernel.

For orientation dx wedge dz, *dx=dz and *dz=-dx. Thus

```text
delta j=-z^2(partial_x j_x+partial_z j_z),
*d j=z^2(partial_x j_z-partial_z j_x),
|delta j|<=C z^4(1+R)^-6,
|*d j|<=C z^5(1+R)^-7.                                (C2)
```

All three scalar sources in C1--C2 belong to L2(dSigma), and j is in
the form domain of the Hodge Laplacian. They are smooth near the
initial slice, including controlled conormal boundary expansions.
This is for the assembled original charge, after the scalar modular
limit in the prescribed spacetime-test order; not an estimate for a
standalone exponentially shifted modular fold.

## 2. A vector inverse without inverting the scalar zero mode

Define two scalar potentials

```text
f=G0[delta j],       g=G0[*d j].
w=(1/2)(j-df+*dg).                                    (C3)
```

Then w=G1[j]. One proof is the Hilbert-complex resolvent identity

```text
(Delta_1+2)^-1
  =(1/2)[I-d(Delta_0+2)^-1 delta
           -delta(Delta_2+2)^-1 d].                    (C4)
```

It first holds on smooth compact forms by commutation with d and
delta, and extends in the Hodge functional calculus. The minus in
delta=-*d* on two-forms gives the plus *dg in C3. It follows from
Delta_1=d delta+delta d and 2G1=I-G1 Delta_1, without a scalar
Delta_0^-1. Hence the L2 harmonic-one-form sector is retained with
weight 1/2, exactly as in the accepted constraint inverse. It is not
silently removed by selecting exact and coexact potentials alone.

The physical coefficient in the maximal particular is unchanged:

```text
k_forced=-kappa Lw,
p_forced^ij=-(sqrt(gamma)/2)(Lw)^ij,
(Lw)_ij=D_i w_j+D_j w_i-gamma_ij D_a w^a.              (C5)
```

The complete metric response still needs independent physical data.

## 3. Boundary coefficients fixed by the actual source

The already normalized scalar Green function is

```text
G0(X,Y)=Q1(Z)/(2pi),
Z=[(x-y)^2+z^2+r^2]/(2zr),
Q1(Z)=(Z/2)log[(Z+1)/(Z-1)]-1.
```

Since Q1(Z)=1/(3Z^2)+O(Z^-4), its response to any of the three
sources sigma=rho, delta j, *dj has boundary coefficient

```text
b_sigma(x)=lim_(z->0) G0[sigma](x,z)/z^2
  =2/(3pi) integral_(r>0) dy dr
                     sigma(y,r)/[(x-y)^2+r^2]^2.        (C6)
```

The volume measure r^-2 cancels the r^2 in the Green asymptote.
This limit does not follow from pointwise kernel convergence alone.
For x in a fixed compact interval, split the Y integration into
sqrt((x-y)^2+r^2)>c z and its complement, including a fixed-size
multiple of z around the observation point. In the far part the
Q1 bound supplies the integrable boundary majorant. In the near part
hyperbolic dilation and the integrable logarithmic Green singularity
give O(z^p) for G0[sigma], where sigma=O(r^p), p>=3. Dividing by z^2
therefore leaves O(z^(p-2)), which tends to zero. An intermediate
annulus is controlled by the same radial power. At spatial infinity
the bounds C1--C2 give an integrable majorant. These estimates are
uniform on compact x intervals.

For x derivatives, use the simultaneous translation symmetry of the
kernel and integration by parts to move derivatives to sigma before
making these estimates. All lateral terms vanish by C1--C2. Thus
b_sigma and the finite required x derivatives exist. Local elliptic
estimates on dilated balls, together with the scalar equation, bound
the corresponding conormal z derivatives; no generic L2 trace theorem
is substituted for these source estimates.

In particular, putting A=b_(delta j) and B=b_(*dj),

```text
f=z^2 A(x)+O(z^4),        g=z^2 B(x)+O(z^4),
G0[rho]=z^2 b_rho(x)+O(z^3),
w_x=-z B-(z^2/2)A'+O(z^3),
w_z=-z A+(z^2/2)B'+O(z^3).                            (C7)
```

Here errors have the stated finite x/conormal derivatives uniformly
on compact intervals. The absence of a z^3 term in f and g follows
from A0(z^3 c)=-4z^3 c+O(z^5) while their sources begin at z^4 and
z^5. The roots of the scalar homogeneous indicial equation are -1
and 2; the nonnormalizable root is absent in the inherited inverse.

For an elementary remainder estimate, put G0[sigma]=z^2 F. Its exact
scalar equation is

```text
partial_z(z^4 partial_z F)=-sigma-z^4 partial_x^2 F.    (C7a)
```

The kernel argument applied to partial_x^2 sigma bounds F_xx, uniformly
on compact x intervals. Interior estimates on hyperbolic balls give
z^4 F_z->0 at the lower endpoint. Integrating C7a from 0 therefore
gives F_z=O(z) for sigma=O(z^4) or smaller, and F_z=O(1) for
sigma=O(z^3). Integration once more proves the C7 remainders and
their x derivatives. Further conormal derivatives follow by
differentiating this equation with the already bounded source jets.
In particular no absolute estimate on a separately expanded Green
kernel remainder is used to discard a possible logarithm. The scalar
equation fixes the cancellation directly and uniformly for the
source cutoffs in section5.

For a direct source-only expression, let
W_x(y,r)=r^2/[(x-y)^2+r^2]^2. Integration by parts in C6 gives

```text
A(x)=2/(3pi) integral [j_x partial_y W_x+j_z partial_r W_x] dy dr,
B(x)=2/(3pi) integral [j_x partial_r W_x-j_z partial_y W_x] dy dr.
                                                               (C8)
```

No surface term survives at r=0 or infinity under C1. Near (x,0),
derivatives of W have degree -3 and the original j vanishes at least
as r^3. Their product is locally integrable. The formulas retain all
of the original source; A and B are not free boundary coefficients.

## 4. The forced metric data have an integrable RT trace

In these coordinates the tracefree derivative is

```text
(Lw)_xx=partial_x w_x-partial_z w_z-2w_z/z,
(Lw)_zz=-(Lw)_xx,
(Lw)_xz=partial_x w_z+partial_z w_x+2w_x/z.
```

It follows that

```text
(Lw)_xx=3A+O(z), (Lw)_zz=-3A+O(z),
(Lw)_xz=-3B+O(z).                                    (C9)
```

Thus its orthonormal components are O(z^2), as are those of the mean
conformal particular s_mean=2kappa G0[rho] gamma. The orthonormal
components of w itself are O(z^2). The required finite conormal and
geometric derivatives obey the same bounds. On the original RT curve
x=a tanh u, z=a sech u, its unit tangent and normal are bounded
orthonormal combinations. Hence these forced data and their first
geometric derivatives have O(exp(-2|u|)) endpoint bounds and finite
L1 and L2 traces with measure du. Smoothness controls the finite
middle portion of the curve.

For example the canonical density p_forced^ij is O(z^2) in these
coordinates, whereas s_mean,ij=O(1). Their local product is integrable
near the conformal boundary. The previously known vanishing of their
pure-trace/tracefree ADM contraction is not counted as a new result.
The new content is the explicit original-source response coefficients
and the endpoint trace control, which permit comparison with other
initial-data sectors. An ADM bilinear with an admitted bounded-frame
test has a controlled forced-sector RT limit.

This does NOT show that the actual physical response has only C5.
Finite-wedge Poisson data, charged boundary modes, independent TT
data, lapse/shift and the RT frame/embedding remain separately fixed
by the physical contour. Nor does this establish continuity of a
spacetime metric current for an arbitrary Hodge L2 sequence. Use the
specific source bounds and approximations, not an unrestricted trace
claim. The bare M0,R0, their source particular evolutions, and all cut
improvements still have to be matched before evaluating Res_EL.

## 5. A compact-source approximation that also controls this RT trace

Take smooth cutoffs theta_e(z), zero below e and one above 2e, and
eta_B(sqrt(x^2+z^2)), one below B and zero above 2B. Their scaled
derivatives are uniformly bounded. Use the SAME products to define
rho_eB=theta_e eta_B rho and j_eB=theta_e eta_B j. They converge in
their stated L2 spaces, including j's Hodge form norm. The added
derivatives of theta_e are confined to z~e, where 1/e<=2/z; derivatives
of eta_B are confined to R~B. Thus the differentiated source bounds
C1--C2 hold uniformly for this particular approximation.

For x in a fixed compact interval and B sufficiently large, C6/C8
give quantitative bounds for the leading boundary coefficients:

```text
|b_rho-b_(rho_eB)| <= C(e+B^-5),
|A-A_eB| <= C(e^2+B^-4),
|B_coefficient-B_eB_coefficient| <= C(e^3+B^-4).         (C10)
```

The name B_coefficient in the last line distinguishes C7's function
from the radial cutoff B. These bounds also hold for the fixed finite
number of x derivatives used above. For example integration over y
of [((x-y)^2+r^2)^-2] is proportional to r^-3. The lower source rho
therefore contributes integral_0^(2e) O(1) dr=O(e).
For delta j_eB the differentiated cutoff produces O(r^5/e) on the
transition, in addition to O(r^4); the boundary integral is O(e^2).
For *d j_eB its radial-cutoff derivative multiplies j_x=O(r^4),
giving O(r^6/e) in addition to O(r^5), hence O(e^3). Equivalently the
apparent O(e^2) absolute bound on the j_z partial_y W term is improved
by integration by parts in y. The compact x bounds and translation
argument still apply. At infinity C8's derivative kernel is O(R^-3)
and j=O(R^-3); their two-dimensional integral is O(B^-4). C6 for rho
gives O(B^-5). Cutoff derivatives have no worse powers.

On compact interior sets, coercivity plus interior elliptic estimates
give convergence of the forced potentials and their required jets.
The uniform source estimates give the endpoint O(z^2) bounds from
section4 uniformly in e,B. Interior convergence and these endpoint
majorants then imply convergence of the forced RT data in L1(du)
and L2(du), including the first geometric derivatives used here.
This supplies a specific compact approximation for the auxiliary
constraint sector. It is not a claim that an arbitrary L2 sequence
has a continuous RT trace, nor a convergence theorem for M0,R0 or
their complex contour products.

## 6. The right-restricted charge is a different, also controlled input

The smooth geometric formula for j above extends to the complete
initial plane, but the scalar modular identity was proved for RIGHT
observables. It does not identify the complementary scalar charge
with that geometric extension. In the leading free scalar algebra,
the right modular perturbation commutes with compact complementary
observables. Its initial matter projection therefore has the natural
right-supported extension

```text
j^R=1_r j,       r={x^2+z^2<a^2,z>0}.                 (C11)
```

Possible gravitational edge charges remain separate. The smooth
complete-space construction in sections1--5 must not silently be
substituted for C11. C11 has a jump at RT; its scalar Hodge potentials
have surface-distribution sources. Estimating those potentials
separately as smooth scalar sources would be incorrect.

There is a direct full-vector estimate that avoids that problem.
For omega=z^(-beta), 0<beta<sqrt(2), the Hodge Friedrichs operator
A1=-D^2+1>=2 gives the weighted identity and bound

```text
Re <omega^2 w,A1 w>
 =q1[omega w]-||d(log omega) omega w||^2
 >=(2-beta^2)||omega w||^2,
||omega G1 j^R||_H^2(H2) <= C_beta ||omega j^R||_L2(H2).
                                                               (C12)
```

Here H^2 on the left is Sobolev order two; H2 in parentheses is the
hyperbolic initial plane. Prove the first line with bounded weights,
use coercivity, then exhaust the weight. The conjugated connection
Laplacian has bounded drift and lower-order coefficients, giving the
second line by complete-space elliptic regularity. The original
source bound and compact disk imply omega j^R is L2 for beta<7/2;
thus beta=1 is an admissible concrete choice in C12. No derivative
of 1_r is discarded in this vector equation.

On the complete RT geodesic, bounded-geometry trace estimates now give

```text
omega w^R|RT in H^(3/2)(RT),
omega Lw^R|RT in H^(1/2)(RT),       w^R=G1 j^R.         (C13)
```

They supply L2 traces for the actual right-supported forced vector
and extrinsic-curvature data. Because z=a sech u, Cauchy--Schwarz
also gives their L1 traces:
integral |Lw^R| du <= ||z^-1 Lw^R||_L2(du) ||z||_L2(du),
and similarly for w^R. This includes the two conformal endpoints.
The pointwise C7--C9 expansion of the smooth extension is NOT claimed
for this discontinuous-source problem.

Smooth compact approximations of j^R converge in weighted L2; apply
C12 and then C13 to obtain convergence of precisely these RT traces.
No H^1 convergence of the discontinuous j^R is required. This is also
why a generic L2 trace assertion is insufficient but the **inverse**
followed by the trace is controlled here. The C12 estimate does not
give a trace of every second derivative of w^R, or every spacetime
metric jet; no such conclusion is used.

For clarity, the surface sources in the scalar-potential representation
are fixed, not independent edge parameters. Let e_RT denote the
original tangent from B9/AW3: e_RT=(z^2/a)partial_x-(zx/a)partial_z.
For the Hodge orientation dx wedge dz used here, the induced tangent
is e_star=-e_RT. With m outward,

```text
delta j^R=1_r delta j+j(m) delta_RT,
*d j^R=1_r *dj-j(e_star) delta_RT
       =1_r *dj+j(e_RT) delta_RT.                     (C14)
```

These signs use d1_r=-m_flat delta_RT and
* (m_flat wedge e_star,flat)=1; the original e_RT has the opposite
orientation. They must not be mixed with its spacetime Stokes sign.
The whole-vector C3/C4 identity retains them together. They do not
add a delta source to A1 w^R=j^R. The boundary-source components from
interval7, j(m)=O(z^5), j(e)=O(z^4), make their endpoint data finite.
This construction fixes a mathematical particular for the actual
right matter projection. The physical RT Poisson/TT/slicing/edge
matching remains an additional requirement, exactly as before.

Status: candidate analytic construction, pending independent review
and exact coordinate/sign checks. No numerical campaign or new
entropy coefficient is claimed.
