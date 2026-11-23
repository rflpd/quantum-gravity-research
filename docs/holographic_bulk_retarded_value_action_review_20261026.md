# Retarded tensor values: a scalar cascade with retained Ward data

2026-10-26. Bounded independent action review. Core saved before 12:23.
Only this new file is edited. No source, state, normalization, regulator,
charged mode or reflecting boundary condition is changed.

**There is an exact triangular scalar reconstruction of the full tracefree
operator in the Poincare frame. It retains the Ward vector as an independent,
source-determined intermediate field.** It is not a decomposition into free
scalar and free gauge waves, and its rescaled variables do not automatically
belong to the standard scalar form domain. The actual leading corner gives
a concrete failure of that shortcut.

## 1. Normalization and the Ward datum that must be reconstructed

Use g=z^-2(-dT^2+dx^2+dz^2), P=-Box_tensor-2+2g tr,
E_H=SP/2 and S=I-g tr/2. The mean remains h_E=D_H,E K_E/2,
E_H h_E=kappa K_E for the ORIGINAL completed conserved K_E, with its
preparation subtraction once. Let m be the homogeneous full cap with
the same complete Cauchy data, tau=tr m and t=m-g tau/3. Then

```text
(-Box_scalar+4)tau=0, P_tf t=(-Box_tensor-2)t=0,
w=div t=F(m)+(1/6)d tau,
B_v w=0, B_v=-Box_oneform+2,
w|Sigma=(1/6)d tau|Sigma,
nabla_n w|Sigma=2 kappa q+(1/6)nabla_n d tau|Sigma,
q_b=n^a K_L,ab|Sigma.                                 (VA1)
```

The original full field has F(m)|Sigma=0 and normal F(m)=2kappa q;
the tracefree field generally does not have zero initial divergence.
The scalar part in VA1 uses the actual mass-four Cauchy trace, including
its normal Hessian jet. No TT positivity or vanishing transverse Ward
root is assumed. In particular the full reflected density is nonzero
even though its initial momentum vanishes.

For an inhomogeneous tracefree tensor write P_tf t=J, tr J=0, without
absorbing any normalization into J. In the original mean equation this
is J=2kappa K_tf. All formulas below are linear operator identities for
this J, not additional metric half-vertices.

## 2. Exact scalar reconstruction of the vector intermediate field

Put L0=-Box_scalar=-z^2 partial_z^2+z partial_z-z^2 Box_eta,
Box_eta=-partial_T^2+partial_x^2, chi=div w and j=div J.
The identities div P_tf=B_v div on tracefree tensors and
div B_v=(L0+4)div give B_v w=j and (L0+4)chi=div j.
A direct one-form Christoffel calculation gives

```text
(B_v w)_z=(L0+3)w_z-(2/z)div w,
(B_v w)_i=(L0-2z partial_z+4)w_i+2z partial_i w_z.
```

Thus the vector can be computed in the triangular order

```text
(L0+4)chi=div j,
(L0+3)w_z=j_z+2 chi/z,
(L0+3)(z w_i)=z j_i-2z^2 partial_i w_z, i=T,x.         (VA2)
```

These are scalar equations for the coordinate components indicated.
The time component is a component, not a positive vector polarization.
For the homogeneous cap j=0, but chi and w need not vanish: their
Cauchy data are induced by VA1 and the vector equation. A scalar mass
shift, and the factors z and z^-1, are part of the identities.

For a construction starting from chi and these scalar solutions, the
divergence compatibility error e=chi-div w obeys

```text
(L0+2z partial_z)e=0,
(L0+3)(e/z)=0.                                       (VA3)
```

Indeed the reconstructed vector has B_v w=j+2e dz/z; taking its
divergence and subtracting the chi equation yields VA3. With compatible
initial jets and the inherited zero error boundary realization this
error vanishes. Assigning unrelated scalar boundary conditions would not
establish that realization.

## 3. Exact tensor reconstruction from w

Write q=z^2 t, q_ij=A_ij-eta_ij U/2, q_zi=V_i, q_zz=U,
eta^ij A_ij=0. These are all five tracefree components, not a TT
truncation. Let mathcal J=z^2 J be the frame source and let J_A denote
its tangential tracefree block, J_V its mixed block and J_U its radial
entry. Define K_ij(V)=partial_i V_j+partial_j V_i-
eta_ij partial^k V_k. The exact divergence formulas are

```text
w_i=partial^j A_ji+partial_z V_i-3V_i/z-(1/2)partial_i U,
w_z=partial^i V_i+partial_z U-3U/z.                   (VA4)
```

Substituting these in the full T3 equations gives the scalar cascade

```text
L0(U/z^2)=J_U/z^2+4w_z/z,
L0(V_i/z)=J_V,i/z+2w_i-2partial_i U,
L0 A_ij=J_A,ij-2z K_ij(V).                            (VA5)
```

For example the first undivided equation is
(L0+4z partial_z-8)U=J_U+4z w_z. Its left side is
z^2 L0(U/z^2), verifying both the shift and the source factor. The
second undivided equation has L0+2z partial_z-3, equal to z L0 on
V_i/z. No inversion of a spacetime TT projector is used.

There is a direct converse check, not dimension counting. Set
d=div t-w for a field assembled by VA5. Its tensor equation has errors

```text
(P_tf t-J)_A=0,
(P_tf t-J)_V,i=-2z d_i,
(P_tf t-J)_U=-4z d_z,
(P_tf t-J)_T=+4z d_z                                 (frame entries).
```

Applying div P_tf=B_v div and using B_v w=j gives

```text
L0 d_i=0,
(L0+2z partial_z-3)d_z=0,
L0(d_z/z)=0.                                         (VA6)
```

The cancellation follows directly by differentiating the displayed
frame errors: their Ward components are
4d_i-2z partial_z d_i+2z partial_i d_z and
8d_z-4z partial_z d_z-2z partial^i d_i. These cancel the
corresponding connection terms of B_v, leaving VA6.
Compatible zero error Cauchy data and boundary traces therefore recover
the original tensor equation. For common smooth compact causal data
these identities hold within the already admitted reflecting kernel
realization. An extension to the actual boundary-reaching data must
retain the SAME induced scalar boundary/initial conditions, not choose
independent scalar states or independent fast conditions for each row.

## 4. Retarded action interpretation and the exact remaining bound

For past-compact smooth J, VA2 and VA5 can be read as successively forced
scalar retarded equations, with all derivatives acting on the original
distributional source. Schematically the last three rows are

```text
U=z^2 G0^R[J_U/z^2+4w_z/z],
V_i=z G0^R[J_V,i/z+2w_i-2partial_i U],
A_ij=G0^R[J_A,ij-2z K_ij(V)],                         (VA7)
```

plus their actual Cauchy evolutions when the problem starts on Sigma.
The notation G0^R in this representation is conditional on the inherited
compatible scalar realization just specified. It is not an assertion
that every individually rescaled row has standard finite scalar energy.
A step source must be differentiated WITH its initial contact: j=div
(theta J) is not theta div J. The original homogeneous cap must instead
use VA1. This keeps the normal constraint root that a free Rv ansatz
would erase.

The earlier contact Z is retained in the Cauchy data used here. In the
scalar-source reconstruction m_s=kappa(Hess chi_h-g phi_h)+Z,
Z_nn=kappa phi0 and (nabla_n Z)_ni=kappa D_i phi0 initially.
Its tracefree projection and trace each feed the present cascade. There
is no identity allowing VA7 to delete those data. Initial ADM neutrality
of Z does not imply neutrality for this tensor Cauchy problem.

There is a specific domain obstruction to replacing this cascade with
a sum of ordinary positive scalar energies. The actual forced radial
initial coefficient has U=u0 z^3+..., hence U/z^2=u0 z+... . Its
mass-zero scalar radial energy contains
integral z^-1 |partial_z(U/z^2)|^2 dz, which diverges logarithmically
where u0 is nonzero. For t=Q_tf m the fast scalar trace subtraction also
contributes a power z^(Delta-2), but it does not remove this forced z
term. This is not a failure of the desired tensor VALUE bound: U itself
still has its original z^3 behavior.

The concrete reduced estimate needed is therefore a compatible weighted
VALUE estimate for the affine scalar cascade VA2/VA5, including the
z^-1 factors and differentiated forcing, followed by multiplication by
z^2 or z. Standard scalar form energy for U/z^2 does not supply it.
The cascade may expose cancellations or permit direct kernel estimates;
this review does not prove their weighted mapping or TD8. Its merit is
an exact full-component reduction with explicit compatibility equations,
not an assertion of a completed propagator bound.

## 5. Audit of the c-family Proca peel

Let c=c_x(0,x), e=partial_y c_y(0,x), D=e+partial_x c, and let chi_r(z)
be a fixed smooth radial cutoff equal to one in the collar. These are
the actual extracted Euclidean coefficients, not new mode amplitudes.
The proposed covector data are

```text
xi_T=0, xi_x=chi_r z^2 c/4, xi_z=-chi_r z^3 D/8,
partial_T xi_x=partial_T xi_z=0,
Pi_T=partial_T xi_T=partial_x xi_x+partial_z xi_z-xi_z/z.
B_v xi=0.                                             (VA8)
```

The last initial formula makes div xi=0 exactly, including derivatives
of the cutoff. The T component of B_v xi at the reflected slice gives
partial_T^2 xi_T=0, hence partial_T div xi=0 as well. The scalar
(L0+4) divergence equation preserves zero divergence in the compatible
reflecting realization. Equivalently this is the transverse massive
vector equation with Proca mass squared four. Then Rxi is tracefree,
P_tf Rxi=0 and F(Rxi)=-B_v xi=0. In particular it cannot reproduce the
nonzero root in VA1; that remains in the complementary tensor data.

In the collar chi_r=1, exact differentiation of Rxi and use of its
vector equation at the slice give

```text
Pi_T=-z^2 e/4,
V_x=z^3 c-z^5 D_x/8,
U=-z^4 D, T_b=z^4 D, a=z^4(c_x-e)/4, b=V_T=0,
partial_T V_T=-z^3 e-z^5 D_xx/8,
partial_T b=z^4 c_xx/2.                               (VA9)
```

This accepts all proposed leading values and the leading mixed time
jet. It also supplies two higher terms that should not be silently
equated with the actual source. The actual c-family has

```text
(partial_T b)_actual,c
   =-z^4(partial_y^2 c_x+partial_x partial_y c_y)|0/4,
(partial_T b)_actual,c-(partial_T b)_peel
   =-z^4[partial_y^2 c_x+partial_x partial_y c_y
                                      +2partial_x^2 c_x]|0/4. (VA10)
```

No earlier Ward relation makes this bracket zero. Thus VA8 is a valid
peel of the lowest c data, not the entire c Cauchy germ. Its extra z^5
value terms and the order-z^4 velocity discrepancy are retained in the
initial remainder. They are harmless for the stated beta=2 INITIAL
weighted remainder norm: z^5 values and z^4 velocities are integrable
there. This fact is not a propagation theorem for that remainder.

The cutoff preserves the vector constraint through Pi_T, and changes
the higher data only in its explicitly retained transition region.
All finite tangential derivatives required here are provided by the
actual coefficient bounds. A Proca energy controls the appropriate
vector field strength and mass norm; an estimate for the tensor Rxi
in the desired global value topology still requires the corresponding
derivative/domain estimate. No such bound is asserted by appealing to
the word Proca or to a positive metric covariance.

## 6. The a and gamma families remain distinct

The tangential field q_ij=z^2 a_ij(T,x), with V=U=0, is exactly a
homogeneous tracefree harmonic solution if div_eta a=0. In two boundary
dimensions this also implies Box_eta a=0. With a_TT=a_xx=a,
a_Tx=b and reflected b(0)=0,

```text
a(T,x)=[a0(x+T)+a0(x-T)]/2,
b(T,x)=[a0(x+T)-a0(x-T)]/2.                           (VA11)
```

It has F=0 and the correct b_T(0)=a0'. As an uncut global field its
coordinate components are z-independent and it need not satisfy the
original upper-radial domain. A radial cutoff introduces retained
forcing. This local exact expression is not a license to substitute
an inadmissible stationary charged representative for the complete cap.

For gamma the Hessian mass-four intertwiner remains exact, but its
actual tensor Cauchy data include the previously proved contact Z.
The new scalar cascade does not remove that contact or the remaining
transverse Ward field. These observations rule out generation of the
full prepared cap solely by a free Rxi and a free Hessian scalar, while
leaving a concrete forced scalar reconstruction VA2/VA5 available.

## 7. Parent stronger-forcing receipt

Read [the retarded value argument](holographic_bulk_retarded_value_argument_20261026.md),
all sections and equations RV1--RV7, SHA256

```text
208709f767baebc3f22838f06e09a7cd88754762ef579496e9c0271173b8f8e8
```

Accept its stated approximation/forcing result, with no correction needed.
For delta=sqrt(5)-2, Delta=3+delta, the scalar fast infinity branch has
leading r^-delta e_U. The tracefree B_x maps e_U to 3e_Vx.
The mixed radial indicial coefficient at power Delta+1 is -2Delta.
Thus the displayed positive coefficient 3d/(2Delta) in p_delta produces
exactly the negative of the residual 3d T^-delta U' z^(2+delta)e_Vx.
All four remaining terms RV5 have the stated signs and powers: two
ordinary second derivatives and the two first-order connection terms.

The cutoff theta(T/z) makes this an actual zero-Cauchy-data correction
at every fixed interior point, supported away from the characteristic
front. Its corner scaling is T^4, with first derivatives T^3, and its
base-energy norm tends to zero. Its added radial power is fast. It
changes an auxiliary approximation with its retained forcing, not the
state, initial contact, original vertex or reflecting slow traces.

After removal of the scalar fractional term, the remaining infinity
power is at most r^-1 times finite logs. The weighted radial integrand
is therefore rho^(5-2beta) times logs, requiring beta<3. The scaling
of its norm is T^(2-beta), integrable at zero for the same strict
inequality. The exterior region uses beta>2 to obtain the displayed
power bound. The integer repair and cutoff commutators have the same
scaling, while RV5 has faster radial powers. This verifies the sufficient
open range 2<beta<3, without asserting an endpoint or optimality.

The initial remainder conversion also checks: a z^(4+eta) conormal
remainder contributes the extra factor z^(6+2eta-2beta) in dz/z after
the worst derivative weight. The full original peeling and its first
jets are required. The approximation q_app by itself does not perform
that peeling; VA9--VA10 illustrate the kind of remaining data that must
still be carried. In particular no actual-cap propagation claim follows
from RV7. The weighted retarded map, or its direct value/dual-pairing
replacement, remains the precise missing estimate.

In VA2 a mere weighted L2 bound for J does not give an L2 bound for
div div J. These derivatives must be treated in their weak spaces and
combined with the subsequent scalar inverses, keeping the initial
contacts. Thus the new cascade does not automatically convert RV7 into
the desired map. No independently positive tensor energy is used.

## Verification, inputs and completion

The inherited identities and Cauchy contact were read in the
[prepared tracefree review](holographic_bulk_prepared_tracefree_action_review_20261026.md),
SHA256 92060cab4391892fc7efd78df3635bbdaea0a2a83b827e5da50e15fc3162c5e3,
and the full component system in the
[reflecting review](holographic_bulk_reflecting_tensor_domain_review_20261025.md),
SHA256 42a57f0129001a8c6e7b932695f26cab81e7a8634130020392ad11cba8ba05c0.
The source-jet qualification uses the frozen
[tangential action review](holographic_bulk_tangential_corner_action_review_20261026.md),
SHA256 c7feef06f0f902d109b96e4df73862cd55c245b61ea1cc4fcc2b643465acc67e.

A small exact calculation independently evaluated the one-form rough
Laplacian from Christoffel symbols; all three VA2 component residuals
vanished. It also checked the scalar radial rescalings and the explicit
Proca initial jets in VA9. The tensor defect equations follow by the
displayed first-order differentiation. No new theorem, numerical source
campaign, parent test rerun, new script, agent or other-file edit was used.

AGENTS.md and both checkpoints were read. Pre-work guard at 12:10:52
reported 53%; dedicated monitor 42202 was started and confirmed live,
with valid 45-second readings throughout. Direct checks at 12:12:13,
12:13:29,12:15:22,12:16:48,12:21:04,12:23:21 and12:24:40 all remained
above the 35% stop, ending at 51%. Some composition intervals exceeded
the separate two-minute guard/inspection cadence despite the live
monitor; this is not represented as full cadence compliance.
This completes the bounded algebra/action review. TD8 and the actual
physical fold/entropy identification remain unproved.

Final checkpoint: the monitor's 12:25:29 reading was 51%, and its
dedicated process was stopped successfully. Eleven equation labels are
unique, fences balanced, local links valid, and the parent hash unchanged.
No reviewer process remains.
