# Induced scalar boundary domains for the full harmonic cascade

2026-10-26. Bounded independent action review. Core saved before 12:46.
Only this file is edited. The original source, preparation subtraction,
half-vertex, reflecting tensor realization and Cauchy contact are retained.

**In a smooth homogeneous tensor collar the forced fractional powers and
resonant logarithms lie in the ordinary scalar Friedrichs form domains.
They do not require new scalar slow boundary data.** The actual initial
corner is different: U/z^2 has a non-form z term. It requires an explicitly
retained affine initial lift, or an equivalent weak extension of the same
scalar evolution, rather than deletion or arbitrary boundary driving.
Below are the coefficients, error traces and a compatible lift prescription.

## 1. Operators and the meaning of the scalar realization

Keep the conventions of the frozen retarded-value action review. For the
tracefree field t=m-g tau/3, q=z^2 t, use (A_ij,V_i,U), T_b=-U,
w=div t and chi=div w. Set

```text
Delta=1+sqrt(5), alpha=Delta-2, delta=Delta-3,
L0=-z^2 partial_z^2+z partial_z-z^2 Box_eta,
Phi=U/z^2, Psi_i=V_i/z, W_i=z w_i.
(L0+4)chi=0,
(L0+3)w_z=2chi/z,
(L0+3)W_i=-2z^2 partial_i w_z,
L0 Phi=4w_z/z,
L0 Psi_i=2w_i-2partial_i U,
L0 A_ij=-2z K_ij(V).                                 (SC1)
```

SC1 applies where the tensor equation is homogeneous; the source entries
in VA2/VA5 are restored for inhomogeneous problems. Initial data are not
set to zero unless they are actually zero. In particular w=F(m)+d tau/6.
The original normalization is m_E=D_H,E K_E/2, E_H m_E=kappa K_E,
so the tracefree frame source is 2kappa(K_E)_tf in the corresponding
covariant equation. No new factor of two is inserted in SC1.

For scalar L0+mu, the indicial polynomial is I_mu(p)=mu-p(p-2).
The slow/fast pairs are (1-sqrt(5),Delta),(-1,3),(0,2) for mu=4,3,0.
Friedrichs means exclusion of the independent slow homogeneous trace,
with the reflecting form closure. It does NOT mean that every forced
solution has pointwise leading power equal to the free fast root.
In the collar a power z^p with p>1 has finite local scalar form energy;
finite logarithmic factors at p=2 or3 cause no exception.

## 2. Exact homogeneous-collar coefficient dictionary

Let a_ij be tangential tracefree, d_i=partial^j a_ji,
d=partial^i d_i, and Cc=partial^i c_i. Let u be the tracefree radial
fast coefficient; it is not the original forced u0 at the initial cut.
The full reflecting tensor equations give

```text
A_ij=z^2 a_ij+O(z^4 log z),
V_i=z^3[c_i-(d_i/2)log z]
                       +(3/(2Delta))partial_i u z^(Delta+1)+...,
U=u z^Delta+z^4[(d/2)log z-Cc-3d/4]+... .              (SC2)
```

These are homogeneous-collar coefficients, not an expansion assumed
uniform through the actual initial corner. Computing the divergence
BEFORE assigning scalar boundary data gives

```text
w_z=delta u z^(Delta-1)-(d/4)z^3+...,
w_i=(d_i/2)z^2+(delta/Delta)partial_i u z^Delta+...,
chi=delta alpha u z^Delta+... .                       (SC3)
```

In particular the apparent z^3 log z term in w_z cancels. In chi, the
order-z^4 contributions div(d_i/2) and 2(-d/4) cancel as well. These
cancellations fix the induced error domains below.

Writing chi_D=delta alpha u, w_3=-d/4 and W_3,i=d_i/2, the scalar
boundary expansions and their required subtractions are

| Scalar row | Induced leading expansion | Independent slow trace |
| --- | --- | --- |
| chi, mass4 | chi_D z^Delta + ... | coefficient of z^(1-sqrt(5)) is zero |
| w_z, mass3 | (chi_D/alpha) z^(Delta-1)+w_3 z^3+... | coefficient of z^-1 is zero |
| W_i, mass3 | W_3,i z^3+(delta/Delta)partial_i u z^(Delta+1)+... | coefficient of z^-1 is zero |
| Phi, mass0 | u z^alpha-2w_3 z^2 log z+Phi_2 z^2+... | independent constant coefficient is zero |
| Psi_i, mass0 | -W_3,i z^2 log z+c_i z^2+(3/(2Delta))partial_i u z^Delta+... | independent constant coefficient is zero |
| A_ij, mass0 | a_ij z^2+O(z^4 log z) | independent constant coefficient is zero |

Here Phi_2=-Cc-3d/4. To extract a free fast coefficient, subtract the
displayed earlier fractional term and resonant logarithm first. All of
them are fixed by the preceding rows, not independently chosen boundary
sources. No subtraction is needed merely to put these homogeneous-collar
fields in their local scalar form spaces, since alpha>1.

The coefficients can be checked without an inverse formula:

```text
I_3(Delta-1)=2alpha,
I_0(alpha)=4delta,
L0(b z^2 log z)=-2b z^2-z^4 log z Box_eta b,
I_0(Delta)=-4.                                       (SC4)
```

In the third line b=b(T,x); cutoff derivatives, if present, are also retained. Thus
the sources 2chi/z,4w_z/z and2w_i force precisely the fractional and
logarithmic entries in the table. For example a cutoff lift
u(T,x)z^alpha has L0 image 4delta u z^alpha-
z^(alpha+2)Box_eta u, plus the cutoff commutator. This is an exact
particular subtraction, not permission to omit its latter terms.

## 3. Boundary realization of both compatibility errors

First construct chi,w_z,W_i by their scalar equations with the no-slow
conditions above. Let e=chi-div w. As proved in VA3,
(L0+3)(e/z)=0. The forced z^(Delta-1) coefficient of w_z cancels
chi_D in e. The leading possible remaining coefficient is

```text
e/z=-[partial^i W_3,i+2w_3]z^3+... .                  (SC5)
```

There is no z^-1 scalar slow trace. This is a genuine mass-three fast
error field; its fast coefficient is not prescribed independently.
With its actual zero Cauchy error and the common upper/causal realization,
scalar uniqueness gives e=0 and hence w_3=-div W_3/2. This derives the
boundary relation; it does not assume that all fast coefficients vanish.

For the next reconstruction let D_b=div t-w. VA6 gives
L0 D_i=0 and L0(D_z/z)=0. The leading candidate coefficients are

```text
D_i=[partial^j a_ji-2W_3,i]z^2+...,
D_z/z=z^2[(-div W_3-2w_3)log z
                         +div c+Phi_2-3w_3]+... .     (SC6)
```

The fractional term cancels by I0(alpha)=4delta and the preceding row.
The logarithm in SC6 vanishes once e=0; it is also incompatible with a
homogeneous mass-zero leading resonant source of zero. The error fields
therefore have the mass-zero fast reflecting realization, not an unknown
boundary condition. Zero Cauchy errors force D=0, and give
W_3=d/2 and Phi_2=3w_3-div c=-3d/4-Cc, as in SC2.

Consequently, for common smooth compact causal tensor data and sources,
the scalar Friedrichs inverses with their FORCED terms and compatible
Cauchy data reproduce the full tensor reflecting realization. The scalar
errors have just been assigned their concrete no-slow domains. This
statement uses the already admitted causal uniqueness/common upper end;
it adds no data at the Poincare horizon. Taking a separate homogeneous
free scalar formula and discarding the fractional or logarithmic response
would not reproduce that inverse.

## 4. Actual initial traces and the exceptional corner lift

For the actual complete cap use rho=n^a n^b K_L,ab and tau=tr m.
Since F(m)|Sigma=0 and nabla_n F(m)|Sigma=2kappa n.K_L,
taking the Lorentzian divergence at the totally geodesic cut gives

```text
chi|Sigma=div F(m)|Sigma+(1/6)Box tau|Sigma
         =-2kappa rho+(2/3)tau|Sigma.                 (SC7)
```

The sign uses g(n,n)=-1. Thus chi does not inherit zero initial data
from F(m)=0. The homogeneous mass-four equation supplies Box tau=4tau;
using the sourced Euclidean scalar acceleration instead would change
this contact. At leading order rho=u0 z^3/(4kappa), so chi has the
initial term -u0 z^3/2. This mass-four scalar datum is in the scalar
form class, even though it precedes the free fast root Delta.

After removing one third of the full metric trace, the actual initial
radial coefficient is

```text
U|Sigma=u0 z^3+ubar z^Delta-Cc z^4+...,
ubar=(Delta^2/4-1/3)gamma,
Phi|Sigma=u0 z+ubar z^alpha-Cc z^2+...,
w_z|Sigma=(Delta/6)gamma z^(Delta-1)+... .             (SC8)
```

There is no u0 z^2 term in w_z at the cut: its effects enter the normal
Ward velocity and chi through SC7. Indeed delta ubar=Delta gamma/6
and delta alpha ubar=2gamma/3. The extra -u0 z^3/2 in chi is a genuine
corner datum, so SC2--SC3 cannot be applied uniformly through T=0 as
though their positive-time coefficients were fixed smooth functions.
Reflection makes the leading ordinary time derivative of U zero; the
nonzero mixed time derivatives from the earlier source-jet audit remain.

Phi's u0 z term is the only displayed initial scalar value outside the
ordinary mass-zero form energy: integral z^-1|partial_z(u0 z)|^2 dz
diverges logarithmically. Its fractional gamma term has alpha>1 and
is in that form domain. The displayed initial chi,w_z,W_i,Psi_i,A_ij
values and velocities have finite collar form/kinetic norms with the
actual finite tangential coefficient norms; this statement does not
supply their higher graph norms or the global evolution estimate.

An exact compatible subtraction is available without new boundary data.
Let ell be any explicitly retained tracefree tensor lift with these
exceptional initial value and velocity, and define

```text
t=ell+r, J_r=J-P_tf ell,
w_r=w-div ell, chi_r=chi-div div ell,
Phi_r=Phi-ell_U/z^2,
Psi_r=Psi-ell_V/z, A_r=A-ell_A.                       (SC9)
```

All VA2/VA5 source rows then use J_r and its divergences. The error
identities are unchanged exactly. This is the required affine extension;
subtracting Phi alone while leaving w,chi and their sources untouched
would not be the same construction.

There are two useful explicit choices. The elementary collar lift has
frame ell_U=u0(x)z^3 chi_z(z), ell_T=-ell_U, other entries zero,
constant in T near the slice, and its full P_tf ell is retained. This
removes the exceptional Phi initial value, but its induced forcing is
not asserted to have the desired strong weighted norm. A better lift
already available in the frozen work is

```text
q_ell=chi_z(z) z^3 u0(x) f_ref(T/z),
Phi_ell=chi_z(z) z u0(x) f_ref,U(T/z),                 (SC10)
```

with the SAME selected reflecting corner model and, if desired, its
zero-data integer and fractional repairs. Its initial U is u0 z^3 and
its first ordinary time jet is zero. It generates the correct leading
normal Ward root and SC7's -u0 z^3/2. For each fixed positive T its
radial scalar part is a forced z^alpha term (with the selected connection
coefficient), not a continued u0 z boundary drive. Its exact residual
and cutoff commutators, already computed in the frozen reviews, remain
in J_r. No new reflection coefficient or contact is fitted.

Other original c,gamma,a data, the higher u_yy velocity and B/stress
coefficients, and the earlier scalar-Hessian contact Z are not deleted
by SC10. The fully peeled remainder uses all of them as previously
specified. A lift may be changed only by simultaneously changing its
retained remainder/forcing; the resulting tensor and source stay fixed.

## 5. What this proves for the fully peeled remainder

The proved remainder has frame initial values and required ordinary
first jets in z^(4+eta) conormal spaces, after the actual full peeling.
Its initial rescalings Phi_r,Psi_r,A_r therefore have powers at least
2+eta,3+eta,4+eta respectively, with the appropriate derivative factors.
They have no independent mass-zero slow trace. Their induced vector and
chi data are obtained by the same tensor equations and contacts; they
must not be separately assigned zero values.

For the repaired inhomogeneous remainder the normalized tensor forcing
begins at z^3 times logs, or is taken in its proved stronger weighted
closure. Its frame source begins at z^5 times logs, so it does not
change the leading homogeneous-collar boundary dictionary SC2--SC6 on
the smooth core. The cascade sources still contain differentiated
forcing in weak spaces. This is the precise point where the parent's
cross-index Hardy/mapping estimates are required.

The correct weak extension is concrete: approximate the SAME tensor
Cauchy data and forcing on a common compatible core; derive ALL scalar
initial rows and source derivatives from each approximation; then pass
through the scalar Friedrichs cascade in the proposed continuous norms.
On that core the errors are zero by SC5--SC6 and scalar uniqueness.
Every derivative defining e and D is continuous into distributions, so
the zero errors persist in any such joint continuous limit. This proves
the boundary/constraint matching of a successful scalar-map extension;
it does not assume an additional positive tensor energy estimate.

In particular small positive flat H^sigma for the final rescaled tensor
values is not, by itself, a uniqueness theorem for the differentiated
error fields. For example, with v_A=A/sqrt(z), v_V=V/z^(3/2),
v_U=U/z^(5/2) and v_i=W_i/sqrt(z),

```text
D_i/sqrt(z)=partial^j v_A,ji+z partial_z v_V,i
             -(3/2)v_V,i-(z^2/2)partial_i v_U-v_i/z.   (SC11)
```

This can initially be only a negative-order distribution when sigma<1.
One must retain the common-core Friedrichs/transposition extension above
instead of claiming independent finite-energy uniqueness for SC11.
There is no extra physical boundary coefficient to choose once that
extension and the induced initial contacts are fixed. Existence of its
claimed weighted bounds and actual TD8 membership remain separate.

## 6. Parent receipt and verified scope

Read [the scalar cascade argument](holographic_bulk_scalar_cascade_argument_20261026.md),
all sections and displayed SC1--SC8, SHA256

```text
999a555fc996d6291d87b927b683f734deb46fa980c24f11e533d294a0a5d956
```

Accept its stated sufficient tail criterion and initial lower-end graph
norms; SC8 remains explicitly OPEN. No correction to this version is
needed. The weight calculation checks directly: splitting cosh(t) above
and below A=cosh(v)cosh(u) gives A^(7p/2-3) in both regions. The
remaining powers are sinh(v)^(p/2)cosh(v)^(p/2-2) and
cosh(u)^(p/2-3), integrable in the stated range 0<p<2. The conversion
dT dx dz=z^3 dV_g and |q|<=C_a sqrt(z)|v| gives exactly
K=W z^-5/2. Thus an actual cutoff extension in positive flat H^sigma
would be a sufficient value target, without claiming that extension.

I also expanded chi=z^2(-partial_T w_T+partial_x w_x+
partial_z w_z-w_z/z) and substituted the homogeneous a and U equations.
This reproduces every term and sign in the parent's SC6: the v_t,T/z
terms cancel, the v_x,x/z coefficient is -4, and the U coefficients
are 3/2,-9/2,4. For the unpeeled U=u0 z^3 it gives
chi=-u0 z^3/2, agreeing independently with this review's SC7.
For the fully peeled remainder, it gives the claimed orders
chi0=z^(4+eta) and chi1=z^(3+eta). The annular graph-norm scaling then
leaves positive margin eta-sigma at orders4+sigma and3+sigma.
These are lower-end initial statements with the stipulated finite
derivative norms and smooth upper cutoff, not arbitrary data membership.

The compatible Friedrichs boundary realization required in the parent's
proposed cascade is supplied here on the common core by SC2--SC6, and
on a successful continuous closure by section 5. This does not prove
the cross-index multiplication estimate or the forced scalar mapping.
In particular the strengthened repaired forcing is differentiated in
the chi row; it is not automatically covered by a homogeneous-data
graph estimate. The parent's explicit scope is therefore appropriate.

Inputs read: the frozen [VA cascade and contacts](holographic_bulk_retarded_value_action_review_20261026.md),
SHA256 cb5a54272aa66226e8fa4dbb0dcb98f4d9b5c48c2272858d4a98ce3a5163185c;
the [full tensor reflecting domain](holographic_bulk_reflecting_tensor_domain_review_20261025.md);
and the actual [initial radial domain](holographic_bulk_initial_radial_domain_review_20261026.md),
SHA256 f408eeff6ec42eaf83428c8e44d1f865b0e69fed5ce96eab42dad88d4cb31ddb.
The new domain sidecar's unfinished composite-source estimate is not
given a final cross-review receipt in this bounded action review.

## Exact checks and operational receipt

Small symbolic substitutions checked all fractional indicial constants,
the w_z and w_i leading coefficients, the integer cancellation in chi,
and both initial gamma identities. Every residual vanished. No numerical
source campaign, parent test rerun, new script, agent or other-file edit.
No new external theorem was imported.

AGENTS.md and both checkpoints were read. First live check at12:34:52
reported49%, and dedicated45-second monitor56885 was started and confirmed
live. Direct checks at12:36:20,12:38:50,12:41:58,12:43:58 and12:46:27
remained above35%, ending48%. Some composition intervals exceeded the
separate two-minute guard/inspection cadence despite valid45-second
monitor readings; this is not described as full cadence compliance.
The bounded action review is complete. Actual-cap mapping, TD8 and the
physical fold/entropy identification remain unproved.

Final guard at12:48:41 reported47%. The dedicated monitor was stopped
successfully; no reviewer process remains. Eleven equation labels are
unique, fences balanced, local links resolve, and the accepted parent
hash was verified unchanged.
