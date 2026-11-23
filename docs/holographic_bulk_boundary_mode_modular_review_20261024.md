# Independent modular-transport review: explicit compensator and its domain

Completed 2026-10-25 after the user's explicit resume; the filename retains
the originating proposal date. Only this review is written. The interrupted
review had left no file or live calculation to resume. No agents, numerical
campaign, source-overlap calculation, or repeat of the completed free-mode
current work was performed.

**Disposition.** Accept the boundary-vector transformation, weight-two
metric transformation and nonlocal auxiliary-sigma term. The compensator
in the proposal can be computed explicitly; equation (M6) below gives all
three components for either sign of a nonzero Fourier momentum. On a
dense smooth packet core it is a boundary-trivial gauge vector with
controlled endpoints, but it is demonstrably nonzero at the RT surface.
Two qualifications are necessary: its extension to arbitrary finite-norm
states is not automatic, and the sign of the displayed RT integral must
specify which surface orientation is used. Neither issue licenses
discarding the source-volume term.

Inputs read:

- [Modular proposal](holographic_bulk_boundary_mode_modular_transport_20261024.md),
  especially lines 13–63 and 73–87; SHA256
  `95873a10a877297edb1611f12ec584c3dc9de664d288b2f6422d8a6004ba115c`.
- [Free-mode completion](holographic_bulk_boundary_mode_completion_20261024.md),
  lines 25–48, 83–147 and 149–174; SHA256
  `c2e203bcab0ac1189681f52af2f2c935fa460e576e4deab07fa7624bae2c28be`.
- [Canonical-current correction](holographic_bulk_boundary_mode_current_correction_20261024.md),
  lines 24–65; SHA256
  `d7d30140d9f252e616685212278e65e127650bdc755da0f6c913fafbafea4d13`.
- [Radial/contact review](holographic_bulk_radial_contact_review_20261024.md)
  and [fixed-vector sourced-current identity](holographic_bulk_gauge_source_review_20261004.md),
  especially the latter's lines 34–55 and 64–127.

## 1. Boundary transformation and normalization

Use `u=t+x`, `v=t-x`, `g=z^-2(dz^2-du dv)`, and interval radius `a>0`.
Primes on a boundary function denote differentiation in its null argument.
The full unit-rapidity Killing vector is

```text
k(u)=(a^2-u^2)/(2a),
K^u=(a^2-u^2-z^2)/(2a),
K^z=-z(u+v)/(2a),
K^v=(a^2-v^2-z^2)/(2a).                                    (M1)
```

This agrees with the `K=xi/(2pi)` convention in the
[earlier interval-transport note, lines 8–14](holographic_bulk_scalar_modular_transport_next_20261024.md).
If the calculation uses the physical modular vector `xi`, multiply the
infinitesimal transformations and compensator here by `2pi`. This is a
flow-parameter conversion, not a change to `kappa=8piG` or the EH current.

For active Lie differentiation, the boundary vector transforms as

```text
delta_K f = k f'-k' f,
(delta_K f)' = k f''-k'' f,
(delta_K f)''' = k f''''+2k' f'''       (k'''=0).              (M2)
```

Thus `h_uu=-f'''/2` has the claimed weight-two transformation. With the
already fixed `sigma=-f'/(2sqrt(kappa))`, the correct induced law is

```text
delta_K sigma = k sigma'+k'' f/(2sqrt(kappa))
              = k sigma'+(1/a) partial_u^(-1) sigma,         (M3)
```

provided the inverse derivative and integration constants are fixed on
the same domain. The sign in the proposal is correct. Since
`h_uu=sqrt(kappa) sigma''`, transforming sigma as a weight-zero scalar
alone would produce an extra `sqrt(kappa) k'' sigma'` in delta h. The
second derivative of the additional term in (M3) cancels it.

The completed current convention is retained:
`omega_P=delta_2 theta(h1)-delta_1 theta(h2)` with canonical coefficient
`1/(2kappa)` multiplying the literal antisymmetrized P tensor. Its
full-slice bilinear on an admissible chiral packet is

```text
Omega_P(f1,f2)=(1/(2kappa)) integral du f2 f1'''.
```

No new current calculation or normalization is needed. The boundary
generator `L=k partial_u-k'` preserves this form on decaying packets:
its formal adjoint is `L^dagger=-k partial_u-2k'`, and
`L^dagger partial_u^3+partial_u^3 L=0` for quadratic k. Integration by
parts is justified on the packet core specified below. Matching a
canonical norm alone would not select (M3); the physical boundary-vector
law and the weight-two metric coefficient select it.

For finite transport the sign convention should also be explicit. If
`phi_s` solves `d_s phi_s(u)=k(phi_s(u))`, the boundary pullback of the
vector is `f_s(u)=f(phi_s(u))/phi_s'(u)`. Its derivative at zero is
(M2). The bulk counterpart is `phi_s^* V`; a pushforward by the inverse
flow is equivalent. A pushforward by the same signed flow reverses the
infinitesimal bracket. This infinitesimal review does not prove finite
flow preserves every packet domain or gives a global Poincare-chart
realization across a Mobius pole.

## 2. Explicit mode compensator, including cutoff derivatives

The uncut chiral extension in null components `(u,z,v)` is

```text
zeta_f=(f, z f'/2, z^2 f''/2).
```

At fixed time let the radial multiplier be
`C(p,z)=chi0(|p|z)`, `chi0(s)=exp(-s)(1+s+s^2/2)`.
For the unit Fourier vector `f_p(u)=exp(i p u)`, `p!=0`, its complete
extension is

```text
V_p=C(p,z) exp(i p u) (1, i p z/2, -p^2 z^2/2).
```

Because k is quadratic, reconstruction of the transformed boundary vector
is an exact momentum-derivative operation:

```text
V_chi[k f_p'-k' f_p]
 = (i a p/2) V_p + (i p/(2a)) partial_p^2 V_p
                       -(i/a) partial_p V_p.               (M4)
```

The derivatives act on all of `V_p`: the exponential, PBH momentum
factors **and the cutoff**. This follows from `u f_p=-i partial_p f_p`
and `u^2 f_p=-partial_p^2 f_p`, with coefficients outside the displayed
derivatives. On a signed momentum half-line the cutoff derivatives are

```text
C_p=eta z chi0'(s),   C_pp=z^2 chi0''(s),
chi0'(s)=-s^2 exp(-s)/2,
chi0''(s)=(s^2/2-s)exp(-s),
E=|p|, eta=p/E, s=Ez.
```

For example, direct calculation of the u component of the difference
gives, even for a general differentiable multiplier C,

```text
exp(-ipu) v_K^u
 =[2pu C_p-ip C_pp-(u+v)z C_z+2i C_p]/(2a).                 (M5)
```

This explicitly exhibits the terms lost by treating the multiplier as
constant during the boundary-vector transformation.

For the actual profile all components simplify. Put `d=u-v=2x` and

```text
B_p=E^3 z^3 exp(ipu-Ez)/(8a).
```

Then the desired compensator is

```text
v_K[f_p]^u = B_p [-2(d+i eta z)],
v_K[f_p]^z = B_p z [s-2-i eta E d],
v_K[f_p]^v = B_p z [E^2 z d+2i eta(s^2-s+1)].               (M6)
```

The bracket used here is exactly
`[K,V]^a=K^b partial_b V^a-V^b partial_b K^a`.
The other chirality follows by interchanging u and v and the corresponding
vector components; the profile uses the magnitude of spatial momentum
in either case. Formula (M6) retains the original mode amplitude; a
normalized mode or packet supplies its own multiplicative coefficient.

There is an additional useful check. Setting the multiplier identically
to one, before differentiation, does **not** set the compensator to zero:

```text
v_K,uncut[f_p] = ip^3 z^4 exp(ipu)/(4a) partial_v
              = -z^4 f_p'''/(4a) partial_v.                 (M7)
```

Even the uncut FG representative is not invariant under this bulk
isometry without a gauge adjustment. Equation (M7) is only an algebra
control; it does not restore the raw FG mode's failed current/domain
identification.

Since K is Killing, Lie-derivative commutators now give the exact local
identity, without any new field equation assumption:

```text
Lie_K h_f = h_(k f'-k'f)+Lie_(v_K[f]) g.
```

This proves proposal (4) with an explicit vector on the stated core.
It does not compute its pairing with the actual prepared source.

## 3. Weak domain, zero modes, and a genuine extension obstruction

A sufficient dense core is `fhat in C_c^infinity(R minus {0})`; a real
vector uses the usual conjugate relation between the two half-lines.
On one half-line this also gives a dense core in the normalized free-mode
Hilbert space. Derivatives and multiplication by a polynomial in u
preserve this spectral core for the *infinitesimal* generator. No boundary
term at zero momentum is used in deriving (M4).

For these packets the mode expressions and their finite derivatives are
smooth at every `z>0`. On bounded time intervals they have rapid spatial
decay and exponential upper-radial decay, since their momenta are bounded
away from zero. Their near-boundary behavior, in the required spatial
Sobolev and supremum norms, is

```text
v_K^u=O(z^3),  v_K^v=O(z^4),  v_K^z=O(z^4),
v_K^t,v_K^x=O(z^3),
lim_(z->0) v_K^i=0,     lim_(z->0) v_K^z/z=0.              (M8)
```

Consequently there is no boundary conformal vector or Weyl parameter.
In a positive component norm in an AdS orthonormal frame, the vector is
`O(z^2)` or faster. Geometric derivatives preserve sufficient powers.
Its fixed-time slice H2 norm is finite: the leading squared density near
zero is `O(z^2) dz dx` with the induced `z^-2` measure. On any bounded
time strip the analogous spacetime density is `O(z) dz dt dx`. The same
upper exponential and spatial packet estimates control infinity. These
are sufficient proper-gauge endpoint estimates on this packet domain,
not a claim of full-time spacetime L2 for a propagating packet.

The Lie derivative has rescaled components
`H_ij=O(z^3)`, `H_zz=O(z^3)`, `H_zi=O(z^2)`. Thus the vector preserves
the leading boundary metric and normalizable tangential coefficient.
It is not in FG gauge, and its normal components must be retained.
These estimates do not assert every stricter coordinate version of
Brown-Henneaux falloffs: for example the covariant mixed component can
be `O(1)`. For the already admitted smooth normalizable metric tests,
whose orthonormal components and geometric derivatives are `O(z^2)`,
the asymptotic EH charge pairing with this vector vanishes. The charge
integrand has at least the schematic order `z^2 z^2/z=O(z^3)`.
For rougher metric tests, a trace/endpoint theorem would still be needed.
Matching leading boundary data alone was not such a theorem.

At p=0 the profile satisfies
`C=1-|p|^3 z^3/6+O(p^4 z^4)` and is C2 in momentum. The derivatives
through order two used above introduce no profile delta function at
zero. This does **not** make the inverse derivative in (M3) defined on
arbitrary states. In particular, the vacuum-isometry kernel
`f in span{1,u,u^2}` must be fixed or quotiented consistently. It is
preserved by (M2), has `f'''=0`, and is not an independent oscillator.
Adding a constant to f changes delta sigma by a constant even though
sigma itself was unchanged; the ambiguity is an isometry-sector
ambiguity, not permission to change the nonzero-frequency formula.

There is a concrete obstruction to promoting the packet result to all
finite-norm states without a generator domain. With
`f(u)=integral dp exp(ipu) F(p)/(2pi)`, the boundary generator is

```text
delta_K F = i[a p F/2 + p F''/(2a)+2F'/a].
```

On `p>0` a normalized amplitude b obeys `F=const*p^(-3/2)b`.
Equivalently the auxiliary scalar amplitude is proportional to
`p^(-1/2)b`. The induced normalized generator is

```text
delta_K b = i/(2a) [p b''+b'+(a^2 p-9/(4p))b].             (M9)
```

A smooth b which is nonzero and constant near zero, with a smooth upper
cutoff, is in `L2(dp)` but has `delta_K b~ -9i b(0)/(8a p)`, which is
not in L2. Thus finite free-mode norm alone is insufficient. This is a
domain obstruction, not a failure of an unbounded modular generator to
exist. The dense core above avoids it. A self-adjoint realization,
finite-flow domain and extension appropriate to the actual source are
not proved here. The finite interior point kernel of the free metric
does not settle any of those questions.

## 4. RT surface and the signed sourced-current obligation

At the RT midpoint `t=x=0`, `z=a`, write `s=Ea>0`. Equation (M6) gives

```text
v_K^x = -i eta s^3 exp(-s)(s^2-s+2)/8.                     (M10)
```

This is nonzero for every nonzero unit Fourier mode, because
`s^2-s+2=(s-1/2)^2+7/4`. Although the Killing vector itself vanishes on
the bifurcation curve, its bracket with the radial extension need not
vanish there. This is an explicit counterexample to dropping the
compensator at RT. It is not a claim that its charge with every metric
test, or with the actual two prepared legs, is necessarily nonzero.

Keep the existing action normalization and fixed-vector charge convention:

```text
E^(1)[h]=kappa tau,
chi_v(h)=delta_h Q_v-i_v theta(h),
M_v[h]=v_b tau^(ab) epsilon_a,
Omega_P,R(h,Lie_v g)
 = -integral_(boundary R, induced) chi_v(h)-integral_R M_v[h]. (M11)
```

This is exactly the [sourced identity, lines 90–127](holographic_bulk_gauge_source_review_20261004.md),
not a new factor convention. The proposal's `-integral_RT chi_v` is
correct **if RT denotes its induced boundary orientation**. If RT instead
uses the separately positive cross-section convention with
`boundary R=B-X`, then, after the outer boundary term vanishes,

```text
Omega_P,R(h,Lie_v g)=+integral_X chi_v(h)-integral_R M_v[h].   (M12)
```

In that convention a minus in front of the positive X integral is wrong.
The proposal leaves this orientation label implicit; it must be supplied
before implementing the charge. Reversing the ordered current reverses
both the charge and source-volume terms. The source term already carries
its invariant form orientation; no extra timelike-normal sign is added.

The vector in (M6) is constructed from the background generator and
mode/packet label and is held fixed in `delta_h Q_v`. If the eventual
construction instead varies v with the metric, the previously prescribed
`Q_(delta_h v)` subtraction is required to recover that fixed-vector
charge. A finite box must retain its other faces before endpoint limits.

For the actual sourced problem, boundary-trivial v does not imply that
the *gravitational* current pairing is a null direction: the volume
term in (M11) remains. On a subregion the RT charge remains as well.
The original geodesic source, its metric variation and its heat/cap
transport must accompany the gauge conversion. This review neither
computes the parent's half-cap overlap nor substitutes a free-mode
normalization or a stress discontinuity for that calculation.

## 5. Bounded checks and disposition

Exact in-memory SymPy calculations returned zero residual for (M2),
the sigma variation, the normalized generator (M9), and all three
components of (M6) for each momentum sign. They also checked the
midpoint expression (M10). The direct bracket was computed using all
three components of (M1); reconstruction used the momentum derivatives
in (M4), including the profile. The calculation was terminal. No field
grid, numerical source integral, metric-current replay or data artifact
was created.

For reproducibility, the central mode check is:

```python
import sympy as s
u, v, z, p, a = s.symbols('u v z p a', positive=True)
coords = (u, z, v)
K = s.Matrix([(a*a-u*u-z*z)/(2*a), -z*(u+v)/(2*a),
              (a*a-v*v-z*z)/(2*a)])
for eta in (-1, 1):
    phase = s.exp(s.I*eta*p*u)
    C = s.exp(-p*z)*(1+p*z+p*p*z*z/2)
    V = phase*C*s.Matrix([1, s.I*eta*p*z/2, -p*p*z*z/2])
    bracket = s.Matrix([
        sum(K[j]*s.diff(V[i], coords[j])
            - V[j]*s.diff(K[i], coords[j]) for j in range(3))
        for i in range(3)])
    rebuilt = (s.I*eta*p*a*V/2
               + s.I*eta*p*s.diff(V, p, 2)/(2*a)
               - s.I*eta*s.diff(V, p)/a)
    B = phase*s.exp(-p*z)*p**3*z**3/(8*a)
    expected = B*s.Matrix([
        -2*(u-v+s.I*eta*z),
        z*(p*z-2-s.I*eta*p*(u-v)),
        z*(p*p*z*(u-v)+2*s.I*eta*((p*z)**2-p*z+1))])
    assert s.simplify(bracket-rebuilt-expected) == s.zeros(3, 1)
```

The concrete advance is the explicit compensator, a qualified weak domain,
an actual RT nonvanishing witness, and the identification of the missing
zero-momentum generator-domain requirement. The boundary transformations
are accepted; an unrestricted claim of proper gauge or finite-flow
control on every finite-norm state is not. The RT orientation is
conditional as specified above. The actual source-contracted modular
remainder, the full physical contour and the entropy ledger remain open.

## 6. Supplement: the actual-source coefficients are in the generator core closure

2026-10-25, bounded requested supplement. This section is appended; the
accepted review above is unchanged. The new input is
[Carson's half-cap source review, section 6, lines 349–414](holographic_bulk_halfcap_source_review_20261024.md),
SHA256 `9a64eb13c3d195e74473ba6ba5cd0bc92cda99d981f8e06869e35a3b763eae23`.
Its complete metric coefficients have the stated endpoint bounds, but
those zeroth-order bounds alone do not prove generator-domain membership.
The following weighted-source argument supplies the two derivatives.

**Result:** for the original fixed-regulator source, on each correct bank
and each chirality, the complete normalized coefficient I belongs to the
graph closure of the generator on `C_c^infinity(0,infinity)`. The proof
uses the complete metric overlap, not separate infrared derivatives of
the vector terms J and C. It permits logarithmic small-energy terms and
does not assume an analytic Taylor expansion at zero.

### 6.1 Exact coefficient integral and the required weighted source bounds

Fix one bank and chirality. Let `q=sign(y)` on that bank and
`beta=q eta=+-1`. Write each metric coefficient from the completion as
`m_ab(Ez)=P_ab(Ez) exp(-Ez)`, where each P is a fixed polynomial of degree
at most two, including its tensor-continuation phase. Then

```text
I(E)=E^(3/2) F(E),
F(E)=sqrt(kappa/2)/2 sum_ab integral_bank dz dy dx z K_ab(z,y,x)
       P_ab(Ez) exp[-E(z+|y|)+i beta E x],   E>0.            (S1)
```

The sum contains both mixed-index copies. K is the same complete
`Kbulk-Pprep`; it is held fixed when differentiating E. No source,
reference, regulator, bank, or external-leg pairing is changed.

Put `X=(y,x)` and define weighted slice norms

```text
B_n,j(z)=sum_ab integral_R2 dX (1+|X|)^j
                                      |partial_x^n K_ab(z,X)|.
```

The sufficient bounds needed here, for `n=0,3` and `j=0,1,2`, are

```text
B_n,j(z)=O(1) near z=0,
B_n,j(z)<=C_n,j z^(j-3-n) for z>=max(2R,1).                 (S2)
```

These weighted extensions can be derived for the actual source; they
are not an assumption of Gaussian tails for the propagated bulk field.
The original heat/cap function and its required derivatives have finite
polynomial moments, uniformly on the compact center set. The compact
radial profile has integrable w' and retains its lower endpoint. Its
exact bulk-to-prepared-leg kernel is

```text
psi_b(z,X)=N/(4pi) integral_0^R dr [-w'(r)] integral dY f_b(Y)
  [(|X-Y|^2+(z-r)^2)^(-1/2)
                  -(|X-Y|^2+(z+r)^2)^(-1/2)].               (S3)
```

This is the Dirichlet formula underlying the
[domain review, lines 44–90](holographic_bulk_finite_regulator_tt_domain_review_20261015.md)
and [radial Hilbert estimates, lines 98–193](holographic_bulk_radial_hilbert_review_20261024.md).
It does not subtract a scalar covariance contact or omit preparation.

For the lower endpoint, the Fourier multiplier of `partial_z` of the
Dirichlet Green function is a sum of two signed Poisson semigroups,
with coefficients of absolute value 1/2. In position space
`P_s(X)=s/[2pi(s^2+|X|^2)^(3/2)]`, with P_0 interpreted as the identity.
Here `||P_s||_1=1` and `|| |X| P_s||_2` is bounded independently of
`s>0`. Consequently

```text
|| |X|(P_s*f)||_2
 <= || |X|f||_2 + C ||f||_1.
```

Together with the unweighted contraction bound, this proves uniform
L2 and once-weighted L2 bounds for `partial_z psi_b` and the required
spatial derivatives. Integrating from `psi_b(0)=0` gives the corresponding
`O(z)` bounds for psi_b. It follows that `L_b=sqrt(z)psi_b` and its first
derivatives have the existing endpoint powers also in the weighted
norms. Cauchy–Schwarz on the two scalar legs gives weighted L1 stress
bounds through j=2. Distributing three x derivatives changes no lower
radial power. Preparation products have an explicit f_b or derivative
factor and finite radial moment integrals; weighted Cauchy–Schwarz gives
the same O(1) total-source bound. This proves the first part of (S2),
with the sharper old component powers still available.

For `z>=2R`, the difference in (S3) is bounded by
`C z r/(z^2+|X-Y|^2)^(3/2)`. Differentiating the exterior kernel gives,
for the finite derivative orders needed here,

```text
|| (1+|X|)^(j/2) partial^l L_b(z)||_2
                 <= C_j,l z^((j-1)/2-l),   j=0,1,2.        (S4)
```

For example the weighted squared kernel integral at infinity converges
because j<4; scaling X by z gives the displayed powers. Weighted Young
bounds transfer the finite moments of f_b, and j=1 can also be obtained
between j=0 and j=2 by Cauchy–Schwarz. Each covariant stress term contains
two first derivatives of L, or `z^-2 L^2`. Leibniz' rule and two weighted
L2 factors therefore give `z^(j-3-n)`. Preparation vanishes above R.
This proves the second part of (S2). The finite intermediate interval
is controlled by the same fixed source and kernel bounds.

### 6.2 Small energy: differentiated overlaps and possible logarithms

For E in any compact subset of `(0,infinity)`, differentiate (S1) under
the integral. Through two derivatives the extra factors are combinations
of z and `z+|y|-i beta x`, of total degree at most two. The polynomials
P and their derivatives multiplied by `exp(-Ez)` are bounded by a
constant times `exp(-Ez/2)`. Equation (S2) thus supplies an integrable
majorant for both derivatives, including the undamped spatial x tails.

At small E the same estimate gives

```text
|F^(j)(E)| <= C_j [1+integral_1^infinity dz
                                  exp(-Ez/2) z^(j-2)],
F(E)=O(1),
F'(E)=O(1+|log E|),
F''(E)=O(E^-1),                         0<E<=1.             (S5)
```

The finite limit F0 is obtained by dominated convergence in (S1),
replacing the mode factor by P_ab(0). Integrating the bound on F' yields

```text
F(E)=F0+O(E(1+|log E|)),
I(E)=F0 E^(3/2)+O(E^(5/2)(1+|log E|)),
I'(E)=(3/2)F0 E^(1/2)+O(E^(3/2)(1+|log E|)),
I''(E)=(3/4)F0 E^(-1/2)+O(E^(1/2)(1+|log E|)).             (S6)
```

The absolute first source moment in (S1) can have a logarithmic radial
tail, and the second can grow linearly with the radial cutoff. They need
not exist at E=0 without damping. Thus `F0+c E log E+...`, and hence an
`E^(5/2) log E` contribution to I, are allowed by these estimates. No
claim is made that c is nonzero for the actual tensor contraction; Ward
or angular cancellations can improve the behavior. No such cancellation
is needed for the domain conclusion below.

### 6.3 Large energy: retain radial damping after spatial integration by parts

The original three x derivatives already suffice; no additional source
derivative order is needed. Integrating (S1) by parts three times in x
gives

```text
I(E)=c_beta E^(-3/2) F3(E),
F3(E)=sum_ab integral_bank dz dX z partial_x^3 K_ab
                     P_ab(Ez) exp[-E(z+|y|)+i beta E x],
c_beta=sqrt(kappa/2)/2 * [-1/(i beta)]^3.                   (S7)
```

For `j=0,1,2`, differentiation of F3 requires exactly the weighted bounds
`B_3,j` in (S2). The combinations
`sum_(r=0)^j z^r B_3,j-r(z)` are bounded for all z: near zero this follows
from (S2), and at infinity their largest power is `z^(j-6)`.
Retaining the radial exponential therefore gives

```text
|F3^(j)(E)| <= C integral_0^infinity z exp(-Ez/2) dz
             =4C/E^2,          j=0,1,2,
I(E), I'(E), I''(E)=O(E^(-7/2)),                    E>=1.    (S8)
```

The common bound is deliberately not asserted to be sharp for each
derivative. It is stronger than the original undifferentiated UV bound
because that bound discarded this radial damping. No favorable estimate
for the separate Ward boundary terms J or C was substituted here.

### 6.4 The actual coefficients lie in the minimal graph closure

On a normalized energy coefficient, use the differential expression

```text
G I = i/(2a)[E I''+I'+(a^2 E-9/(4E))I].
```

Bank conjugation or use of the dual coefficient can reverse its overall
sign; this does not change the following domain estimates. Substituting
`I=E^(3/2) F` gives the exact cancellation

```text
G I = i/(2a) E^(3/2)[4F'+E F''+a^2 E F].                  (S9)
```

The leading `F0 E^(3/2)` is the regular indicial behavior. It does not
produce the dangerous inverse-energy term exhibited for a generic
finite-norm coefficient in section 3. Equations (S5) and (S8) give

```text
G I=O(E^(3/2)(1+|log E|)) at zero,
G I=O(E^(-5/2)) at infinity,
I in L2(dE),              G I in L2(dE).                   (S10)
```

This also establishes membership in the **core closure**, rather than
only formal membership in a maximal differential domain. Take smooth
cutoffs which vanish below epsilon and above 2R, equal one between
2epsilon and R, with the usual scaled derivative bounds. The exact
cutoff commutator is

```text
G(theta I)-theta G I
 = i/(2a)[E theta'' I+2E theta' I'+theta' I].                (S11)
```

On the lower transition its L2 norm is O(epsilon), using
`I=O(E^(3/2))`, `I'=O(E^(1/2))`. On the upper transition it is O(R^-3),
using (S8). Both vanish. The removed tails of I and G I vanish by (S10).
Finally the compactly supported C2 coefficient can be mollified away
from zero in H2; the smooth coefficients of G there preserve graph-norm
convergence. This constructs a sequence in `C_c^infinity(0,infinity)`
converging to I and G I. The same proof applies separately to the other
chirality and bank. Compact source-center sets and finite center measures
preserve all estimates through their fixed-regulator bounds.

The exact cancellation (S9), commutator (S11), and a logarithmic adverse
control were checked symbolically in memory. For the latter,
`[E d_E^2+d_E-9/(4E)] E^(5/2) log E
 = E^(3/2)(4 log E+5)`. A preliminary hand prediction of 6 rather than 4
for the logarithmic coefficient failed the assertion and was corrected;
the integral, generator and derivative formulas were unchanged. The
corrected symbolic checks all passed. No data or script artifact was
created, and no free-mode/current computation was repeated.

This closes the requested coefficient-domain question for the complete
actual-source Poincare-bank overlap at fixed regulators. It does not
prove continuity of every RT/source-current trace in that graph norm,
interchange independently divergent J and C limits, construct the full
physical contour, or evaluate the selected E/L residual. Those remain
separate from the now-qualified modular derivative of this coefficient.

Input-integrity note: during this supplement Carson appended sections
8–10 to the half-cap review. Its originally reviewed 20,632-byte prefix
and section 6 were verified unchanged. The extended file was read at
SHA256 `93c2721981788121181630a914d6beae926b3155319c5c2dab147d3afe3c534b`;
those additional bank/implementation results do not replace or alter the
complete-metric integral and weighted-source proof above. The accepted
16,154-byte prefix of this modular review was likewise verified unchanged.
