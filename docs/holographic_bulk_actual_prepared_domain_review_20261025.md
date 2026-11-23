# Actual prepared cap and affine charged-source domain: independent audit

2026-10-25, interval 8. **Completed bounded audit.** The complete source
has the weighted bound D2; D9–D11 give a constructive extension of its
Euclidean cap value, initial ADM data and RT traces. The sourced local
continuation and the homogeneous cap-Cauchy piece are distinguished in
section 4, including their nonzero gauge-root difference. Parent
constraint C1–C14, with C7a and the corrected RT orientation, are
accepted as specified in section 6.
Only this new review is owned. All earlier notes remain
frozen. No bank replay, numerical source campaign, new source, or agents.

The complete source is

```text
K_E,c=sqrt(2) S(L_c,L_c)-P_cc=-T_cc,
M_E=(1/2)D_H,E K_E.
```

The sign and the single occurrence of P are those of the
[source-vertex review, lines 117–202](holographic_bulk_source_vertex_review_20261024.md).
They must not be confused with the ordinary real-time matter attachment
or the negative action-source response. The
[original cut assignment, lines 17–29 and 65–119](holographic_bulk_original_source_cut_assignment_20261025.md)
uses precisely this cap vertex and retains all normal metric components
in the RT bilinear.

## 1. The original complete source has a useful weighted H2 bound

Use geometric Sobolev norms on complete H3, including all tensor slots.
For a covariant tensor K, its frame components are z^2 K_ab and the volume
is z^-3 dz dX. Frame covariant derivatives are combinations of z partial_z,
z partial_X and constant connection matrices; see the
[radial Hilbert review, lines 38–81](holographic_bulk_radial_hilbert_review_20261024.md).
Let r_o be distance from (z=1,X=0), and set

```text
c_o=cosh r_o=(1+z^2+|X|^2)/(2z),
w_(alpha,delta)=z^(-alpha) c_o^delta,
alpha>=0, delta>=0, alpha+delta<1, 0<=delta<1/2.           (D1)
```

For the actual fixed collar, heat and cap, the following source norm is
finite, uniformly over the original compact center set and hence after
its finite-total-variation center integral:

```text
||w_(alpha,delta) K_E||_H2(H3)<infinity.                  (D2)
```

Here H2 means Sobolev order TWO on H3. It is unrelated to notation for
the two-dimensional initial hyperbolic plane. No removal of ell=.16,
epsilon=.04 or R_c=.4 is made.

Here are the estimates that substantiate D2, rather than inferring it
from smoothness of a sampled tensor. Write psi=L/sqrt(z). The exact
Dirichlet multiplier and its equation give

```text
psi=O(z), psi_z=O(1),
psi_zz=-Delta_X psi+N w' f,
psi_zzz=-Delta_X psi_z+N w'' f.                           (D3)
```

They hold in the necessary plane Sobolev and supremum norms. The weighted
Poisson-semigroup argument in the
[modular-domain review, lines 410–480](holographic_bulk_boundary_mode_modular_review_20261024.md)
also controls one spatial moment in each L2 scalar factor. Differentiating
twice geometrically in the stress uses at most these three scalar radial
derivatives. For P, two radial derivatives use only w'', through its
integrated moments U,V,W. Thus the original C2 profile is sufficient;
infinite radial smoothness is not assumed.

In particular, near zero,

```text
P_zz=B_c(X)+O(z^2),   P_zi=z C_c,i(X)+O(z^3),   P_ij=0,
(K_bulk)_ab=O(z) in the largest covariant components,
z^2 K_E=O(z^2).                                         (D4)
```

The same order is preserved by up to two geometric derivatives, with
the stated weighted plane L2 control. B_c and C_c,i are the actual
nonzero preparation moments, not arbitrary boundary data. The
[preparation-domain review, lines 180–215](holographic_bulk_trace_domain_independent_review_20261015.md)
establishes these lower-end bounds. In particular w(0) is NOT zero.
Removing P below epsilon would change the source rather than approximate
it at the stated fixed regulators.

For large z, P vanishes and the full scalar image difference gives, for
the finite derivative orders required,

```text
||partial^l L||_infinity<=C_l z^(-3/2-l),
||partial^l L||_L2(X)<=C_l z^(-1/2-l),
integral dX (1+|X|)^j |nabla_frame^m K_E|_cov
                              <=C z^(j-3),  j<=2, m<=2. (D5)
```

The last line uses ordinary covariant components for its size and frame
covariant derivatives for differentiation; the corresponding supremum
bound is O(z^-5). Products of the weighted scalar estimates prove it,
just as for the already accepted j=0,1,2 source moments. These are
polynomial propagated tails, not Gaussian tails of L. The
[radial estimates, lines 149–217](holographic_bulk_radial_hilbert_review_20261024.md)
and the preceding weighted source argument supply their input.

Since 4delta<2, the squared weighted H2 radial integrands can therefore
be bounded by

```text
C z^(1-2alpha-2delta)                 near zero,
C z^(-7-2alpha+2delta)                at large z.         (D6)
```

The finite middle interval follows from D3 and the finite preparation
moments. Thus both endpoints are integrable. The leading lower power
comes from P; dropping it would give a falsely stronger lower-end bound.

## 2. A weighted bound for the FULL Euclidean harmonic inverse

The complete auxiliary positive operator is

```text
mathcal P_E=-Box_tensor-2+2g tr,
D_H,E=4kappa mathcal P_E^(-1) S^(-1),
S^(-1)=I-g tr,              mathcal P_E>=1.               (D7)
```

This is the
[qualified full inverse, lines 58–126](holographic_bulk_harmonic_resolvent_review_20261025.md),
not a positive physical metric covariance. The trace reversal is an
algebraic parallel map. Both trace and full tracefree sectors are kept.

For phi=log w_(alpha,delta), geometric bounds give
`|d phi|<=alpha+delta=:gamma<1`. The connection-Laplacian Agmon identity,
first with bounded truncations of the weight, is

```text
Re <w^2 h, mathcal P_E h>
 =q_E[w h]-||d(log w) w h||^2
 >=(1-gamma^2)||w h||^2.                                (D8)
```

The potential commutes with scalar multiplication. Applying D8 to the
inverse, then exhausting the bounded weights, gives its weighted L2
bound. The conjugated operator has uniformly bounded geometric drift
and lower-order coefficients. Complete-H3 elliptic regularity, followed
by interpolation for fractional orders, consequently gives

```text
||w D_H,E J||_H^(s+2)<=C_(s,gamma)|kappa| ||w J||_H^s,
                                                     0<=s<=2. (D9)
```

One may include the unweighted norm on both sides. Uniform bounds for
the finite derivatives of log w follow from those of log z and log cosh
r_o. D9 supplies the estimate needed for the actual source, beyond an
unweighted density assertion. In particular alpha=1/2 and any
0<delta<1/2 are allowed by D2. This half-power weight is useful for
the initial energy, not a change of physical boundary conditions.

All limits in D9 apply to the FULL sum. The scalar0 projector subtraction,
scalar3 cancellation and all diagonal contacts are those in the
[reflecting tensor review, lines 193–228](holographic_bulk_reflecting_tensor_domain_review_20261025.md).
For example separate Hessian-G0-Hessian pieces are not bounded
order-minus-two maps. Extending those pieces separately on the source
space in D9 would lose precisely the cancellations that make D9 valid.
No massless zero mode or new homogeneous solution is added.

## 3. Compact approximations and actual initial/RT traces

First approximate the COMPLETED tensor, using smooth proper exhaustions
of H3, followed by smoothing on compact sets. D2 gives density in the
weighted H2 norm. It even gives a quantitative exhaustion estimate in
the weaker z^(-alpha) norm: a distance cutoff at r_o=L has error
O(exp(-delta L)), since c_o^delta controls the tail and scaled geometric
cutoff derivatives are bounded. A lower cutoff z=e gives norm error
O(e^(1-alpha-delta)); an upper cutoff z=B gives
O(B^(-3-alpha+delta)), with the plane moments retained. These are bounds
for removing tails of the original tensor, not for changing w itself.

A cutoff is generally not conserved. Its derivative flux
`div(chi K_E)=(d chi).K_E` must be retained at every stage. In the full
harmonic inverse it tends to zero in the corresponding weak derivative
norm for a complete conserved source. For a cap bank it instead tends
to the actual initial interface flux. One cannot use conservation of
K_E to erase that limiting bank term.

If the original E integration is restricted to a Euclidean bank ending
at Sigma, its input is 1_E K_E, not the complete global tensor. For any

```text
0<s<1/2,
J_E=1_E K_E belongs to weighted H^s,
M_E,bank=(1/2)D_H,E J_E belongs to weighted H^(s+2).       (D10)
```

For the initial half-space this follows by using signed hyperbolic
distance to Sigma and the one-dimensional fractional Sobolev estimate
for a step. The same assertion holds for a fixed finite set of smooth
or controlled Lipschitz cap interfaces. It does not replace the chosen
cap by a different window. Approximating the step within a proper
normal layer of width eta gives an H^s error O(eta^(1/2-s)) with the
available weighted source trace bounds. The exponent s<1/2 is essential:
the generally nonzero initial source jump precludes the corresponding
H^(1/2) assertion. Smooth compact approximants can stay on the intended
bank while converging in D10.

Apply D9 before taking a trace. The totally geodesic Sigma and the RT
geodesic have bounded-geometry collars. The Sobolev trace maps yield

```text
w M_E|Sigma                 in H^(s+3/2)(Sigma),
w nabla_n M_E|Sigma         in H^(s+1/2)(Sigma),
w M_E|RT                    in H^(s+1)(RT),
w nabla M_E|RT              in H^s(RT).                  (D11)
```

The same maps send the compact approximation errors to zero. Derivatives
of the weight only contribute bounded coefficients. The last line is
the trace of FIRST derivatives, and uses s>0; an unweighted L2 source
alone would give a critical endpoint here, not this conclusion.

At the initial cut the compact analytic kernel has the same Euclidean
value and Wick-rotated first normal jet. D11 therefore defines their
unique continuous extension to the actual cap input. The initial ADM
spatial metric and extrinsic-curvature perturbation are linear maps of
these value/first-jet data, so they converge in the corresponding weighted
trace norms as well. This establishes initial data of this specified
cap inverse. It does not identify them with the full physical prepared
metric, impose F=0 on a windowed cap, or match missing edge data.

For alpha=1/2, the trace weight controls the regularity energy weights
explicitly: if q=z^2 h, then

```text
||z^(-1/2) h||_L2(Sigma)^2=integral z^-3 |q|^2 dx dz,
||z^(-1/2) nabla_n h||_L2(Sigma)^2
     controls integral z^-1 |partial_t q|^2 dx dz,
```

with the fixed connection/lapse terms included. The spatial derivative
part similarly controls the radial energy. On RT, z<=a and
c_o=(1+a^2)/(2z), so the same weighted traces control both conformal
endpoints in L2(du). Products of the two convergent trace factors then
converge in L1 by Cauchy–Schwarz. This applies to the actual algebraic
RT improvement C4/C11 in the original cut assignment and to the
specified first-jet pairings when BOTH legs have this topology. It is
not a proof that the separate mixed fold leg R0 has that topology.

## 4. What the cap gap does, and the correct local sourced continuation

The preparation support is not the support of K_E. In the open strip
|y|<d, d=tanh(.25)/2, the outer factors f_c make P vanish. Nevertheless

```text
K_E=sqrt(2) S(L_c,L_c) generally does NOT vanish there.    (D12)
```

The exact image formula in the
[integrated-charge bounds, lines 24–51](holographic_bulk_integrated_charge_bounds_20261025.md)
gives the original scalar legs and any fixed number of their derivatives
in a common complex-time neighborhood, for example |t|<d/2. A denominator
can be controlled there using |y'|>=d and the original Gaussian moments.
The same formulas give local analyticity in the observation coordinates
for z>0. This is a statement about those prepared legs and their ordinary
stress, not a permission to evaluate the nonanalytic cap mask at complex
arguments or to claim a uniform estimate at arbitrary real time.

For the FULL conserved Euclidean cap response, D7–D9 and the full Ward
identity give

```text
E_H,E M_E=kappa K_E,           F_E M_E=0.                 (D13)
```

It is inhomogeneous near Sigma by D12. The local analytic continuation
of this entire response therefore gives a SOURCED field M_an, with
`E_H M_an=kappa K_M`, where K_M is the continued ordinary matter
attachment. For the complete conserved cap F(M_an)=0 locally and thus
E M_an=kappa K_M. There is no additional real insertion of P. Its
Euclidean nonlocal contribution to M_E and its initial data remains.

The local analytic assertion here concerns compact observation patches
with z bounded away from zero, with time radius small enough for that
patch and the cap gap. Analytic elliptic regularity supplies a germ for
M_E because both coefficients and its source are analytic in this open
strip. It does not supply a uniform analytic norm at both RT endpoints
or at the Poincare horizon. The weighted Sobolev bound D9 alone would
not supply any complex-time continuation.

For a bank ending at Sigma, there is an additional one-sided issue.
The source 1_E K_E jumps there. Locally its analytic source extension
has an analytic Euclidean particular with zero value and first normal
jet, obtained by the noncharacteristic analytic Cauchy construction.
Multiplying that particular by the bank step introduces no delta or
delta-prime because those two jets vanish. Subtracting it leaves a
homogeneous analytic field across the cut. Thus the two one-sided
germs have the SAME value and first jet but different second jets.
One must not analytically continue a step source as though there were
a single homogeneous germ through it.

Let M_h denote the homogeneous harmonic Cauchy extension of the cap
data obtained in D11. Use n_E=+z partial_y, the fixed time-index Wick
map W, and n=z partial_t. Its data are

```text
M_h|Sigma=W M_E|Sigma,
nabla_n M_h|Sigma=i W nabla_(n_E) M_E|Sigma,
E_H M_h=0.                                               (D14)
```

Cap outward normals must first be converted to this declared n_E;
there is no extra reflected-source factor. D14 is the homogeneous
cap-Cauchy piece, often denoted M0 once the compact-kernel cut dictionary
has been matched. A globally integrated complex cap convolution is not
proved to be a bisolution merely by differentiating a single propagator
before crossing its near-Sigma source region.

On a sufficiently small interior causal patch the difference is fixed:

```text
M_an=M_h+p_M,
E_H p_M=kappa K_M,
p_M|Sigma=0,            nabla_n p_M|Sigma=0,
p_M(X)=(1/2) integral_0^t dY C_H(X,Y) K_M(Y),
nabla_n^2 p_M|Sigma=2kappa S^(-1) K_M|Sigma.              (D15)
```

The integral is oriented for negative t. For a forward patch it is
the retarded source particular; a compact test cutoff equal to one
on that patch's causal domain suffices to use the established Green
class. The coefficient is fixed by the original h:T/2 action and the
full harmonic jump, as in the
[sourced-propagation review, lines 143–176 and 192–236](holographic_bulk_sourced_propagation_placement_review_20261025.md).
The ordinary source is K_M for the cap-first insertion and tau_J=-K_M,J
for the action state derivative. They must not be interchanged.

Equation D15 proves the local reconstruction with the same first jets.
It does not extend the noncompact harmonic evolution across arbitrary
reflecting times by an unproved energy continuity theorem. That requires
the matched full tensor initial-boundary realization. It also does not
move a Lorentzian observation vertex to the selected Euclidean branch.

### 4.1 A concrete gauge root of the frozen homogeneous cap piece

There is a useful consequence for the FULL conserved cap in D13.
Although F(M_h)|Sigma=0, it is generally false that F(M_h) vanishes
throughout its homogeneous evolution. Set

```text
q_M,b=n^a K_M,ab|Sigma,    A=Box_vector-2,
E=E_H+D F,    (D F)_ab=nabla_(a F_b)-g_ab div(F)/2.
```

The Einstein normal constraint depends only on the initial ADM metric
and extrinsic curvature. M_an and M_h have the same such data by D15.
Consequently, with H_h=E_H M_h=0,

```text
n^a E M_h,ab=kappa q_M,b,
n^a(D F_h)_ab=(1/2)nabla_n F_h,b   when F_h|Sigma=0,
F_h|Sigma=0,             nabla_n F_h|Sigma=2kappa q_M,
A F_h=0.                                                (D16)
```

The last equation follows from Bianchi and div(D F)=A F/2. In the
matched vector Cauchy/reflecting domain, its unique solution is

```text
F_h=-2kappa C_A(q_M delta_Sigma),
C_A=A_R^(-1)-A_A^(-1),
C_A|Sigma,Sigma=0,        nabla_n C_A|Sigma,Sigma=-I delta_Sigma.
                                                               (D17)
```

These are mixed vector-index jumps. D17 has the MINUS coefficient
because the normal derivative of C_A is minus the identity. The local
version follows on the compact causal patch; the global equality
requires the same extended vector domain and no extra boundary data.
No independent homogeneous vector or zero mode has been appended.

The action observation particular has the opposite root. On the forward
patch, div(Theta(t)K_M)=-q_M delta_Sigma, with the future normal convention.
The Ward identity F D_H^ret=-4kappa A_R^(-1) div therefore gives

```text
F(p_M)=+2kappa A_R^(-1)(q_M delta_Sigma),
F(M_h+p_M)=0.                                           (D18)
```

The source particular's metric value and first jet vanish, so its
initial symplectic contribution is zero; cancellation of the gauge
root uses a SECOND metric jet. It must not be mistaken for a new
initial edge insertion. For a restricted cap with its own interface
Ward term, retain that term instead of applying the full-cap F=0 premise.

The root is not vacuous for the actual original source. With the original
positive center weights and nonzero capped Gaussian preparation,
`L_c=z^(3/2) l_c+O(z^(7/2))` at the initial slice gives

```text
rho_M=n^a n^b K_M,J,ab
 =(3sqrt(2)/4) z^3 integral dJ(c) l_c(x,0)^2+O(z^5).     (D19)
```

The leading coefficient is positive for a nonzero such source. This
only asserts its nonvanishing near the boundary, not pointwise positivity
of all ordered stress components. rho_M is the UNMODULARIZED cap charge.
The earlier rho_mod=0 statement concerns Lie_xi tau_J after the full
reflected modular integration and does not set D19 to zero.

Thus the conditional replacement of F(M0) by zero in original-cut C8
cannot follow from Euclidean conservation if M0 means the homogeneous
piece D14. It holds for the locally completed analytic sourced field,
with its correct observation particular, or after some independently
established physical identification. The saved candidate is not edited.

### 4.2 The affine lower-end source is retained

The initial strip P=0 does not remove P's nonlocal contribution to the
cap inverse. For example, where B_c=P_cc,zz|z=0 is nonzero on the
Euclidean preparation cap,

```text
tr K_E=-z^2 B_c+O(z^3),
tr M_E=-4kappa G4[tr K_E],
(-Box_E+4)(B_c z^2)=4B_c z^2+O(z^4).                    (D20)
```

The leading forced trace particular is therefore +kappa B_c z^2,
with the faster response and homogeneous allowed branches retained.
This is an affine, source-dependent subleading term. It preserves the
leading boundary metric and belongs to the weighted domain D2/D9.
It is not the source-free scalar fast expansion z^(1+sqrt(5)) by itself.
Compact sources vanish near z=0 individually; their limiting forced
coefficient need not be the limit obtained by extracting each compact
source's homogeneous Frobenius coefficients first. D9–D11 control the
fields and cut traces, not that invalid exchange of asymptotic limits.

## 5. Actual charged coefficients: what the source norms contribute

The already established COMPLETE coefficients, with their prescribed bank
pairing, obey

```text
I=O(E^(3/2)), G I=O(E^(3/2)(1+|log E|)) at zero,
I=O(E^(-7/2)), G I=O(E^(-5/2)) at infinity.               (D21)
```

This reuses
[the modular-domain proof, lines 484–612](holographic_bulk_boundary_mode_modular_review_20261024.md),
including P and the cancellation between its complete components. It is
not a new proof for separate Ward bank terms.

For the normalized regular charged metric, q=z^2 h_chi has Fourier
coefficient proportional to `b(E) E^(-1/2) P(Ez) exp(-Ez)` with P vanishing
at least quadratically at zero. Its gauge forcing S=F(h_chi) has the same
scaling in vector frame components. Plancherel in x and s=Ez therefore
give the concrete source/energy weight

```text
integral dx dz z^-3 |S_frame[b]|^2 <= C|kappa| integral dE E |b(E)|^2,
||partial_t^j S[b]||_source^2 <= C_j|kappa|
                                  integral dE E^(2j+1)|b(E)|^2.
                                                               (D22)
```

The analogous charged metric spatial form and kinetic energy have the
same E weight. Any fixed number of geometric spatial derivatives changes
the polynomial P, not this scaling. The original normalization is
sqrt(kappa/2) E^(3/2) for covariant metric modes; replacing it with a unit
PBH coefficient would give the wrong infrared power.

D21 makes D22 finite for j=0,1,2 when b=I, and j=0,1 when b=G I.
No second-time source bound for G I follows from D21. Smooth spectral
band approximations converge in these exact norms. For the first
time-derivative source norm, the ultraviolet errors are at most
O(B^(-3/2)) for I and O(B^(-1/2)) for G I; the allowed infrared logarithm
is integrable. These are constructive forcing estimates for the actual
coefficients, stronger than unweighted coefficient L2 alone.

They are not a uniform evolution theorem for the full reconstructed
vector: source reconstruction, radial spectral threshold and constants
as the lower momentum band tends to zero still belong to the separate
conversion-domain audit. No factor k0^(-1) from a band-gap estimate can
be presumed uniform using D22. This note does not duplicate that evolution
proof. The initial charged-cut invariance and its actual endpoint
majorants are separately established in
[the actual-weight cut review, lines 79–231](holographic_bulk_actual_weight_cut_review_20261025.md).
They are not the state/edge insertion AW13 and do not determine it.

## 6. Parent constraint C1–C14 and C7a: accepted, with explicit estimates

**Accept the
[actual constraint-trace candidate](holographic_bulk_actual_constraint_trace_20261025.md)
at the hash below. No coefficient or sign correction is needed.** Its
conclusion is the forced auxiliary complete-plane response, not the
physical cap or the full mixed leg. The following supplies the bounded
independent challenge of its differentiation and trace steps.

### 6.1 Derivatives and the Hodge resolvent

The initial observation kernel is separated from both actual caps by d.
Thus any fixed finite observation derivative can be taken with uniform
center and polynomial-tail bounds. Observation z derivatives do not
differentiate the C2 preparation weight. The differentiated initial
bounds give, with the declared orientation,

```text
delta j=-z^2(partial_x j_x+partial_z j_z)=O(z^4(1+R)^(-6)),
*d j=z^2(partial_x j_z-partial_z j_x)=O(z^5(1+R)^(-7)).
```

This verifies the particular orders needed in C2; the scalar gap alone
was not used to assume an arbitrary unbounded-time derivative estimate.
All these source norms are integrable in the complete hyperbolic plane.

The shifted Hilbert-complex identity C4 has the correct two minus signs.
With *dx=dz, *dz=-dx, it gives
`w=(j-d G0 delta j+*d G0 *d j)/2`. Its harmonic-one-form component is
j_harm/2. There is no inversion of a scalar zero mode and no deletion
of the L2 harmonic-one-form sector. Coercivity of Delta_1+2 and its
ordinary complete-space elliptic regularity are used on this exact
domain, not on a finite-wedge problem with unchosen boundary values.

### 6.2 The boundary coefficient and the conormal remainder

The Q1 asymptote and the invariant measure give C6 with coefficient
2/(3pi). Near (y,r)=(x,0), a source O(r^p) contributes to its boundary
integrand an integrable radial power R^(p-3), since p>2. For the actual
sources p=3,4,5. In a region of radius O(z) containing the observation
point, dilation and the integrable logarithmic singularity bound the
unscaled Green response by O(z^p). Away from that region, the boundary
kernel majorant is integrable. These estimates justify the limit
uniformly for x in compact intervals. Move x derivatives to the source
before using them; the original tails remove the lateral boundary terms.

C7a is the needed stronger estimate. Put u=G0 sigma=z^2 F. Then

```text
(z^4 F_z)'=-sigma-z^4 F_xx,
z^4 F_z=-integral_0^z [sigma(r,x)+r^4 F_xx(r,x)]dr.       (D23)
```

The kernel argument applied to sigma_xx makes F_xx bounded. The right
side of the first equation is integrable at zero, so z^4 F_z has a limit.
A nonzero integration constant would give F proportional to z^-3 and
u proportional to the excluded slow solution z^-1. Bounded F, already
proved by the coefficient estimate, therefore sets that constant to zero.
This directly justifies the lower integration limit in D23.

For sigma=O(z^4) or O(z^5), D23 gives F_z=O(z), hence
`u=z^2 b_sigma+O(z^4)`. For sigma=O(z^3), it gives F_z=O(1), hence the
O(z^3) remainder. The same proof applies after the required x derivatives.
Further z partial_z derivatives follow from D23 and the controlled
conormal source jets. There is no separately bounded absolute Taylor
remainder being used to discard a logarithm: the scalar equation fixes
the cancellation. This proves the conormal form of C7 needed in C9.

### 6.3 The specified compact approximation and its coefficient rates

Use exactly the parent's common chi_eB=theta_e(z) eta_B(R) on rho and j.
Its derivative terms in delta j_eB and *d j_eB must be included. In the
lower transition r~e they have respectively sizes r^5/e and r^6/e;
these satisfy uniform r^4 and r^5 bounds. Scaled conormal derivatives
preserve those bounds. The large-R cutoff derivatives have no worse
power than the original sources. Thus all source bounds used in D23,
including F_xx, hold uniformly in e,B.

For compact observation x, integrate the C6 boundary denominator first
in y; its integral is a constant times r^-3. The omitted lower rho
region is O(e). For the divergence and curl potentials, the lower
transition terms contribute O(e^2) and O(e^3), respectively. In C8 the
apparently weaker curl bound on j_z partial_y W is improved by moving
partial_y to j_z; this step is needed for the e^3 rate. At infinity,
rho=O(R^-3) with the degree-minus-four boundary kernel gives B^-5,
while j=O(R^-3) with the degree-minus-three derivative kernel gives B^-4.
Consequently all three rates are correct:

```text
b_rho error <=C(e+B^-5),
A error     <=C(e^2+B^-4),
B_function error <=C(e^3+B^-4).                          (D24)
```

Translation of the fixed finite number of observation x derivatives to
the cut source preserves the same estimates. In particular the uniform
conormal C7 remainder survives the compact approximation; a cutoff layer
does not generate an uncontrolled z^4 log z term.

There is also a direct norm explanation for the L2 RT convergence.
The parent approximants converge in rho's L2 norm and j's Hodge form
norm. On H2, the Weitzenboeck identity makes the latter, together with
L2, equivalent to geometric H1. Elliptic regularity gives

```text
G1(j_eB-j) ->0 in H3(H2),
L G1(j_eB-j) ->0 in H2(H2),
G0(rho_eB-rho) ->0 in H2(H2).                            (D25)
```

The codimension-one RT trace maps then control the forced fields and
their first geometric derivatives in L2 on the whole complete RT
geodesic. These are specific strong source topologies; arbitrary L2
one-form convergence would not give the displayed first-derivative
trace result. For global L1, use the stronger actual endpoint majorants:
C7/C9 uniformly give frame O(z^2), z=a sech u. Their integrable bound
and interior convergence prove L1 as well as L2 convergence. This
supports the parent's section 5, including the first derivative traces.

For an algebraic ADM pairing a bounded-frame test suffices with these
forced-sector bounds. A current involving derivatives of the OTHER
test still requires its corresponding jet bound or trace norm. Nothing
in C1–C10 supplies an arbitrary physical test's domain, state/edge data,
or the old complex-fold limits.

### 6.4 Right restriction, weighted inverse, and the corrected surface sign

The parent's subsequently added C11–C14 are also **accepted with their
stated bulk-projection scope**. The earlier complete-plane geometric
extension of j is an auxiliary smooth source. The modular identity was
proved for right observables; it does not give that smooth formula as
the charge of complementary observables. In the free scalar algebra,
using commutation with the open complement, the natural L2 bulk
projection is j^R=1_r j. This is the unique such L2 extension by zero.
Interior identities and this L2 extension do not determine an additional
RT-supported distribution or the physical state/edge functional. Nor
does this argument promote the modular tangent to a bounded affiliated
one-sided Hamiltonian. Those are not needed for the following inverse.

On complete H2 the Weitzenboeck identity is

```text
Delta_1=-D^2-1,
A1=Delta_1+2=-D^2+1>=2,
q1[v]=||D v||^2+||v||^2>=2||v||^2.                      (D26)
```

The last gap follows from Delta_1>=0, including its harmonic sector;
it is stronger than estimating the displayed potential alone. For
omega=z^(-beta), |d log omega|=beta, so the exact weighted identity
has margin 2-beta^2. The bounded-weight argument and conjugated elliptic
regularity give

```text
||omega G1 j^R||_H2(H2)<=C_beta||omega j^R||_L2(H2),
                                      0<beta<sqrt(2).    (D27)
```

The actual disk source has near-boundary squared norm integrand at
worst z^(6-2beta) dz dx: a one-form's metric factors cancel its volume
factor. Thus beta<7/2 suffices for the source, and beta=1 satisfies
both restrictions. No tangential derivative of the step is set to zero.

Multiplying Lw by omega differs from L(omega w) by a bounded geometric
zeroth-order term. The bounded-geometry RT trace theorem consequently
gives exactly the parent's regularities

```text
omega w^R|RT in H^(3/2)(RT),
omega Lw^R|RT in H^(1/2)(RT).                            (D28)
```

Weighted L2 compact smooth approximations to j^R converge through D27
and then D28; they need not converge in H1, which the jump generally
precludes. These are traces of the inverse and its FIRST derivative.
They do not supply traces of every second derivative of w^R, or first
derivatives of the forced extrinsic curvature, for this discontinuous
source. The stronger smooth-extension statement D25 is not substituted
for the right-restricted problem.

At beta=1, unweighted L1 convergence follows quantitatively from
`||z^-1 (Lw_n^R-Lw^R)||_L2(RT) ||z||_L2(RT)` and the analogous value
bound, since z=a sech u. This controls both conformal endpoints without
claiming the pointwise C7 expansion for a discontinuous source.

For the distributional Hodge sources, d1_r=-m_flat delta_RT gives

```text
delta j^R=1_r delta j+j(m) delta_RT,
*d j^R=1_r *dj-j(e_star) delta_RT
      =1_r *dj+j(e_RT) delta_RT.                         (D29)
```

The last sign is substantive. With volume form z^-2 dx wedge dz,
`m=(zx/a)partial_x+(z^2/a)partial_z` and
`e_RT=(z^2/a)partial_x-(zx/a)partial_z` obey
`vol(m,e_RT)=-(x^2+z^2)/a^2=-1` on RT. Therefore e_star=-e_RT
is the Hodge-induced tangent and `*(m_flat wedge e_star,flat)=1`.
The current candidate C14 has this correction explicitly. Both fixed
surface terms are retained by the full vector identity C3/C4; neither
is an added delta source in A1 w^R=j^R or a freely adjustable edge term.

## 7. Disposition and exact remaining limitation

The new full-cap result is the weighted source/inverse bound D2/D9
and the compact trace extension D10–D11, including preparation's lower
endpoint and the full-kernel massless cancellations. Section 4 gives
the correct local sourced reconstruction from those first jets and
the nonzero gauge root of its homogeneous cap piece. Euclidean source
conservation cannot be transferred to F(M_h)=0 without the observation
particular. This conclusion has the original action signs and does not
assume a full gravitational cut.

The parent constraint C1–C10/C7a are accepted for the smooth auxiliary
forced sector, with D23–D25 making the conormal and approximation steps
explicit. The different actual right-supported bulk projection C11–C14
has the weighted inverse/trace bound D27–D28, with the corrected surface
orientation D29. Neither construction supplies physical edge matching.
The charged-source weights D22 provide a compatible actual forcing
topology; full vector evolution is left to its separately assigned audit.
No initial state/edge insertion, complete mixed-contour response, or
selected E/L residual is determined by these source-domain results.

Reviewed parent constraint input SHA256:
`fff476cb9e687e7338e8bc716e2edfa18fb70abdab219ab9fee5deeeac4c5bed`.
The earlier C1–C10/C7a-only read had hash
`c10dc144a5270b255e2c12ceafc1f1761665aecacbae8ed148948353c77226ce`;
the later hash includes section 6 and its explicit e_star=-e_RT correction.

Other principal inputs at read:

```text
ce873970d095f3d722a8ed7f30bbcfc5b3cbeec6f2f5e59509ded05adc5e55da
docs/holographic_bulk_integrated_charge_bounds_20261025.md
adbeea3ca3fa915d903595b35a54fb7b8f8039320019f993b3b65fe9b7c7d478
docs/holographic_bulk_original_source_cut_assignment_20261025.md
1e73bbec4ee949dc058be6710400747bfbb90d4f9cf4631731e628457208329f
docs/holographic_bulk_boundary_mode_modular_review_20261024.md
42a57f0129001a8c6e7b932695f26cab81e7a8634130020392ad11cba8ba05c0
docs/holographic_bulk_reflecting_tensor_domain_review_20261025.md
```

No parent coordinate checks or bank campaigns were repeated. This was
a bounded analytic audit, and only this new review was written.
