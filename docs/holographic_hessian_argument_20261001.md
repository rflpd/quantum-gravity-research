# Continuum Hessian identification: working argument

October1,2026. This is a written derivation, not formal verification or
external review. It uses the common algebra/state and L4 product arguments
already archived. Numerical controls test finite identities; they do not
prove the continuum theorem. Earlier candidate notes remain unchanged.

## 1. Tomita graph core

Let M_n be the increasing unital finite-dimensional generating subalgebras
constructed in holographic_continuum_domain_argument_20260930.md. Work in
the faithful reference standard representation with vector Omega, closed
Tomita operator S, and Delta=S^*S. Put H_n=M_n Omega and let P_n be its
orthogonal projection. The restriction S_n to H_n maps H_n into itself,
is an antilinear involution, and is the Tomita operator for phi restricted
to M_n. Its square form is ||S xi||^2 on H_n. No modular invariance is used.

The union H_n is a graph core for S. Indeed the norm closure A of the union
M_n is a strongly dense unital C*-subalgebra of M. Kaplansky's self-adjoint
unit-ball density applied in Mat_2(M), to the self-adjoint matrix with
off-diagonal entries x and x^*, supplies bounded approximants from A with
both x_j -> x and x_j^* -> x^* strongly. The proof in Kaplansky1951,
Theorem1, printed pages230-231, explicitly uses this matrix device. For a
specified accuracy on Omega, approximate each chosen element of A in norm
by an element of union M_n. Both vector errors stay controlled. Thus the
union is graph dense in M Omega, which is a core for S by definition.

## 2. Fixed physical frequency cutoff

For fixed T, the previous product argument supplies a self-adjoint A_T,
finite reference moments, and delta_T=S_phi(A_T)=psi_T-N_T phi. Its Riesz
vector for x -> delta_T(x) is v_T=J A_T Omega:

```text
delta_T(x)=<v_T,x Omega>,             <.,.> conjugate-linear first.
```

This is the standard-form pairing of h_phi^(1/2) A_T h_phi^(1/2) with x.
It follows first for bounded spectral clips and then from their L2 vector
and L1 functional limits. In matrices v=delta rho^(-1/2), with the inverse
on the RIGHT. For restriction to M_n the Riesz vector is P_n v_T.

The finite-state Hessian eigenvalue formula, including its factor1/2, gives

```text
Q_n(delta_T) = (1/2)<P_n v_T,g(Delta_n)P_n v_T>,
Delta_n=S_n^*S_n,
g(x)=log(x)/(x-1)=integral_0^infinity ds/[(1+s)(x+s)].
```

For example, v_ij=delta_ij/sqrt(p_j), Delta eigenvalue p_i/p_j;
this is (1/2)sum_ij |delta_ij|^2 (log p_i-log p_j)/(p_i-p_j).
The diagonal limit is 1/p_i. This applies to direct sums without
renormalizing their individual block masses.

For every s>0 the positive resolvent has a variational formula:

```text
<P_n v,(Delta_n+s)^(-1)P_n v>
 = sup_(xi in H_n) [2 Re<v,xi> - ||S xi||^2 - s||xi||^2].
```

The spaces increase and their union is a form core. Their suprema therefore
increase to the supremum on Dom(S), namely <v,(Delta+s)^(-1)v>. Monotone
convergence of the positive Stieltjes integrals proves

```text
Q(delta_T) := lim_n Q_n(delta_T) = (1/2)<v_T,g(Delta)v_T>.
```

There is no exchange of entropy derivatives and regulator limits. In a
complex coordinate basis S_n z=K conjugate(z), Delta_n=K^T conjugate(K),
NOT K^*K. Neither compressing g(Delta) nor assuming invariant subspaces
would justify this proof.

## 3. Extension in the reference-relative L2 norm

The prior modular-domain identities give the Haagerup L2 representative
w_T=Delta^(1/4) A_T Omega=Delta^(-1/4)v_T. Functional calculus then gives

```text
Q(delta_T)=(1/2)<w_T,k(log Delta)w_T>,
k(z)=z/[2 sinh(z/2)], k(0)=1, 0<k(z)<=1 for real z.
```

For every self-adjoint reference-relative L2 tangent eta, restriction is
contractive and the finite logarithmic-mean inequality gives
0<=Q_n(eta)<=||eta||_(2,phi)^2/2. The Q_n increase by data processing
(take the quadratic coefficient along valid state paths, or the finite
positive resolvent representation). Their limit is a positive quadratic
form by the parallelogram identity. Its polarized bilinear form is bounded
by half the product of the two L2 norms. Consequently

```text
|Q(eta)-Q(zeta)| <= (1/2)||eta-zeta||_2 (||eta||_2+||zeta||_2).
```

The established physical cutoff convergence in L4 implies convergence in
L2. The bounded-kernel quadratic form is also continuous in that norm.
Passing T to infinity identifies Q(delta) with the modular-kernel form
of the actual physical tangent. This does NOT require an uncut v=J A Omega
to exist; its ordinary reference norm need not be finite.

## 4. Scalar two-particle evaluation

Use the exact previous real mode coefficients, d=3/2, q=exp(-2pi omega),
L=b omega+v k, a=(sin(s_plus)sin(s_minus))^(d/2), and measure
dmu=domega dk/(2pi)^2 for omega>0. With n=q/(1-q), the physical wedge
annihilator is sqrt(1+n) a_+ + sqrt(n) a_-^*. The cutoff observable uses

```text
Y=integral dmu g_Y [exp(L)b^*+exp(-L)b],
g_Y=a F (1-q)/sqrt(q),       A=YY^*-N.
```

The vacuum component of A Omega cancels exactly; the remaining vector is
the product of creation parts of Y and Y^*. Acting with Delta^(1/4)
multiplies the plus/minus sectors by q^(1/4) and q^(-1/4). Thus

```text
w = a_F^*(f) a_F^*(g) Omega,
f=(r exp(L), r exp(-L)),   g=(r exp(-L), r exp(L)),
r=a F sqrt(1-q) q^(-1/4),
r^2=a^2 2^(2d-1) f_d(omega,k).
```

The last equality follows from the previously fixed F^2 and spectral
density f_d, not from fitting a constant. The gamma Laplace identity
ensures f,g in L2 when max(s_plus,s_minus)<pi/2. Our already imposed L4
strip max(s_plus,s_minus)<pi/4 is stronger. Thus the pair vector and its
bounded-kernel expectation are well defined; truncated vectors converge.

The normalized bosonic pair amplitude is
(f_i g_j+g_i f_j)/sqrt(2). Modular frequencies in the two sectors are
-2pi omega and +2pi omega. The ++ and -- sectors together contribute
4 r_1^2 r_2^2 cosh(L_1-L_2)^2 H(omega_1+omega_2) to its kernel norm;
the +- and -+ sectors contribute the analogous expression with cosh of
the sum and H of the difference. Here H(z)=pi z/sinh(pi z), H(0)=1.
Including the Hessian's factor1/2 gives

```text
Q=2 integral dmu_1 dmu_2 r_1^2 r_2^2 [
 H(omega_1+omega_2) cosh(L_1-L_2)^2
 + H(omega_1-omega_2) cosh(L_1+L_2)^2 ].
```

The density is even in each momentum. Writing M_0=int dk f_d and
M_v=int dk f_d cosh(2v k), the momentum integrals of cosh squared are
one half of M_01 M_02+M_v1 M_v2 cosh(2b(omega_1 +/- omega_2)). The measure
and amplitude prefactor before this half is

```text
2 [a^2 2^(2d-1)]^2/(2pi)^4 = a^4 2^(4d)/(32pi^4).
```

These are precisely both channels and the prefactor of the existing
holographic_moving_entropy.bulk function. Therefore Q=the exact spectral
D2, with no changed normalization or adjustable parameter.

## 5. Consequence and limitations

Combining this identification with the previous continuum transfer gives,
for 0<=epsilon<=1 and the physical tangent delta=psi-phi,

```text
|D(phi+epsilon delta || phi)-epsilon^2 D2|
 <= (epsilon^3/2) K4^(3/4),
K4=||delta||_(4,phi)^4.
```

The existing analytic uniform bound makes the right side O(R^9). The
previous R^6 and R^8 terms of D2 therefore remain terms of full D to that
order. A fitted R^10 remainder for D2 is NOT a full-entropy remainder.

This inequality surrounds the EXACT continuum D2 and K4. Old floating
quadrature numbers for D2 have refinement diagnostics, not rigorous
quadrature-error enclosures. Any numerical illustration must retain that
qualification; it is not a certified floating interval for D. The proof
does not establish novelty, new physics, observational confirmation,
string-theory uniqueness, many worlds, or completion of the research goal.

Sources: archived Kaplansky1951 Theorem1; Jencova1609.08462v4 Theorem2.3,
Proposition3.12 and AppendixA.1; Hiai1805.02050v1 Theorem4.1; and the
archived scalar modes1805.08782v3. Prior domain, product and transfer
arguments specify the other hypotheses and remain part of this claim.
