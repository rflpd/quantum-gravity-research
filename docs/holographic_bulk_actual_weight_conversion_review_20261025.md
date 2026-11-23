# Actual-weight charged harmonic conversion

2026-10-25, interval 8. The provisional core was saved before the estimates.
Only this new sidecar is written. The interval 6 and 7 reviews are frozen;
the action, kappa=8piG, source, and boundary representative are unchanged.

The question is whether the forward, zero-data gauge conversion in
[the reflecting-domain review](holographic_bulk_reflecting_tensor_domain_review_20261025.md),
T17--T20, extends from spectral bands to the **complete actual-source
coefficients** I and G I. It is not a claim that a minimal sourced solution
is a freely chosen charged state, nor a physical-cut identification.

**Result.** Both actual coefficients admit the forward conversion on
every finite initial slab in the explicitly defined modal/weak class
below. The full three-polarization estimate is uniform at E=0 and at
infinity. The limit is proper at AdS in boundary distributions and has
zero initial ADM change. No full metric Hilbert-map or positive-time RT
trace theorem follows from this result.

## 1. Fixed inputs and normalization

The [free representative](holographic_bulk_boundary_mode_completion_20261024.md)
uses d k/(2 pi), E=|k|, and the scalar mode exp(-i E t+i k x)/sqrt(2E).
Its boundary conformal vector has coefficient

```text
f_E=-i sqrt(2 kappa) E^(-3/2) exp(-i E t+i k x),
h_chi,E=sqrt(kappa/2) E^(3/2) m(Ez,sign(k)) exp(-i E t+i k x).
```

The relative phase is fixed by the original convention; estimates below
retain the normalization magnitude sqrt(2 kappa), not a unit-f Fourier
mode. The full metric includes the cutoff derivatives and normal components.

Section 6 of the [modular-domain review](holographic_bulk_boundary_mode_modular_review_20261024.md)
establishes, at fixed original regulators and on each bank/chirality,

```text
I(E)=O(E^(3/2)),            G I(E)=O(E^(3/2)(1+|log E|)), E<=1,
I(E)=O(E^(-7/2)),           G I(E)=O(E^(-5/2)),           E>=1.
```

These are bounds for the complete overlap. Separate Ward terms are not
substituted for it. The logarithm is retained in every infrared estimate.

## 2. Questions to settle in this review

An estimate using a fixed lower gap k0 is insufficient. The endpoint
analysis must control the full vector reconstruction, including its
longitudinal sector and equal-time contacts, rather than extrapolate a
single Proca polarization. The intended topology is finite-slab weak
forcing and energy, with explicit boundary and initial traces. Continuity
of an RT current involving additional derivatives requires a separate
trace estimate; it is not implied by the coefficient's L2 norm.

The dimensionless radial variable r=Ez keeps the actual source profile
fixed. Its normalized covector forcing has the form
sqrt(2 kappa) E^(1/2) times a fixed exponential-polynomial vector in r.
Consequently its positive frame L2(z^-3 dz) squared norm scales as kappa E.
This observation alone is not yet a uniform evolution estimate: the
conversion must also be controlled for dimensionless times E T and for
radial spectral threshold zero. Those are the independent checks below.

## 3. Actual forcing, including its normalization

For the calculation use the unit boundary vector exp(i E(t+x)), as in
T18, and put r=Ez. Write its forcing as E^2 p(r) exp(i E(t+x)). The three
covector components, in order (t,x,z), are

```text
p_-=-(r+r^2) exp(-r)/2,
p_+=r^3(r-3) exp(-r)/4,
p_t=(p_++p_-)/2,       p_x=(p_+-p_-)/2,
p_z=i r^2(r-1) exp(-r)/4.                              (W1)
```

The normalized negative-frequency branch multiplies this table by
+i sqrt(2 kappa) E^(-3/2); conjugation and x reflection give the other
frequency/chirality conventions. In particular the normalized forcing
has magnitude sqrt(2 kappa) E^(1/2) p(r). All subsequent estimates use
absolute values and work separately on every bank and chirality. Neither
I nor G I is assumed real, positive, or related to another bank by an
unproved identification. A real Lorentzian packet requires the usual
conjugate partners; a single complex bank coefficient defines a complex
linear solution.

Define the positive source norm and two actual-coefficient moments by

```text
||S||_F^2 = integral dx integral_0^infinity dz/z sum_a |S_a|^2,
M_j(b) = integral_0^infinity dE/(2pi) E^j |b(E)|^2.

integral_0^infinity dr/r sum_a |p_a(r)|^2 = 141/512,
||S[b](t)||_F^2 = (141 kappa/256) M_1(b),
||partial_t S[b](t)||_F^2
   =||partial_x S[b](t)||_F^2=(141 kappa/256) M_3(b).      (W2)
```

These equalities are for one chirality with the stated Fourier measure;
finite sums obey the corresponding triangle bound. F is precisely the
positive frame L2(z^-3 dz dx) norm, not an ordinary flat wave-forcing norm.
The source pairing is integral dz dx S_a eta^ab v_b/z. The leading
S_i/z^2=O(1/z) in the divided wave equation is not kinetic L2. No assertion
that the switched source belongs to that stronger class is made.

As a further constraint check, for the unit profile

```text
div S = E exp(i E(t+x)) d(r),
d(r)=i r^3(1+5r-r^2) exp(-r)/4.                         (W3)
```

After normalized-mode multiplication this scales as E^(-1/2) d(Ez),
and is O(E^(5/2) z^3) at fixed z as E goes to zero. Treating only its
prefactor E^(-1/2), without the radial profile or the scalar reconstruction,
would give a misleading infrared inference.

Both M_1 and M_3 are finite for b=I and b=G I. Their integrands are

| Weight | I, E down to 0 | G I, E down to 0 | I, E to infinity | G I, E to infinity |
| --- | --- | --- | --- | --- |
| E | O(E^4) | O(E^4(1+|log E|)^2) | O(E^-6) | O(E^-4) |
| E^3 | O(E^6) | O(E^6(1+|log E|)^2) | O(E^-4) | O(E^-2) |

Thus S[b] is C1 in time with values in F on a finite slab. This is an
actual-source statement; it is stronger than b in L2, and does not assert
the same regularity for arbitrary free-sector coefficients.

## 4. Full vector reconstruction: an explicit bound instead of a gap argument

The scalar multiplier suggested by the parent is valid: for a nonnegative
K, B_t(K)=(1-cos(t sqrt(K)))/K has B_t(0)=t^2/2, and
||(1+K)B_t(K)||<=C(1+t^2). Rewriting T19 with this multiplier avoids a
spurious K^-1 infrared singularity. Applying this scalar observation to
the complete rough vector would still require a bounded reconstruction.
We instead evaluate the actual forcing's three mode overlaps. This also
keeps the longitudinal contact explicitly.

Set ell=lambda/E, Omega=sqrt(1+ell^2), rho=sqrt(5). The already normalized
rough-vector modes from the frozen review, at spatial momentum +E and
frequency sigma E Omega, sigma=+-1, have the following dimensionless
radial covectors:

```text
b_1,sigma=(J_2/ell, -sigma Omega J_2/ell, 0),
b_2,sigma=(r sigma Omega partial_r J_2/ell,
           -r partial_r J_2/ell, -i r ell J_2),
b_L,sigma=(-i sigma Omega r J_rho, i r J_rho,
                                      partial_r(r J_rho)),
J_nu=J_nu(ell r),        g_j=(1,4,-4).                   (W4)
```

Here g_j are the signed Gram weights; their absolute values below define
an auxiliary regularity norm, not a positive full-vector action. Define
q_j,sigma=integral dr/r conjugate(b_j,sigma)^a p_a, with eta used to
raise the contracted index. Integration by parts, retaining every
component of (W1), gives

```text
q_1,sigma = -ell^-1 integral dr J_2 (p_t+sigma Omega p_x)/r,
q_2,sigma =  ell^-1 integral dr J_2 (sigma Omega p_t'+p_x')
                                      + i ell integral dr J_2 p_z,
q_L,sigma = -i integral dr J_rho (sigma Omega p_t+p_x)
                           + integral dr J_rho (p_z/r-p_z'). (W5)
```

Primes here differentiate the entire exponential-polynomial p. There is
no lower boundary term: p_t,p_x=O(r), p_z=O(r^2), and both Bessel orders
are positive. The unscaled normalized overlap Q is sqrt(2 kappa)
E^(1/2) q, up to the fixed unit phase.

All estimates needed for q are elementary, including the radial threshold:

```text
|q_1,sigma|+|q_2,sigma| <= C ell,     0<ell<=1,
|q_L,sigma| <= C ell^rho,            0<ell<=1,
sum_j |q_j,sigma| <= C/ell,          ell>=1.              (W6)
```

For the first two bounds expand J_nu at zero and integrate the exponential
moments. For the last, every term in (W5) is a finite derivative in alpha
of the Laplace transform

```text
integral_0^infinity exp(-alpha r) J_nu(ell r) dr
 = ell^nu / [(alpha+sqrt(alpha^2+ell^2))^nu
                                      sqrt(alpha^2+ell^2)]. (W7)
```

At alpha=1 this is ell^-1-nu ell^-2+O(ell^-3); an n-th alpha derivative
is O(ell^(-n-1)). The identity follows as well from the Laplace-Bessel
formula [DLMF 10.22.49](https://dlmf.nist.gov/10.22#E49), specialized to
zero power of r. This exact transform avoids an assumption of rapid
radial Fourier decay at the source's nonzero boundary jet.

Two useful adverse checks are nonzero:

```text
q_1,- = ell/2+O(ell^3),       q_2,- = -ell+O(ell^3),
q_1,sigma = -sigma/(4ell)+O(ell^-2),
q_2,sigma = -sigma/(4ell)+O(ell^-2),
q_L,sigma = i sigma rho/(4ell)+O(ell^-2).                (W8)
```

Thus neither the resonant radial threshold nor the large-lambda boundary
tail may be erased. In particular integral d ell ell |q|^2 diverges at
infinity. An instantaneous source in a naive positive kinetic space
would fail even on a fixed E band.

## 5. Uniform finite-slab estimate, with its precise topology

Let t0=0 for notation, D_t(a)=integral_0^t exp(i a r) dr. In the full
causal expansion the coefficient of b_j,sigma exp(-i sigma omega t) is

```text
A_j,sigma(t;E,lambda)
 = i sigma [lambda/(2 omega g_j)] Q_j,sigma
                                      D_t(E+sigma omega),
omega=sqrt(E^2+lambda^2).                               (W9)
```

This follows directly by integrating the complete antisymmetrized causal
kernel against the source. It is not a replacement of its complex dyads
by a sine times a real polarization. In particular the mode-2 and
longitudinal equal-time off-diagonal contacts cancel with weights 1/4
and -1/4, as in the frozen normalization proof.

For fixed time define the **absolute modal energy** of this reconstructed
Cauchy data by

```text
N_E(t)^2 = sum_(j,sigma) integral_0^infinity d lambda
                 [2 omega^2 |g_j|/lambda] |A_j,sigma|^2
 = sum_(j,sigma) integral_0^infinity d lambda
                 [lambda/(2 |g_j|)] |Q_j,sigma|^2
                                         |D_t(E+sigma omega)|^2.
                                                               (W10)
```

The first line is a defined positive sum of the two Proca master energies
and the scalar master energy with its sign reversed for regularity. It
does not assert positivity of the rough-vector field, or equivalence to
a positive norm of all its coordinate first derivatives. Reconstructing
the full vector and its time derivative will be done distributionally.
This distinction is needed in view of the time-normal connection terms
and the contact in (W9).

After lambda=E ell and tau=Et, (W6) bounds (W10) by C kappa E times

```text
integral_0^1 ell^3 min(tau^2, C ell^-4) d ell
       + integral_1^infinity ell^-1 min(tau^2,C ell^-2) d ell.
```

The nonresonant sign is smaller. Splitting at ell=tau^(-1/2) in the first
integral when tau>=1, and at ell=tau^-1 in the second when tau<=1, proves

```text
N_E(t)^2 <= C kappa E H(Et),
H(s)=s^2(1+|log s|),  0<s<=1,
H(s)=1+log s,         s>=1,          H(0)=0.             (W11)
```

C is independent of E and t. No inverse E, fixed lower spectral gap,
or cancellation between the positive terms of (W10) was used. The log at
large tau is consistent with the nonzero resonant overlaps in (W8) and
the stationary obstruction in interval 7. This is a finite-slab theorem,
not a stationary or infinite-time conversion.

For a packet b, Plancherel in x gives the constructive estimate

```text
sup_(0<=t<=T) N[v[b](t)]^2
   <= C kappa integral_0^infinity dE/(2pi) E H(ET)|b(E)|^2.
                                                               (W12)
```

The same estimate for one x derivative has weight E^3 H(ET). On the
actual I and G I both are finite. For G I, the worse of the two packets,
the first integrand is O_T(E^6(1+|log E|)^3) at zero and
O_T(E^-4(1+log E)) at infinity. For its x derivative these become E^8
times the same logarithmic factor and E^-2(1+log E). These are genuine
integrable bounds over the complete energy range, including E T near 1.

To specify what reconstruction means, pair a Cauchy field with a smooth
test compactly supported in x and in 0<z<infinity. Cauchy--Schwarz in
(W10) leaves the dual integral

```text
sum_(j,sigma) integral dE d lambda
    lambda/(2 omega^2 |g_j|)
    |integral dz b_j,sigma(z) dot test_hat(E,z)|^2.       (W13)
```

It is finite. At lambda=0 the tangential transverse modes are
O(omega lambda), their radial component O(lambda^3), and the longitudinal
ones O(omega lambda^rho)+O(lambda^rho), with harmless fixed-z constants.
These powers also control the joint E=lambda=0 corner; the radial
longitudinal term gives at worst lambda^(2rho-1). At large frequencies,
the compact smooth x and radial tests give arbitrary inverse powers by
Fourier/Bessel integration by parts. A test of the time derivative
inserts omega and is likewise finite. Thus (W12) defines continuous
Cauchy distributions for both v and partial_t v. The latter is the
actual derivative because the FULL sum has C_v(0)=0; the individual
polarizations alone would introduce the uncancelled source contact.

There is also a useful, limited positive component estimate, for which
the relevant Hamiltonians can be displayed rather than presumed. At
each time freeze A in (W9) and extend those Cauchy data as free modes.
Write this free extension as B+d phi, where B is the sum of the two
Proca families and phi is the scalar whose gradient is the third family.
With F_ab=partial_a B_b-partial_b B_a, their positive auxiliary energies
are, up to a common harmless convention for complex fields,

```text
E_P = (1/2) integral dx dz [
 z (|F_tx|^2+|F_tz|^2+|F_xz|^2)
                      +(4/z)(|B_t|^2+|B_x|^2+|B_z|^2)],
E_s = (1/2) integral dx dz/z [
 |partial_t phi|^2+|partial_x phi|^2+|partial_z phi|^2
                                             +4|phi|^2/z^2].
```

These formulas follow by contracting the mass-4 Proca and scalar stress
tensors with the static time vector: sqrt(g_Sigma) n^t=z^-1. They are
auxiliary regularity energies, not a change to the gravitational action.
On smooth free-data packets the Hamiltonian equals frequency times the
conserved Gram product. The already fixed diagonal products (1,4) for
B and scalar product 1 for phi therefore identify E_P+4 E_s with
(W10), up to that common convention. Opposite-frequency and mixed-mode
cross terms vanish by the same conserved-product orthogonality.
In particular

```text
integral dx dz/z |B+d phi|^2 <= C (E_P+4 E_s) <= C N^2.
```

Completion gives ||v(t)||_(L2(dz dx/z))<=C N[v(t)]. The frozen free
extension is used only for this estimate of its Cauchy value; B and phi
as the evaluation time varies are not asserted to solve separate
source-free evolution equations. The actual time derivative is fixed
by the full contact cancellation already discussed. This derivation
does not control every derivative of v or prove a full metric H1/H2
conversion theorem.

## 6. Actual cutoffs, initial limit, and the infrared audit

Take b_(epsilon,R)=theta_(epsilon,R) b, then mollify on its compact
spectral support if needed. From (W2), these sources converge in
C1([0,T];F), because both M_1 and M_3 converge. From (W12), their
conversions converge uniformly in the absolute modal energy, and in the
interior Cauchy distribution topology just specified. The same holds
after one x derivative. For b=G I, representative squared tail bounds are

```text
forcing C1: lower O(epsilon^5(1+|log epsilon|)^2),
            upper O(R^-1),
modal energy: lower O_T(epsilon^7(1+|log epsilon|)^3),
              upper O_T(R^-3(1+log R)),
one x derivative of energy: upper O_T(R^-1(1+log R)).     (W14)
```

I has stronger upper tails. These estimates use the complete I or G I,
with no assumption that separately divergent source terms have limits.
Radial and spatial compact cutoffs may first be taken on each fixed band,
as in interval 7; the displayed spectral limits then give a fixed,
constructive order of extension. Independence of the final spectral
cutoff follows from the same norm bounds. No horizon data are supplied.

On each approximating band A_v v=S[b] for t>0, with the same full
reflecting inverse and zero Cauchy data. The established distributional
convergence and (W2) pass this differential equation to the limit. Thus
h_H[b]=h_chi[b]+Rv[b] satisfies F h_H=0 and E h_H=0 on the open slab:
F R=-A_v, and the Einstein operator annihilates a full Lie derivative.
The limit selects the same reflecting mode realization and adds no
independent slow mode or incoming horizon datum. These equations concern
conversion of the charged packet labelled by the actual coefficient;
they do not identify that packet with the entire original sourced metric.

The actual generator core approximation can be respected simultaneously.
For b_n=theta I, G b_n=theta G I+[G,theta]I. On the lower transition the
commutator has size O(epsilon^(1/2)); on the upper it is O(R^(-7/2)).
Its M_1+M_3 norm and its weights in (W12), including one x derivative,
tend to zero. For example its lower M_1 integral is O(epsilon^3), its
upper M_3 integral O(R^-3), and its upper E^3 H(ET) integral
O_T(R^-3(1+log R)). Thus the source graph approximants used by the
modular review also converge in the norms needed here. This does not
assert that gauge conversion commutes with a finite modular flow.

For every E, H(Et) tends to zero as t goes down to 0; H(ET) supplies an
integrable majorant. Dominated convergence in (W12) therefore yields

```text
N[v[b](t)] -> 0,
v[b](t) -> 0 in L2(dz dx/z),
partial_t v[b](t) -> 0 as an interior Cauchy distribution. (W15)
```

Consequently Rv has zero initial spatial metric and zero initial ADM
extrinsic-curvature variation. Spatial derivatives commute with the
distributional limit, and partial_t(Rv)_ij for spatial i,j contains only
v and partial_t v, not partial_t^2 v. The initial shift and lapse
variations themselves also vanish. Full normal metric first jets can
contain partial_t^2 v and are not asserted to vanish. This preserves the
initial ADM statement of interval 7 without requiring a smooth
compactified initial-boundary corner.

Two checks rule out a false low-energy conclusion. First, the normalized
boundary vector is E^(-3/2) b, not b; for I it is O(1), and for G I it is
O(1+|log E|), both locally integrable. Second, its normalization does not
by itself estimate evolution: (W8)--(W11) retain the simultaneous
radial threshold and the switched-source boundary tail. In particular
no divergent K^-1 estimate has been hidden in a constant C(k0).

## 7. Proper AdS traces of the limit

Here boundary traces are distributions in (t,x), tested away from t=0.
They are not uniform pointwise limits of compactified metric derivatives.
The following argument also explains why energy convergence alone was
not used to assert preservation of the charged coefficient.

The full covector equations, obtained directly from the Christoffels,
are, with L_nu=partial_t^2-partial_x^2-partial_z^2-z^-1 partial_z+nu^2/z^2,

```text
L_2 v_t + (2/z) partial_t v_z = S_t/z^2,
L_2 v_x + (2/z) partial_x v_z = S_x/z^2,
L_rho v_z + (2/z)(partial_t v_t-partial_x v_x)=S_z/z^2.
                                                               (W16)
```

Smear in smooth compact t,x tests inside the positive-time slab. The
L2(dz/z) estimate excludes all slow Euler branches. The inverse of
-(z partial_z)^2+nu^2 on such a branch has the explicit local form

```text
w(z)=c z^nu + (1/(2nu)) [
 z^-nu integral_0^z s^(nu-1) f(s) ds
 +z^nu integral_z^z_* s^(-nu-1) f(s) ds ].               (W17)
```

For f=s^p, p<nu, this produces z^p/(nu^2-p^2), apart from the fast
homogeneous term. Tangential derivatives in (W16) are transferred to
the tests. Their coefficients are z or z^2. Weighted Cauchy--Schwarz
in (W17) first gives v_z/z in local L2(dz/z), since its coupling is z
times the tangential v. Iterating the tangential equations with the
known S_i=z s_i+O(z^2) then gives v_i=z s_i/3 plus faster terms.
Inserting this into the radial equation fixes its z^2 particular term.
Resonant fast logarithms are allowed; no slow homogeneous coefficient
is introduced. This is a weak Fuchsian estimate with controlled test
seminorms, not an exchange of a pointwise expansion with a conditionally
convergent Fourier integral.

For the orientation of (W1), the resulting leading terms are exactly
the packet versions of T20:

```text
v_t=-(z/12) integral dE/(2pi) E^3 fhat_b(E) exp(i E(t+x)) + faster,
v_x=+(z/12) integral dE/(2pi) E^3 fhat_b(E) exp(i E(t+x)) + faster,
v_z=+(i z^2/12) integral dE/(2pi) E^4 fhat_b(E) exp(i E(t+x)) + faster,
|fhat_b(E)|=sqrt(2 kappa) E^(-3/2)|b(E)|.                (W18)
```

The integrals are distributions; conjugation/reflection fixes their
phases for the original positive-frequency branch. All their infrared
moments converge absolutely for both actual coefficients. Smooth
tangential testing supplies ultraviolet decay. The remainders have
the corresponding faster weighted/distributional orders from (W17).
It follows that v^i=O_D'(z^3), v^z=O_D'(z^4). Both the boundary
conformal vector and Weyl traces vanish. Moreover (Rv)_ij=O_D'(z),
so the normalizable charged tangential coefficient is unchanged.

The source vanishes neither at the boundary nor at the initial corner.
The z coefficient in (W18) is present at positive times, while (W15)
is zero initial data. The determined boundary layer remains; no
uniform C2 corner compatibility is claimed. The conclusion is proper
gauge and preservation of charges paired with the already admitted
smooth normalizable asymptotic tests. It is not a theorem about every
rough charge functional on a completed metric Hilbert space.

## 8. UV limitation and what RT continuity would additionally require

There is no problem with the coefficient being complex: the bounds apply
to I and G I individually on every bank, and then to finite real or
complex combinations. There is a real regularity distinction between
these two coefficients. The normalized charged metric coefficient has
Fourier amplitude proportional to E^(3/2) b(E). The supplied bounds give

```text
a[I] in H^s_x for s<3/2,
a[G I] in H^s_x for s<1/2.                              (W19)
```

They do not give the endpoint Sobolev exponents. In particular a[G I]
need not have a pointwise boundary value. Two x derivatives of (W12)
would have weight E^5 H(ET); the bound G I=O(E^-5/2) does not make that
integral finite. Similarly M_5(G I) is not guaranteed. This is a precise
failure of the available bound, not proof that the actual coefficient
has a nonzero saturating tail.

For a positive-time RT functional, a separate continuous trace estimate
would have to control its required restrictions of v, Rv and metric
normal derivatives on the interior curve, together with the endpoints
at z=0. The modal bound and interior distribution convergence alone do
not define restriction of an arbitrary distribution to that curve.
One sufficient route would be a local Sobolev/normal-trace bound of the
order actually entering the current, plus an integrable endpoint bound
in the topology of (W18)--(W19); neither is replaced by b in L2 or by
the vanishing conformal vector. No such positive-time RT theorem is
claimed here. The parent's reported AW4--11 initial-cut result is a
separate input and is not reproved or promoted to a full physical cut.

The result is therefore a constructive actual-I/G I extension of the
zero-data conversion on each finite initial slab: C1 weak sources (W2),
uniform absolute modal estimates (W11)--(W14), a reconstructed reflecting
spacetime distribution, zero initial ADM change (W15), and proper weak
AdS traces (W18). It is not a bounded conversion on the entire free
boundary-mode Hilbert space, a full metric-domain identification, or
an assertion that the original minimal response equals this charged
free-sector packet. Those distinctions remain necessary even though
the actual coefficients pass the weighted endpoint tests.

## 9. Verification and frozen scope

Only small independent exact symbolic calculations were used: the full
rough-vector component equations, the source norm 141/512, its divergence,
and the low-radial-momentum coefficients in (W8). The ultraviolet estimates
follow from the exact Laplace transform, not numerical fitting. No old
tests/scripts were rerun, no agent was spawned, and no other file was edited.

The frozen interval 6 SHA-256 remains
`0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39`;
the interval 7 SHA-256 at the start of this task was
`42a57f0129001a8c6e7b932695f26cab81e7a8634130020392ad11cba8ba05c0`.
