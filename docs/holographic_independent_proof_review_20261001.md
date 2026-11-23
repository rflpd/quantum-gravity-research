# Independent agent proof review

Date: 2026-10-01. Scope: the entropy remainder for the specified free scalar
one-particle state on the specified bosonic Araki-Woods wedge algebra.
This is another agent's adversarial review, not an external human review,
formal verification, or an independent numerical replication. Only local
arguments and archived primary sources were used. No tests or numerical
replays were used as evidence for continuum assertions.

The starting claim and dependency map are in the
[technical review dossier](holographic_technical_review_dossier_20261001.md),
"Claim and model" and "Proof dependencies."

## Prioritized findings

1. **No blocking mathematical error found in the examined chain.** The
   common finite-algebra construction, closed modular-product limit,
   mixed-cutoff argument, and Tomita/Galerkin identification withstand the
   specific challenges below. Together with the finite matrix estimate
   and entropy restriction theorem, they support

   ```text
   |D(phi + eps delta || phi) - eps^2 D2|
       <= (eps^3/2) ||delta||_(4,phi)^3,
   delta = psi - phi, 0 <= eps <= 1,
   0 < s_plus,s_minus < pi/4.
   ```

   Here D2 is the exact spectral integral and the norm is the symmetric
   reference-relative Lp norm specified below. This finding concerns the
   written argument with its imported free-field model and mode data.

2. **Highest residual limitation: physical identification is an input at
   the level of the free-field wedge representation.** The construction
   proves approximation and domains for its explicitly defined M. The
   published scalar modes and the local moving-mode derivation supply
   its interpretation as the physical wedge state. This review checked
   their coefficients and normalization at that interface; it did not
   reconstruct a geometric local-net equivalence from compactly supported
   Klein-Gordon smearings. Abstract CCR results alone would not establish
   that equivalence. This is a limitation of the physical identification
   audited here, not a discovered counterexample for the M defined in
   the dossier. See the discussion below and the explicit assumption in
   [synthesis](holographic_synthesis_argument_20261001.md), "Common model."

3. **The strip, norm, and exact-integral qualifications are essential.**
   The proof supplies no finite L4 bound at the strip boundary, no uniform
   ordinary reference-moment bound as the frequency cutoff is removed,
   and no certified error for a floating approximation to D2. Removing
   any of these qualifications would exceed the proof. These limitations
   are already acknowledged in the dependencies; they are not new fatal
   findings. No claim of optimality or necessity of the strip is made here.

The earlier documents' statements that a step remains conditional are
historical: the subsequent product and Hessian arguments address those
specific conditions. I did not treat an earlier open-condition paragraph
as evidence that the later proof still has the same gap.

## 1. The common finite algebras really are compatible

Reviewed: [domain argument](holographic_continuum_domain_argument_20260930.md),
"One fixed algebra" and "Compatible finite dimensional subalgebras,"
especially lines 29-93. Primary source:
[Derezinski local text](../data/derived/holographic-continuum-domain-v1/math-ph-0511030v2.txt),
Theorem 4, printed p. 12, and Theorem 40(1),(6),(8), printed pp. 41-42.

The serious possible failure would be replacing restrictions of a single
state by unrelated oscillator cutoffs. That does not happen in this
construction. For f,g in D, direct calculation gives

```text
Im <j(f),j(g)> = Im <f,g>,
||j(f)||^2 = integral (1+2n)|f|^2.
```

Consequently an H-orthonormal finite family spans a nondegenerate finite
symplectic space even when n mixes its modes. Stone-von Neumann applies
to that regular finite-dimensional CCR representation with multiplicity.
It identifies the joint algebra of r modes with a type I factor and
identifies the commuting individual mode factors with its tensor factors.
It does not imply that phi is a product state; the proof does not need
that implication. In this paragraph I distinguish individual mode factors
from the cumulative B_r, despite the original's overlapping B_j notation.

The projections have finite rank in the individual type I factor, not
necessarily finite rank on the full doubled Fock space. For P_m <= P_l,
the inclusion of the unital algebra Mat_m direct-sum C into Mat_l
direct-sum C is explicitly

```text
(a,lambda) -> (a direct-sum lambda I_(l-m),lambda).
```

Thus the tail unit is retained and the diagonal sequence M_r increases.
For fixed mode j and bounded b in its factor, P_(j,r)bP_(j,r), tensored
with identities, belongs to M_r for r >= j and converges strongly to b.
These approximants are uniformly bounded by ||b||. Their union therefore
generates every finite-mode algebra.

The remaining density step uses the correct topology. Gram-Schmidt
preserves the algebraic union of spans of the chosen test functions, so
their graph-norm density is preserved. Graph-norm convergence of f implies
norm convergence of j(f), hence strong convergence of its Weyl operators.
It follows that the union generates precisely the stated M. Injectivity
of q makes Omega cyclic and separating by Theorem 40; restriction of a
faithful state to each unital M_r remains faithful.

**Disposition:** no common-algebra gap found. Neither modular invariance
of M_r nor a phi-preserving conditional expectation onto M_r is required.

## 2. The Lp norms and the physical cutoff functional

Reviewed: [cutoff argument](holographic_cutoff_lp_argument_20260930.md),
"A sourced contraction and our application" and "Apply it to the physical
cutoff," lines 20-97. Primary source:
[Jencova local text](../data/derived/holographic-modular-moment-v1/1609.08462v4.txt),
Theorem 2.3, Example 2.4 and Eq. (5), printed pp. 5-6; Proposition 3.12
and Eqs. (16)-(17), printed p. 16.

For a finite faithful density rho, the norm used throughout is

```text
||eta||_(p,phi)
  = ||rho^(-(p-1)/(2p)) eta rho^(-(p-1)/(2p))||_Schatten-p.
```

It is a norm on signed functionals as well as positive states. In the
general algebra its representative z_p is characterized by
eta = h^((p-1)/(2p)) z_p h^((p-1)/(2p)); its norm is the Haagerup p-norm
of z_p. In particular, for eta = S_phi(a) with bounded self-adjoint a,
z_p = h^(1/(2p)) a h^(1/(2p)). The source's restriction contraction is
linear on the entire Lp space, not only an inequality for positive Renyi
arguments. Its Eq. (5) also gives L4 -> L2 -> L1 contractively because
phi is a state.

I checked the less obvious reverse-direction map used for the spectral
algebra N=W*(A). If Phi is restriction and Phi_phi^* its state-weighted
dual, its definition says

```text
Phi(S_phi(b)) = S_phi_N(Phi_phi^*(b)).
```

Pairing this equality with a in N and using cyclicity gives

```text
Tr[Phi_phi(S_phi_N(a)) b] = Tr[S_phi(a) b], b in M.
```

Thus the claimed transpose identity is correct. The transpose is positive,
trace preserving, and sends h_N to h, so Proposition 3.12 applies to it.
Inside abelian N its norm is the classical phi_N-weighted norm; hence

```text
||S_phi(a)||_(p,phi) <= phi(|a|^p)^(1/p).
```

Spectral truncations of A give a legitimate Banach-space limit. This use
of ordinary moments is confined to a fixed physical cutoff.

There is also a local primary-source justification for the closed field
assertion that is compressed in the argument: Derezinski Theorem 5(3),
printed p. 12, makes Phi(z_1)+i Phi(z_2) closed on the intersection of
the two field domains. The cutoff Y_T can be written in this form with
z_1,z_2 in D. The affiliated real fields' domains and actions are preserved
by commutant unitaries, so their closed complex combination is affiliated.
The doubled Fock creation/annihilation estimates put finite-particle
vectors in the domains of both Y_T and Y_T^*. The cutoff excludes the
ultraviolet problem; near omega=0 its smearings are O(sqrt(omega)),
which compensates n=O(1/omega).

For U=YY^*, the functional S_phi(U) has vector representative
J U^(1/2)Omega. If Y=U^(1/2)V is its polar decomposition, then
JY^*Omega=(JV^*J)J U^(1/2)Omega. The initial projection of the commutant
partial isometry JV^*J contains the latter vector's support, so these two
vectors induce the same functional on M. At the cutoff, the explicitly
defined modular powers give

```text
Y_T^*Omega = Delta^(1/2)X_T^*Omega,
JY_T^*Omega = X_T Omega,
S_phi(A_T) = psi_T - N_T phi.
```

The Tomita identity for these fields can also be obtained by closing the
bounded-operator identity, or directly from the source's doubled Fock
formulas and J. It does not require an uncut X. Since N_T <= 1,
phi+eps delta_T is a state throughout the required interval.

**Disposition:** no norm substitution or physical-cutoff mismatch found.
The divergent phi(|A_T|^4) discussed at cutoff-argument lines 99-121
cannot replace K4. The later proof correctly avoids doing so.

## 3. Closed products and differences of unbounded operators

Reviewed: [product argument](holographic_modular_product_argument_20261001.md),
"Bounded observable identity," "Unbounded extension with graph
convergence," and "Mixed cutoffs without an unbounded difference
assumption," lines 26-181. Primary source: Jencova Appendix A.1, domain
characterization immediately before Eq. (A.3), printed p. 21.

The source really supplies the claimed domain criterion for faithful h
and 0 <= alpha <= 1/2. For bounded a, associativity in the measurable
operator algebra gives, with u_a=h^(1/4)a h^(1/4) and
w_a=h^(1/8)a h^(1/8),

```text
h^(1/4)a Omega = u_a h^(1/4),
h^(1/8)a u_a = w_a^2 h^(1/8).
```

Both proposed images belong to L2 by Holder. The criterion therefore
proves the two modular identities rather than merely suggesting them
through formal inverse powers of h.

For an unbounded A, closedness alone would be insufficient: both graph
coordinates have to converge. The actual sixth-moment estimate supplies
exactly the missing multiplication control. For a_m=A 1_(|A|<=m),

```text
||a_m(u_m-u)||_2
 <= m phi(|A|^2 1_(|A|>m))^(1/2)
 <= m^(-1) phi(|A|^6)^(1/2) -> 0.
```

Together with a_m u -> Au for u in Dom(A), this proves a_m u_m -> Au.
Independently, Holder gives w_m^2 -> w^2 in L2 from w_m -> w in L4.
Closedness of Delta^(1/8) now applies legitimately. The earlier
Delta^(1/4) closedness step likewise has both coordinates converging.

At fixed T the Fock estimates verify the extra assumptions rather than
postulate them: A_T maps each finite particle sector into finitely many
sectors, Omega is in Dom(A_T^3), and the modular translate of A_T Omega
still has at most two particles with bounded individual frequencies.
Therefore phi(|A_T|^6)<infinity and u_T is in Dom(A_T). No uniform
sixth-moment estimate in T is used.

For differences, the form q_r with r>0 is closed: its graph norm controls
both closed Y_S^* and Y_T^*. Its associated operator agrees with
Y_S Y_S^*+rY_T Y_T^* on finite-particle vectors. These vectors lie in
the operator domain, not just the form domain, because each Y^* sends
them back into the domain of Y. Affiliation follows from commutant
invariance of the form. Evaluating the form on Jb^(1/2)Omega for positive
b proves the required additivity of the embedded positive functional.

Each coefficient of the vector polynomial

```text
Delta^(1/8)(A_S+rA_T)Delta^(1/4)(A_S+rA_T)Omega
```

exists: it has finite particle number and bounded modular-frequency
support. Its squared norm is a quartic polynomial in real r. Holder
makes every coefficient of Tr(w_S+r w_T)^4 finite as well. Equality
for r>=0 therefore gives equality at r=-1. This argument does not
assert that the unrestricted difference A_S-A_T is self-adjoint.

**Disposition:** the potentially fatal closed-product and difference
objections are resolved by the estimates and polarization actually written.

## 4. The mixed bound controls the actual L4 limit

Reviewed: cutoff argument, "Mixed cutoff Wick moments" and "A uniform
physical tail estimate," lines 123-194; product argument, "Identify the
Wick expression" and "Remove the spectral cutoff," lines 183-217.

Disjoint retained and added spectral supports are orthogonal for every
modularly translated thermal contraction because their projections
commute with q and n. This special fact does not apply to the arbitrary
wave packets used to construct M_r; the proof keeps those roles separate.

I rederived the mixed count without relying on the enumeration tests.
After centering, the block graph is a loopless degree-two multigraph on
four vertices. There are 3*2^2=12 pairings of double-edge type and
3*2^4=48 of four-cycle type. Added edges must cover all four vertices.
Their generating polynomial is therefore

```text
12(2z+z^2)^2 + 48(2z^2+4z^3+z^4)
  = 144z^2 + 240z^3 + 60z^4.
```

This explains both the 444 terms and the crucial absence of a term
linear in the tail contraction. With angles theta in [eta,pi-eta],
the gamma-density moment generating function evaluated at +/-eta is
at most 2^d in either direction. Chernoff and a union bound for the two
chiral coordinates give the stated 2^(d+2) exp(-eta T) bound. The
reflection-symmetric cutoff permits the full-plane factorization used
for these estimates. All relevant contractions are nonnegative in the
chosen phase convention.

At fixed cutoff, Wick evaluation of the closed modular vector is valid
on finite-particle analytic vectors. Its four imaginary positions have
successive separations 1/4, giving precisely the contractions in the
modular-moment protocol. The product identity in section 3 above makes
the mixed bound a bound on ||delta_S-delta_T||_(4,phi), not just a formal
correlator. Completeness then gives an L4 limit. Continuous inclusion
into L1 identifies it uniquely with the independently established
normal-functional limit psi-phi. The finite 60-term expression converges
to its full positive integrals and hence equals the limiting fourth norm.

**Disposition:** no exchange of an uncontrolled entropy limit with a
spectral integral is present here. The statement is at fixed physical
parameters with eta>0; it gives no uniform strip-boundary assertion.

## 5. Tomita/Galerkin Hessian identification

Reviewed: [Hessian argument](holographic_hessian_argument_20261001.md),
sections 1-3, lines 8-102. Primary sources:
[Kaplansky local text](../data/derived/holographic-hessian-identification-v1/kaplansky1951.txt),
Theorem 1 proof, printed pp. 230-231; Jencova Appendix A.1 and Eq. (5).

Strong density alone would not control adjoints. The proof uses the
correct stronger device: approximate the self-adjoint two-by-two matrix
with off-diagonal entries x,x^*. Reading its off-diagonal entry gives
simultaneous strong convergence of x_j and x_j^*. Norm approximation
from the increasing union then controls both x_j Omega and x_j^*Omega.
Since M Omega is a core by the definition of S, the union H_n is indeed
a graph core. Modular invariance of H_n is unnecessary.

For fixed T, the Riesz vector orientation is correct. In a matrix model,

```text
v = delta rho^(-1/2),
<v,x sqrt(rho)>_HS = Tr(delta x),
Delta(e_ij) = (p_i/p_j)e_ij.
```

Thus the proposed g(Delta) expression yields exactly the divided
difference coefficient with factor 1/2. This includes direct-sum block
masses. In a complex basis, ||K conjugate(z)||^2 equals
z^* K^T conjugate(K) z, explaining the antilinear orientation of Delta_n.

For s>0 the resolvent form is a supremum of
2 Re<v,xi>-||Sxi||^2-s||xi||^2. The expression is continuous in the
graph norm, and the finite spaces increase to a form core. Their suprema
therefore increase to the full resolvent form. The Stieltjes weight
1/(1+s) is positive, so monotone convergence proves the g-form identity;
no uniform resolvent bound at s=0 is being assumed.

The L2 extension also survives an important potential objection. An
arbitrary centered self-adjoint L2 functional need not generate a positive
path on the full algebra. To prove Q_n(eta)<=Q_m(eta), however, it is
enough to work on each fixed finite M_m: its reference density is strictly
positive, so sigma_m+t eta_m is a state for sufficiently small |t|.
Finite-dimensional data processing and t->0 give the needed monotonicity.
The allowed neighborhood may shrink with m; no uniform neighborhood is
needed. This supplies the precise reading of Hessian section 3's phrase
"along valid state paths."

The logarithmic-mean estimate bounds each quadratic form by
||eta||_(2,phi)^2/2. Polarization gives a bounded bilinear form and hence

```text
|Q(eta)-Q(zeta)|
 <= (1/2)||eta-zeta||_2 (||eta||_2+||zeta||_2).
```

Finally v_T=Delta^(1/4)w_T and
sqrt(x)g(x)=log(x)/(2sinh(log(x)/2)). This last function lies in (0,1]
on x>0. L4 convergence supplies L2 convergence of the representatives,
which passes the identity to the physical tangent through this bounded
kernel. An uncut Riesz vector is not required.

**Disposition:** the Galerkin argument identifies the continuum Hessian;
it does not merely show convergence to an unspecified positive form.

## 6. Physical pair vector, channels, and normalization

Reviewed: Hessian section 4, lines 104-158;
[moving protocol](holographic_moving_protocol_20260930.md), "Exact boundary
mode transformation," "Normalization without a nonuniform expansion,"
and "Bulk quadratic entropy kernel";
[moving implementation](../scripts/holographic_moving_entropy.py), bulk,
lines 44-54. Primary input:
[scalar source local text](../data/derived/holographic-relative-entropy-v1/1805.08782v3.txt),
Eqs. (3.29)-(3.32) and Appendix A.2.

The source's state coefficient of b^* is (1-q)alpha^*, while that of b
is (1-q^(-1))beta. In the real phase convention these become exactly
u and v_coefficient in the domain argument. For the moving coefficients,
alpha^* and beta have opposite mode phases and the same overall phase;
a thermal-state-preserving mode rotation removes the former. It is
therefore legitimate to use the real coefficients for the invariant
entropy and Lp norms. The gamma integral with its Jacobian 2 gives the
full vector norm 1, as required by source Eq. (3.29). This check retains
the high-frequency normalization weight.

The constant part of YY^*Omega is ||Y^*Omega||^2=N_T, so centering leaves
only a pair. Multiplication by Delta^(1/4) gives the pair vectors f,g
in the Hessian argument. Directly from F^2,

```text
r^2 = a^2 F^2 (1-q)q^(-1/2)
    = a^2 2^(2d-1) f_d.
```

In chiral coordinates, f and g have square-norm integrands bounded by
gamma densities tilted by +/-2s_plus and +/-2s_minus. They are integrable
when both angles are below pi/2, which includes the required L4 strip.

The two-particle wavefunction of a^*(f)a^*(g)Omega is
(f tensor g+g tensor f)/sqrt(2). Each ++ or -- sector contributes
2r_1^2 r_2^2 cosh(L_1-L_2)^2; each mixed sector contributes the same
expression with L_1+L_2. The modular kernel gives H(omega_1+omega_2)
for equal sectors and H(omega_1-omega_2) for mixed sectors. Summing sectors
and multiplying by the Hessian's 1/2 gives

```text
Q = 2 integral dmu_1 dmu_2 r_1^2 r_2^2
    [H(omega_1+omega_2) cosh(L_1-L_2)^2
     + H(omega_1-omega_2) cosh(L_1+L_2)^2].
```

The prefactor is independently
2[a^2 2^(2d-1)]^2/(2pi)^4 = a^4 2^(4d)/(32pi^4).
Evenness in k kills the odd terms; cosh^2(z)=(1+cosh(2z))/2 supplies
the remaining half in each momentum-integrated channel. This matches
the exact integral implemented by bulk, not its finite quadrature value.
I found no missing bosonic factor, extra factor of two, or reversed
sum/difference channel.

The physical interpretation here uses the published mode representation
as an input. To demand a separate construction of the geometric local
net, one would additionally check that wedge-supported field smearings
generate this same standard real subspace and that the mode map
intertwines the vacuum and quench vector. That stronger reconstruction
is outside what this review has established.

## 7. The constant 1/2 and the entropy limit

Reviewed: [cubic protocol](quantum_cubic_remainder_protocol_20260930.md),
"Finite dimensional derivation";
[modular-moment protocol](holographic_modular_moment_protocol_20260930.md),
"Finite matrix comparison," lines 8-36;
[transfer lemma](holographic_entropy_continuum_transfer_20260930.md),
"Conditional derivation," lines 44-90. The modular-moment comparison is
an essential dependency for the constant; the cubic protocol alone
only gives the M3 bound.

For completeness, I checked the matrix inequality on a signed tangent.
Write W=W3, C=C_s, Z=|W|^(1/2)C and W=U|W|. Schatten Holder gives

```text
||CWC||_3 = ||Z^*UZ||_3 <= ||Z||_6^2,
Tr|CWC|^3 <= Tr(C|W|C)^3 <= Tr(C^6 |W|^3).
```

The last inequality is the r=3 Araki-Lieb-Thirring inequality, with
the direction specified in
[Audenaert local text](../data/derived/holographic-modular-moment-v1/math-0701129v2.txt),
Theorem 1. Integration of C_s^6 gives I/2. Further,
W3=sigma^(1/24)W4 sigma^(1/24), and Holder with exponents 24,4,24
gives ||W3||_3 <= ||W4||_4. Thus M3 <= ||delta||_(4,phi)^3/2.

In the Taylor estimate the sandwich contraction has the correct order:
A>=G implies G^(1/2)A^(-1)G^(1/2)<=I. The bound on the third derivative
scales as (1-t)^(-2), but Taylor's weight cancels it at the endpoint.
Stopping first at h<1 gives (h-t)^2/(1-t)^2 <= 1, so dominated convergence
and finite-matrix entropy continuity handle a singular endpoint. Scaling
delta by eps contributes eps^3; the positive convex-mixture path remains
valid for every eps in [0,1].

For the continuum limit the states used are actual restrictions to M_n.
The applicable primary result is
[Hiai local text](../data/derived/holographic-continuum-domain-v1/1805.02050v1.txt),
Theorem 4.1(iv)-(v), printed pp. 12-13, applied to f(x)=x log x.
It requires increasing generating unital subalgebras, already verified
above; it does not require modular invariance. At each fixed eps it gives
entropy convergence, while norm contraction supplies the same cubic
constant for every n. The finite Hessians increase to a finite Q, bounded
by ||delta||_(2,phi)^2/2. Passing n->infinity preserves both sides of
the remainder estimate. Sections 5-6 identify this Q with D2.

This also establishes finiteness of the endpoint entropy under the L4
hypothesis. It is not an invocation of entropy continuity from the
spectral cutoffs' L1 convergence, which would be insufficient.

## Final assessment

The examined steps withstand the concrete domain, approximation, norm,
and normalization challenges. No actual counterexample or unresolved
blocking step was found within the stipulated Araki-Woods model and
the imported exact scalar mode data. Several abbreviated statements
admit the explicit justifications recorded above, especially closed
linear fields and finite-level positivity for general L2 tangents.

The result remains an analytical statement about exact quantities at
the stated free-field order. This review supplies neither certified
quadrature intervals, a strip-boundary extension, nor a proof of a
geometric interacting/gravitational algebra identification. It does not
upgrade the dossier to external human review or formal verification.
