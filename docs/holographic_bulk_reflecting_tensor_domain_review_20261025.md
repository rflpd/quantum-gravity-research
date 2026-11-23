# Reflecting domain of the full harmonic tensor kernel

2026-10-25, interval 7. A provisional indicial core was saved early. Only this
new sidecar is written; the interval 6 resolvent review is frozen. The original
action, kappa, source, fixed leading boundary metric, and vacuum filling are
unchanged. This is a global reflecting-domain argument, not a repeat of the
local canonical-jump calculation.

**The inherited complete-H3 form domain selects explicit fast boundary
traces for all six harmonic components.** The full sum has a forced mixed
z log(z) term in coordinate components; imposing a stronger FG component
condition would change the problem. The scalar0 and scalar3 tails cancel
between sectors before this full expansion is read off.

**For compact interior sources, the continued full kernel can be identified
with the reflecting retarded/advanced pair in the causal, Laplace-transformable
continuation of that form domain.** The argument below uses the Euclidean
Fourier fibers at positive real Laplace frequency and therefore applies after
reflection, not only before a signal reaches the boundary. It does not use a
positive metric Gaussian measure or an unproved TT causal inverse.

There is a separate, concrete qualification for the previously admitted
charged chiral boundary modes: a stationary harmonic representative of a
nonzero chiral charge cannot have the upper-radial falloff of its regular
cutoff representative. Section 7 gives the exact mode obstruction. This
does not exclude a time-dependent gauge conversion, and does not authorize
quotienting charged boundary transformations. No physical cut or noncompact
original-source limit is inferred.

## 1. The domain being continued

The [specified inverse](holographic_bulk_inverse_argument_20261004.md) fixes
the leading boundary metric, regular Euclidean vacuum filling, and fastest
scalar/vector branches. The [boundary-condition audit](holographic_bulk_boundary_condition_audit_20261015.md)
expressly rejects replacing this with a Neumann stress condition. The
[radial Hilbert review](holographic_bulk_radial_hilbert_review_20261024.md)
uses complete-H3 H1 metric differences and proper H2 gauge vectors, defined
by closure of compact smooth fields. The [boundary-mode review](holographic_bulk_boundary_mode_modular_review_20261024.md),
section 3, admits smooth normalizable representatives with covariant mixed
components O(1); it does not impose strict FG component falloffs on all tests.

Use g=z^-2(dz^2+eta_ij dx^i dx^j), eta=diag(-1,1), and write
q_ab=z^2 h_ab. A positive component Sobolev norm on a finite time strip has
the same near-boundary weights as the original Euclidean norm:

```text
integral z^-3 (|q|^2+|z partial_z q|^2+|z partial_i q|^2) dz dt dx. (T1)
```

This norm is for regularity, not the indefinite gravitational inner product.
For Lorentzian evolution the kinetic radial measure is z^-1 dz on q; the
radial derivative and potential energy have weights z^-1 and z^-3. The fast
branches below belong to both the local form domain and this finite-energy
class. No full-time spacetime L2 requirement is imposed on propagating fields.

The original prepared response may have inhomogeneous lower powers forced
by its boundary-reaching source. This sidecar concerns the homogeneous
boundary collar of the kernel paired with compact interior tests. The affine
source-dependent extension remains the parent's separate task.

The [frozen resolvent review](holographic_bulk_harmonic_resolvent_review_20261025.md)
establishes equality of the full Euclidean sum with

```text
D_H^E=4kappa P_E^-1 S^-1,
P=-Box_tensor-2+2g tr,    S=I-g tr/2,    S^-1=I-g tr.      (T2)
```

The full tracefree block of P_E has form gap >=1, and its trace block is
-Box_E+4. Thus P_E>=1 on the complete bundle. It is this positive auxiliary
operator, not the indefinite covariance D_H^E, that supplies coercivity.

## 2. Exact full tensor equations and indicial traces

Let

```text
A_ij=q_ij-(eta_ij/2)T,    T=eta^ij q_ij,
V_i=q_zi,               U=q_zz,                 tau=T+U,
D=-z^2 partial_z^2+z partial_z-z^2 Box_boundary,
K_ij(V)=partial_i V_j+partial_j V_i-eta_ij partial^k V_k.
```

Direct Christoffel differentiation of P h=0 gives the following coupled
system, with no gauge condition F(h)=0 imposed:

```text
D A_ij+2z K_ij(V)=0,
(D+3)V_i-2z partial^j A_ji-z partial_i T+2z partial_i U=0,
(D+4)T+4z partial^i V_i=0,
(D+4)U-4z partial^i V_i=0,
(D+4)tau=0.                                            (T3)
```

All six component equations and their indicial matrix were derived in a
small standalone exact symbolic calculation. Tangential Fourier dependence
was retained when deriving (T3); it was not omitted when inferring resonances.

For q=z^s b, the indicial roots are

| Frame block | Multiplicity | Slow/fast roots |
| --- | --- | --- |
| A_ij, tangential tracefree | 2 | 0, 2 |
| V_i | 2 | -1, 3 |
| T and U | 2 | 1-sqrt(5), 1+sqrt(5) |

The determinant is s^2(s-2)^2(s+1)^2(s-3)^2(s^2-2s-4)^2. The two scalar
entries are diagonal at indicial order; they are not an indicial Jordan block.
In all blocks the sum of the roots is 2. In a scalar radial normalization
q=z f, their Bessel indices are respectively 1, 2, sqrt(5).

For homogeneous collar solutions, the inherited reflecting condition is
precisely the vanishing of the slow coefficients:

```text
Gamma_A^- = [z^0] A = 0,
Gamma_V^- = [z^-1] V = 0,
Gamma_T^- = [z^(1-sqrt(5))] T = 0,
Gamma_U^- = [z^(1-sqrt(5))] U = 0.                       (T4)
```

Brackets mean the Frobenius coefficient, with any forced descendants
subtracted when slow data are present. For the source-free fast domain they
are the corresponding scaled limits. Each slow root fails (T1), whereas
each fast root satisfies it. This is why fixing only the leading tangential
metric is insufficient: the other three types of slow trace are also fixed
by the inherited normalizable form domain. They are now explicit conditions,
not an unspecified request for boundary data.

For example h_zz=z^(-1-sqrt(5)), h_ij=h_zi=0, independent of t,x, is an
exact solution of P h=0. It leaves the leading tangential metric unchanged
but violates Gamma_U^-=0 and the original H1 domain. It is not an admissible
addition to the continued inverse.

## 3. The forced logarithm and the full fast expansion

Set Delta=1+sqrt(5). Let a_ij be boundary tracefree and put
d_i=partial^j a_ji, d=partial^i d_i. The general fast collar expansion has
six freely specified leading functions: the two components of a_ij, two
c_i, and scalars t,u. The leading terms forced by (T3) are

```text
A_ij=z^2 a_ij+O(z^4 log z),
V_i=z^3(c_i-(1/2)d_i log z)+higher powers,
U=z^Delta u+z^4[(1/2)d log z-partial^i c_i-(3/4)d]
                                                    +higher powers,
T=z^Delta t-z^4[(1/2)d log z-partial^i c_i-(3/4)d]
                                                    +higher powers,
tau=z^Delta(t+u)+O(z^(Delta+2)).                         (T5)
```

The omitted terms are the higher regular-singular powers and their forced
logarithms. In particular the scalar homogeneous branches drive V first at
z^(Delta+1); they do not alter the displayed z^3 coefficient. The first
tracefree correction is explicit if needed:

```text
A_ij=z^2 a_ij+z^4(a4L_ij log z+a4_ij)+higher powers,
a4L=-(1/8)K(d),
a4=-(3/4)a4L-(1/8)Box_boundary a+(1/4)K(c).              (T6)
```

For example (D+3)(z^3 b log z)=-4z^3 b at leading order, whereas the mixed
forcing is -2z^3 d. Hence b=-d/2. The radial equation then fixes the two
z^4 coefficients in (T5). These signs and factors were independently checked
by exact substitution.

In coordinate components the principal domain behavior is therefore

```text
h_ij=a_ij+(eta_ij/2)z^(sqrt(5)-1)t+O(z^2 log z),
h_zi=z(c_i-(1/2)partial^j a_ji log z)+higher powers,
h_zz=z^(sqrt(5)-1)u+O(z^2 log z).                        (T7)
```

The z log z mixed term is generically nonzero for unrestricted harmonic
sources. It is compatible with q=O(z^2) and the original geometric Sobolev
domain, but not with an imposed strict h_zi=O(z) bound without logarithms.
Charged conserved chiral a has d_i=0, so this particular logarithm vanishes
on that boundary sector. It must not be removed for general sources.

The leading Ward trace also checks the resonance: from (T3), or direct
calculation, F_i=partial^j A_ji-(1/2)partial_i U+V_i'-3V_i/z, and hence

```text
F_i=(1/2)z^2 partial^j a_ji+faster terms.                 (T8)
```

The logarithm cancels in F. Its radial component has the regular scalar
vector order z^sqrt(5) and the transverse order z^3. This agrees with the
FULL mass2 vector Ward inverse and is not a boundary condition F=0.

## 4. Why these are the falloffs of the full continued sum

The [scalar-cancellation supplement](holographic_bulk_harmonic_scalar_cancellation_20261025.md)
must be used with the projector retained. Let H denote Hessian,
S_s=H-g Box/3, a_v=mu+2, and M_a=delta d+a. The frozen review gives

```text
V_mu P_T=M_a^-1-a_v^-1 dG0 delta,
V_mu^2 P_T=M_a^-2-a_v^-2 dG0 delta.                      (T9)
```

At mu=2 the metric image of the last term is -(kappa/2)H G0 H^dagger.
Off the diagonal it cancels +(kappa/2)S_s G0 S_s^dagger, since Box G0=0
there. For C and W this cancellation is distributional because their scalar
mass0 kernels are homogeneous. In retarded inverses the associated diagonal
contacts are kept until the full inverse is assembled.

There is a second useful exact cancellation. The qualified corrected TT
kernel has scalar3 piece

```text
U_TT,3=(1/2)(H-g)_X(H-g)_Y G3
```

off the diagonal, as established in the original inverse review. Its image
4kappa U_TT,3 cancels -2kappa S_s G3 S_s^dagger because Box G3=3G3 away
from the diagonal. In particular the TT kernel's coordinate z tail in its
zz source slot is not the boundary trace of the full harmonic kernel.

The remaining pieces in a boundary collar are the corrected even TT branch,
the differentiated full Proca term with the projector already accounted for,
and scalar4 terms. Scalar4 has fast power z^Delta. The Proca regular modes
have covector tangential power z^sqrt(a_v) and radial power
z^(1+sqrt(a_v)); differentiating a_v at 4 produces their normalizable
logarithms. Tensor Lie derivatives then give mixed order z log z and radial
order z^2 log z, compatible with (T7). No negative indicial power is introduced.

For the even TT branch, the read-only closed generating function gives

```text
g_even(Z)=[(9/4)log(2Z)+21/8]/(pi Z^4)+O(Z^-6 log Z).
```

Although bounding its tensor coefficients separately gives a loose
O(log z) bound on tangential coordinate components, the leading logarithm
there cancels. The corrected invariant coefficients have

```text
G1_even=-3/(16pi Z^2)+O(Z^-4 log Z),
G4_even=+3/(16pi Z^2)+O(Z^-4 log Z),
G3_even=G4_even-g_even/2.                                (T10)
```

The first two coefficients were checked by exact differentiation of the
displayed large-Z series. The mixed and radial coefficients retain their
allowed higher-power logarithms. The TT piece alone has a different mixed
log coefficient because it is transverse but has a projector RHS. The
Proca derivative supplies the rest; the full homogeneous equations force
exactly (T5), with no independent logarithmic boundary datum.

These power statements must hold as boundary distributions after reflection.
The required upgrade is available for these specific functions: the closed
corrected TT coefficients have uniform large-circle expansions in powers of
1/Z and log(2Z), with the continued square root and reflected bank fixed.
This analytic control was established in the [metric-domain protocol](holographic_bulk_metric_domain_protocol_20261004.md)
and accepted in the [physical-action review](holographic_bulk_physical_action_review_20261004.md),
final analytic eligibility. The finite five-bitensor decomposition has only
finite derivatives and polynomial prefactors in the boundary scaling variable.

For each combined coefficient with leading Z^-p(log Z)^r, contour moments
of degree n<p-1 vanish; its large circle is O(R^(n+1-p)(log R)^r). Taylor
subtraction of a compact boundary test therefore gives the same radial power
as the analytic asymptotic expansion, with finitely many test seminorms and
allowed logarithms. Integer powers can give delta derivatives at that same
order, not an earlier slow branch. Scalar noninteger powers have the same
conclusion with their full reflected tails retained. Euler z derivatives
move to the test and preserve the power. Thus this argument controls the
fronts, rather than inferring the boundary domain from separated points.

For the vector mass derivative, the parameter-uniform Bessel estimates in
the frozen review give the corresponding differentiated bounds directly;
order derivatives introduce log(lambda z) but no lower power. Applied to
the full finite tensor sum, these facts give q and its geometric derivatives
O(z^2 times finite logarithms) on boundary test seminorms, hence no slow
trace in (T4). The full equation then sharpens the expansion to (T5)–(T7).
For smooth compact interior forcing the same argument can be differentiated
to any fixed finite tangential order. No new quadrature or old test replay
is used in this step.

## 5. Reflecting boundary form and upper-radial condition

In the frame q, the radial principal part is symmetric with weight z^-3:
z^-3 D_rad=-partial_z(z^-1 partial_z). For an orthonormal component basis,
the radial concomitant of P is therefore

```text
B_z(q1,q2)=z^-1[<q1,partial_z q2>-<partial_z q1,q2>].     (T11)
```

The Lorentzian tensor contraction or the factor S changes the finite fiber
pairing, not the power counting. A slow/fast pair in a block has boundary
coefficient 2nu[(Gamma1^-)^* Gamma2^+-(Gamma1^+)^* Gamma2^-], with
nu=1,2,sqrt(5), up to the chosen outward orientation. This identifies the
actual boundary traces that could admit an incoming boundary addition.
They are not fixed by an interior Cauchy jump.

For two fields satisfying (T5), |B_z| is bounded by z^2 times finite logarithms
and boundary test seminorms, and tends to zero. The logarithmic descendants
do not carry an independent flux datum. Thus (T4) is reflecting for the full
harmonic operator. It leaves a_ij and the other fast coefficients free; it
does not set the boundary stress or its charged chiral part to zero.

The scalar inverse-square limit-point criterion at nu>=1 is consistent with
these branches; see [Ishibashi–Wald, section 3 and Theorem 3.2](https://arxiv.org/pdf/hep-th/0402184).
That paper's physical perturbation reduction is not being imported as a
theorem for all six gauge-fixed components. The tensor argument here uses
the complete Euclidean form and the explicit system (T3).

At the upper end, first take a positive real Laplace frequency s and real
spatial momentum k. Put p=sqrt(s^2+k^2)>0. The radial equations have leading
solutions exp(+p z) and exp(-p z), multiplied by powers and finite matrix
polynomials. The original Euclidean form domain selects the decaying branch;
the growing branch is not a free horizon datum. The possible p=0 threshold
is avoided in this uniqueness argument because s>0. No zero-momentum
oscillator is added in taking the final boundary value.

In time domain, a compact interior source and causal support give
z<=z_max+(t-t_min) and the analogous lateral causal bound on each finite
time slab. The Poincare horizon is at infinite coordinate travel time.
Polynomially bounded kernels consequently have exponentially decaying
upper-radial Laplace transforms. This is the no-extra-horizon-data condition
used below; it is not a requirement to remove the usual vacuum spectral
waves at the upper limit.

## 6. Global Green identification by Laplace–Euclidean fibers

Define the causal form class explicitly: distributions supported to the
future of a finite initial slice, of at most exponential growth in time,
whose time-Laplace/spatial-Fourier transforms belong to the complete radial
H1 form domain for sufficiently large positive real s. Smooth compact-source
responses with the bounds above belong to it. Its boundary trace is (T4),
and its upper end is the decaying branch in section 5. The advanced class
uses the reversed time direction. No positivity of W_H is part of this
definition.

Let W be the constant Wick map on covariant tensor components: each time
index contributes i. For a causal solution with zero incoming data, Laplace
transformation replaces partial_t by s. Exact continuation then gives

```text
P_L(partial_t=s,partial_x=ik)
 =W P_E(partial_y=-i s,partial_x=ik) W^-1.                (T12)
```

The right operator is a Euclidean Fourier fiber with REAL momenta
(p_y,p_x)=(-s,k). The Wick map has unit-modulus component factors. All six
entries of (T12), including time-index connection terms, were checked by
direct symbolic Christoffel differentiation. Replacing this with a scalar
principal-symbol argument would not have been enough.

The complete-H3 form gap disintegrates under boundary Fourier transform:

```text
<b,P_E(-s,k)b>_radial >= ||b||_radial^2,
||b||_radial^2=integral z^-3 |b(z)|^2 dz.                 (T13)
```

This also follows by applying the same curvature identity to a radial test
times a boundary Fourier packet. The form domain is obtained by closure,
so (T11) has no retained endpoint term. In particular a homogeneous
Laplace-transformed harmonic field in this domain must vanish. Injectivity
of the Laplace transform proves uniqueness of the retarded solution in the
causal form class. This proof covers arbitrarily late finite times and
signals after reflection. It is not restricted to an interior domain of
dependence before the first reflected front.

It remains to identify the proposed analytic kernel with that class, rather
than merely assert existence of another Green function. The boundary estimates
of section 4 give the lower form domain; causal support and polynomial
growth give the upper domain. The growth is concrete here: the corrected TT
functions are finite algebraic/logarithmic expressions on the fixed banks,
the scalar functions have fixed power tails, and the parameter-differentiated
vector spectral sum has polynomial bounds after smoothing. Tensor transport
and finite derivatives only add polynomial factors. Compact smooth sources
therefore have Laplace transforms for s sufficiently large.

There is an equivalent direct matching identity. Smear the complete kernels
before deforming the time contour. Their holomorphy in the Euclidean right
half-time plane, polynomial bounds on its banks, and decay at large complex
time give

```text
Laplace_t Fourier_x[D_H^R](s,k;z,z')
 =W Fourier_(y,x)[D_H^E](-s,k;z,z') W^-1.                (T14)
```

This is an OPERATOR equality with the source indices raised so that the
kernel maps covariant sources to covariant fields. An all-lowered covariance
has the Wick pullback W on both tensor slots; source index raising and the
continued pairing convert that statement to the similarity in (T14).

For an odd time-index component the sign -s matters. For example Wick
continuation of partial_y contributes i, so i(i p_y)=-p_y=s, as required
by a retarded time derivative with vanishing initial value. All derivative
contacts in (T14) are those of the FULL inverse; they cannot be discarded
sector by sector before rotating the contour.

To see why reflection is included, deform the positive and negative
Euclidean-time halves to the two imaginary-time banks. Their difference is
i(W_H-W_H^op), and the Laplace weight supplies the convergence factor.
The contour includes the entire direct and reflected cuts. The uniform
large-circle expansions used in section 4 justify the outer arcs; compact
smearing and the canonical analytic prescription fix the small-front terms.
Stopping the contour at the first direct cut would not give (T14).

For the vector factor the full three-polarization family is essential in
this matching. Its mass-independent full rough-vector Cauchy delta makes
the Euclidean time-ordered continuation an inverse with the right source.
At Euclidean boundary momentum p>0 its regular Bessel transform has the
I/K radial resolvent, with the K end decaying at infinity. The full-vector
Euclidean coercivity and the scalar longitudinal subtraction then identify
it with V_mu on the same form domain. Uniform parameter bounds permit the
mass derivative through this identity. A two-Proca-polarization sum without
the projector correction would fail this matching.

The right side of (T14) is already the specified Euclidean inverse, including
the corrected TT coefficient and scalar cancellations. Thus the analytic
continuation belongs to the same domain and, by (T13), is the reflecting
Green pair of the full harmonic operator in this causal class. Its interior
RHS is 2kappa times the full symmetric delta, as fixed in interval 6.
No independent assertion that a symbolic TT causal kernel is complete is
used. The tracefree and trace sign of the covariance remain unchanged.

This establishes the global Poincare kernel statement for compact interior
tests and its declared causal-form extensions. It does not establish uniform
bounds for the actual noncompact prepared source or its complex ordered
products. Nor does it claim every Lorentzian field with fixed leading metric
belongs to this causal or form class; (T4) and the horizon condition are part
of the inherited realization.

## 7. A concrete stationary charged-mode limitation

The previously admitted [regular boundary representative](holographic_bulk_boundary_mode_completion_20261024.md)
is h_chi=R(chi_k zeta_f), with f=exp(ik(t+x)), k>0, and

```text
chi_k=exp(-kz)(1+kz+k^2 z^2/2),
zeta_f^t=f/2+z^2 f''/4,
zeta_f^x=f/2-z^2 f''/4,
zeta_f^z=z f'/2.                                        (T15)
```

It is a regular Einstein solution with a nonzero boundary charge, but it
does not satisfy F=0. The uncut h_FG=R zeta_f is harmonic and has
h_tt=h_tx=h_xx=-f'''/2, with all normal components zero. A packet in k with
smooth compact support away from zero still has this z-independent
coordinate tangential component. Its frame q is z^2 times that packet,
so its upper-radial norm diverges. The packet cannot be called a regular
horizon representative merely because its boundary behavior is correct.

The obstruction to a stationary proper harmonic repair can be calculated
exactly. For the same chiral Fourier dependence, write a transverse residual
covector b with b_-=b_t-b_x and b_+=b_t+b_x. All solutions of
A_v b=0, div b=0 at omega=-k have the form

```text
b_-=A z^2+B z^-2,
b_z=(i k/2)(A z^3-B z^-1),
b_+=-(k^2 A/6)z^4+D z^2-(k^2 B/2)+E z^-2.              (T16)
```

The equations and divergence were independently checked exactly. The
boundary conformal vector zeta_f corresponds to B=-1, A=D=E=0, with its
overall amplitude f suppressed. Proper fast additions have B=E=0.
Their tangential metric image contains only z^2 and z^4 powers, so cannot
cancel the nonzero constant tangential metric of h_FG at infinity. The
remaining proper longitudinal residual vectors are d[z^(1+sqrt(5))f];
their metric powers are fractional and likewise cannot cancel that constant.
The slow scalar branch is excluded by the original lower form domain.

Consequently no frequency-preserving proper harmonic correction turns this
stationary charged FG packet into the exponentially regular representative
(T15). This is an actual mode limitation, not a claim that the charge must
be removed. A time-dependent conversion is possible on an initial-value
domain, as described next. It must not be replaced by adding a fictitious
stationary harmonic oscillator to the compact-source kernel proof.

## 8. The time-dependent charged conversion on a finite initial slab

The stationary obstruction does not require removing the charged sector.
Fix the previously admitted core fhat in C_c^infinity of one momentum
half-line, with 0<k0<=|k|<=k1; real fields combine the conjugate packets.
Use exactly the old chi_k and source h_chi in (T15). Set S_chi=F(h_chi).
On t>=t0 solve the vector initial-boundary problem

```text
A v=-S_chi,       A=Box_vector-2=-A_v,
v|t0=0,          partial_t v|t0=0,
v=V_2^R[Theta(t-t0) S_chi],
h_H=h_chi+R v.                                          (T17)
```

The last line is a FORWARD initial-value construction. It does not claim
h_chi was harmonic before t0, and does not impose stationarity on v.
Its sign follows from F R=A=-A_v. On the open slab F(h_H)=0 and
E h_H=E h_chi=0, hence E_H h_H=0. The source in (T17) is the gauge-conversion
forcing, not a change of the original gravitational source or action.

This source reaches z=0. It is not covered just by the compact-source
homogeneous collar in section 6. Its actual behavior can be checked without
an estimate by analogy. Suppress exp(ik(t+x)) for a single k>0 and use
S_-=S_t-S_x, S_+=S_t+S_x. Direct calculation gives

```text
S_-=-k^3 z(1+kz) exp(-kz)/2,
S_+= k^5 z^3(kz-3) exp(-kz)/4,
S_z= i k^4 z^2(kz-1) exp(-kz)/4.                         (T18)
```

All three expressions were checked by exact substitution of chi_k. Thus
S_i=O(z), S_z=O(z^2), and delta S=O(z^3). Their orthonormal-frame orders
are O(z^2), O(z^3). On the band-packet core every fixed finite geometric
derivative has finite positive weighted L2 norm, since its lower integrand
is O(z) or better and its upper end is an exponential times a polynomial.
Time derivatives preserve these estimates. On bounded time intervals the
boundary x dependence is Schwartz, with controlled seminorms.

For clarity, this provides a WEAK/ENERGY forcing class. If u=z v_cov is
the vector frame variable, the source pairing has weight

```text
integral z^-3 <z S_chi,u> dz dx.
```

It is a bounded functional on the radial energy form because that form
controls the z^-3 weighted norm of u. After dividing the wave equation by
z^2, the forcing need not be in the kinetic L2 space. Indeed S_i/z^2=O(1/z)
is borderline there. Treating it as an arbitrary smooth compact-source
forcing would miss precisely this distinction.

Existence on every finite initial slab follows from the already normalized
rough-vector decomposition into the two Proca polarizations and the scalar
longitudinal sector. Their radial Friedrichs operators are the Bessel
operators with orders 2 and sqrt(5); the spatial Fourier band gives
A_nu+k^2>=k0^2. Use the positive sum of these sector energies as a regularity
norm, irrespective of the negative longitudinal symplectic weight. The
Proca constraint uses delta S; its just-stated O(z^3) estimate controls the
longitudinal forcing as well.

For a sector equation u_tt+K u=f, form-dual forcing continuously
differentiable in time suffices with zero data. Integration by parts in
the Duhamel formula gives

```text
u(t)=K^-1[f(t)-cos((t-t0)sqrt(K))f(t0)
              -integral_t0^t cos((t-r)sqrt(K)) f'(r) dr]. (T19)
```

Here K^-1 maps the form dual to the form domain, and its differentiated
sine expression maps the form dual to the kinetic Hilbert space. Thus
u is continuous in the energy form and u_t in the kinetic space. The
constraint reconstruction takes only the finite derivatives controlled
above; the full three-polarization reconstruction retains the equal-time
contact cancellation. The fixed band removes a zero-frequency ambiguity.

One may make the extension explicit by cutting S_chi off at small z,
large z, and large |x|, constructing the usual retarded solutions, and
taking their energy limit. The omitted lower weighted source norm is O(epsilon)
because integral_0^epsilon z dz=O(epsilon^2); geometric derivatives of a
scaled cutoff have the same order. Upper and lateral tails tend to zero
by the exponential and Schwartz estimates. The form-dual bounds and (T19)
make the solutions Cauchy on every finite slab. This is an affine forcing
extension of the same reflecting vector domain, not a new boundary source.
Uniqueness follows either from the sector IVPs or the vector version of
(T12)–(T13). Upper radial decay on finite slabs follows by finite propagation
and the already exponentially decaying forcing; no horizon datum is added.

At positive time separated from the initial corner, the inhomogeneous
vector expansion starts as follows for the same single k:

```text
v_t=-(k^3/12) z exp(ik(t+x))+higher powers,
v_x=+(k^3/12) z exp(ik(t+x))+higher powers,
v_z=+(i k^4/12) z^2 exp(ik(t+x))+higher powers.           (T20)
```

The coefficients follow from the mass2 indicial equations with (T18),
not from a homogeneous fast-vector boundary condition. In contravariant
components v^i=O(z^3), v^z=O(z^4), so the conformal vector and Weyl traces
vanish. These are the proper-gauge orders previously admitted in the
boundary-mode review. Its metric image has tangential components O(z),
and therefore leaves the charged coefficient a_ij unchanged. Its O(1)
mixed components cancel those of h_chi. There is no additional charged
asymptotic transformation. For the original smooth normalizable packet
tests the AdS boundary charge pairing with v vanishes by these powers.
An RT charge or current integral need not vanish and is retained.

There is an essential INITIAL-CORNER qualification. At t0 the exact initial
v and v_t are zero, whereas the subleading v_i/z coefficients in (T20) are
nonzero for t>t0. The solution consequently has a determined boundary layer
near z of order t-t0. Its second initial time derivative follows from the
wave equation and has v_tt,i=O(1/z) in covariant components. One must not
claim uniform C2 regularity of the compactified components at (t0,z=0), or
interchange these boundary and initial-time limits. The energy extension
above allows this layer; the proper LEADING boundary traces remain zero.
Uniform smooth compactified-corner data would require additional initial
compatibility and is not proved by (T17).

Nevertheless Rv|t0=0 because v and its first derivatives vanish there.
The first time derivative of its spatial ij components also vanishes;
only full normal metric first jets can involve v_tt. Thus the initial ADM
spatial metric gamma and extrinsic curvature K are unchanged. The altered
normal first jets supply exactly the initial harmonic functional required
by F(h_H)=0. This is a statement about one-sided initial jets or their weak
limits, not a claim that every metric first jet is preserved.

Therefore the charged packet core has a time-dependent, proper, reflecting
conversion on finite initial slabs, in the stated weak/energy class. This
resolves the stationary obstruction at that scope. A bounded map on the
entire completed physical boundary-mode Hilbert space, uniform control at
zero momentum, or a uniform smooth initial-boundary-corner theorem has not
been established here. None is inferred from the compact-kernel identity.

## 9. Disposition and verification

The explicit reflecting trace conditions are (T4), with fast logarithmic
descendants (T5). They agree with the original weak normalizable domain
and fixed leading metric; they do not introduce Neumann data or a stricter
FG condition. The full continued kernel is identified with the reflecting
Poincare Green pair in the causal form class of section 6, including reflected
signals. The proof uses the complete sum and its Euclidean fiber inverse.

The charged sector requires the distinction between a regular Einstein
representative, a stationary harmonic representative, and the forward
weak harmonic conversion. Equations (T16) and (T18)–(T20) make the obstruction
and the admissible conversion concrete. Further physical cut/edge matching
and original noncompact-source integration remain with the parent.

Only small exact symbolic calculations were used: the six full component
equations and indicial determinant, the resonance coefficients, two leading
corrected TT coefficients, the full Wick/Laplace operator identity, the
chiral residual-vector family, and the actual cutoff-mode forcing. All
listed residuals vanished exactly. Existing scripts were read only; no
old tests, numerical campaign, other file edits, or new agents were used.
The frozen interval 6 review was checked against SHA-256
`0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39`.
