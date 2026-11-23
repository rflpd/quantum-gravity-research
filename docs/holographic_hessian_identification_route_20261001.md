# Candidate route from the continuum Hessian to the spectrum

October1,2026. PROPOSED derivation for the next batch, not yet audited or
numerically challenged. Do not use it to change the current Q=D2 status.
It is saved to preserve the concrete mathematical next action, rather than
restart a broad literature or precision search. The previous batch now
supplies actual continuum L4 membership and the entropy bound around Q.

## Variational resolvent route

Use the existing increasing finite-dimensional unital subalgebras M_n.
In the reference GNS Hilbert space, H_n=M_n Omega is finite dimensional.
The Tomita restriction S_n(x Omega)=x^* Omega is the restriction of the
global closed Tomita S to H_n. The union of H_n should be a graph core
for S by strong-star Kaplansky approximation from the generating algebra.
This core claim must be justified precisely in the next argument.

Put Delta_n=S_n^*S_n on H_n, and let P_n be its Hilbert projection. For a
finite spectral-cutoff tangent delta_T=S_phi(A_T), the candidate Riesz
vector is v_T=J A_T Omega, meaning delta_T(x)=<v_T,x Omega> in the
conventional conjugate-linear-first inner product. Its restricted vector
is P_n v_T. In the reference density eigenbasis, the finite Hessian is

```text
D2_n(delta_T)=(1/2)<P_n v_T,g(Delta_n)P_n v_T>,
g(x)=log(x)/(x-1)=integral_0^infinity ds/[(1+s)(x+s)].
```

Check the orientation carefully: v=delta rho^(-1/2), not
rho^(-1/2)delta. For every s>0 the resolvent quadratic form has the
variational representation

```text
<P_n v,(Delta_n+s)^(-1)P_n v>
 = sup_(xi in H_n) [2 Re<v,xi>-||S xi||^2-s||xi||^2].
```

Graph-core density should make these increase to the corresponding global
resolvent form. The integral has a positive weight, so monotone convergence
then identifies Q(delta_T) with (1/2)<v_T,g(Delta)v_T>. This avoids an
unjustified interchange of entropy derivatives and regulator limits.

Let w2_T be the Haagerup L2 representative of delta_T. The expected relation
is w2_T=Delta^(-1/4)v_T, and hence

```text
Q(delta_T)=(1/2)<w2_T,k(log Delta)w2_T>,
k(z)=z/[2 sinh(z/2)],  k(0)=1, 0<=k<=1.
```

The scalar logarithmic-mean bound already used in the transfer lemma gives
0<=Q_n(delta)<=||delta||_(2,phi)^2/2. Polarization and monotonicity should
extend Q to a continuous quadratic form on self-adjoint L2 tangents, with

```text
|Q(delta)-Q(delta_T)|
 <= (1/2)||delta-delta_T||_(2,phi)
           (||delta||_(2,phi)+||delta_T||_(2,phi)).
```

Actual L4 convergence now implies L2 convergence. The bounded-kernel form
is also L2 continuous, allowing the identification to pass to physical delta.
The finite-domain proof and this extension must be checked, not assumed.

## Scalar vector calculation to challenge

In the doubled Fock space, A_T Omega has only a centered two-particle part.
After Delta^(1/4), the proposed full limiting vector is

```text
w2 = a_F^*(f) a_F^*(g) Omega,
r(omega,k)=a F sqrt(1-q) q^(-1/4),
f=(r exp(L), r exp(-L)),
g=(r exp(-L), r exp(L)),
r^2=a^2 2^(2d-1) spectral_density(omega,k).
```

The two components are the positive/negative modular-frequency sectors.
Check phases, normalizations and the Fock symmetrization factor against
the exact pinned mode coefficients; no free fit constant is allowed.

The ++ and -- sectors have modular frequency magnitude2pi(omega1+omega2),
whereas +- and -+ have2pi|omega1-omega2|. The bounded kernel therefore
becomes H(w)=pi w/sinh(pi w), precisely the existing thermal kernel.
The proposed Wick evaluation is

```text
Q = 2 integral dmu1 dmu2 r1^2 r2^2 [
      H(omega1+omega2) cosh(L1-L2)^2
    + H(omega1-omega2) cosh(L1+L2)^2 ],
dmu=domega dk/(2pi)^2, omega>0.
```

After using evenness in both momenta, this appears to match the prior
physical D2 prefactor and its sum/difference kernels. Verify every factor
of2 and2pi and prove integrability in the established strip. Only then
declare Q=D2 and apply the continuum error envelope to the old D2 numbers.

## Useful challenges

Test Galerkin monotonicity on genuinely non-modular-invariant subalgebras,
not only energy-diagonal ones. Check the Riesz-vector orientation with a
complex noncommuting tangent. Compare the two-particle modular-kernel
calculation to the previously derived scalar formula using independent
sector counting. Reuse existing spectra; no new broad parameter scan.
