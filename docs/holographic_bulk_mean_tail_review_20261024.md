# Independent review of the nonperiodic mean-tail bounds

2026-10-24. **The explicit constants in both the
[global proposal](holographic_bulk_mean_tail_next_20261024.md) and the
[fixed-window supplement](holographic_bulk_mean_tail_window_bounds_20261024.md)
are valid upper bounds under the qualifications below.** The proposed
window constant 4 is conservative; its exact value is 1. The supplement's
fixed-window moment-gradient tail is indeed O(Z^-3). These are analytic
results, not a numerical tail certificate.

The [earlier quadrature review](holographic_bulk_mean_quadrature_review_20261024.md),
[actual collar profile](../scripts/holographic_bulk_collar_smear_transport.py),
[Dirichlet kernel](../scripts/holographic_bulk_regulated_quantum_ward.py),
[continuous legs](../scripts/holographic_bulk_continuum_collar.py),
[preparation](../scripts/holographic_bulk_continuum_preparation.py), and
[rectangular implementation](../scripts/holographic_bulk_mean_rectangular.py)
were inspected read only. Only this review file was written. No field
evaluation, numerical control, or high-precision run was performed.

**Exact profile and conventions.** Set R=Rc=.4, epsilon=.04,
N=sqrt(2pi), and use the original real cap-filtered heat sources f_b.
The implemented profile's exact mathematical counterpart is

```text
w(s)=exp(-s/epsilon)c(s)/(epsilon Z_w),
Z_w=integral_0^R exp(-s/epsilon)c(s) ds/epsilon,
c(s)=1 below R/2;
c(s)=1-10u^3+15u^4-6u^5, u=2s/R-1, on [R/2,R];
c(s)=0 above R.
```

Here c>=0 and c'<=0, so tau=-w'>=0. Integration by parts gives
integral s tau(s) ds=integral w(s) ds=1, since w(R)=0. No uncut
exponential, shifted wall, or delta profile is substituted. The original
f_b obeys 0<=f_b<=H_ell and m_b=||f_b||_1<=1. Fourier conventions are
fhat(p)=integral exp(-ip.X)f(X)d2X and inverse measure d2p/(2pi)^2.
All unmasked L2 norms below are plane norms. Tensor norms are Frobenius;
||grad A||_2^2 integrates sum_{k,i,j=1}^2 |partial_k A_ij|^2, including
both off-diagonal tensor entries.

**Fourier constants.** For z>R, a=z-R>0, the kernel gives exactly

```text
qhat_b(z,p)=N fhat_b(p) exp(-|p|z)
                      integral_0^R tau(s) sinh(|p|s)/|p| ds,
partial_z qhat_b=-|p| qhat_b,
|qhat_b|<=N m_b exp(-a|p|).
```

The quotient at p=0 is s. The last inequality uses
sinh(x)<=x exp(x) and integral s tau=1; differentiating that inequality
is unnecessary because the preceding derivative identity is exact.
For m spatial derivatives, or the needed mixed derivatives of total
order m, inversion and Plancherel give, after replacing m_b by 1,

```text
U_m,infinity=(m+1)!/[sqrt(2pi) a^(m+2)],
U_m,2=sqrt((2m+1)!)/(2a)^(m+1).
```

Indeed the radial integrals are integral p^(m+1)exp(-ap)dp and
integral p^(2m+1)exp(-2ap)dp; N^2/(2pi)=1 in the latter.
The full spatial derivative symbol has Frobenius norm |p|^m, so no
extra component-count factor occurs. Thus all proposed leg constants are
correct:

```text
Qinf=1/(sqrt(2pi)a^2),       Q2=1/(2a),
Vinf=sqrt(2/pi)/a^3,        V2=sqrt(3/8)/a^2,
Hinf=3sqrt(2/pi)/a^4,       H2=sqrt(15/8)/a^3.
```

V bounds either grad_X q or q_z; H bounds the spatial Hessian or
grad_X q_z. These are bounds, not sharp evaluations of the actual legs.

**Stress and its full spatial gradient.** The spatial preparation tensor
vanishes. Substituting L=sqrt(z)q into the original canonical stress
with mass squared -3/4 and coefficient -sqrt(2) gives the proposed A
exactly. For one real center write v=grad q, u=q_z, H=grad grad q,
h=grad q_z, and D(v)=v tensor v-I|v|^2/2. Then

```text
A_b=-sqrt(2) z D(v)+I/sqrt(2) [z u^2+q u-q^2/(2z)],
|D(v)|_F=|v|^2/sqrt(2),
|grad D(v)|_F=sqrt(2)|v||H|_F.

|A_b|_F <= z(|v|^2+u^2)+|q u|+q^2/(2z),
|grad A_b|_F <= 2z|v||H|_F+2z|u||h|
                +|u||v|+|q||h|+|q||v|/z.
```

Consequently the L2 product bounds per center are precisely
2z Vinf V2+Qinf V2+Qinf Q2/(2z) and
4z Vinf H2+Vinf V2+Qinf H2+Qinf V2/z. Summing with the original
positive weights j_b and J=sum j_b proves

```text
||A(z)||_2 <= a(z)
 = J [sqrt(3/pi) z/(z-R)^5 + sqrt(3)/(4sqrt(pi)(z-R)^4)
                          +1/(4sqrt(2pi) z (z-R)^3)],

||grad A(z)||_2 <= g(z)
 = J [2sqrt(15/pi) z/(z-R)^6
      +(2sqrt(3)+sqrt(15))/(4sqrt(pi)(z-R)^5)
      +sqrt(3)/(4sqrt(pi) z (z-R)^4)].
```

Here a(z) is the proposal's a_bound(z), distinct from the earlier
distance a=z-R. Replacing all leg L2 factors by their sup bounds proves
the supplement's pointwise constants without an additional hypothesis:

```text
sup_X |A(z,X)|_F <= a_inf(z)
 = J/pi [4z/(z-R)^6+1/(z-R)^5+1/(4z(z-R)^4)],

sup_X |grad A(z,X)|_F <= g_inf(z)
 = J/pi [24z/(z-R)^7+5/(z-R)^6+1/(z(z-R)^5)].
```

The continuum-center version uses its finite positive mass J and the same
triangle bounds. Keeping the exact source masses would permit the smaller
factor sum j_b m_b^2 (or its continuum integral). J is the mass of one
cap, not twice that mass and not a probability normalization.

An exact full real orthogonal change of basis
g_alpha=sum_b sqrt(j_b)V_balpha f_b preserves the summed quadratic
stress and its derivatives, since sum_alpha V_balpha V_calpha=delta_bc.
Individual modes need not be positive or have L1 norm at most one.
The center proof transfers through that identity; applying the unit-mass
leg bound independently to each mode does not. Truncation, nonorthogonality,
and arithmetic errors require separate control.

**Window derivative and finite-support norms.** Write
F(t)=expit(1/t-1/(1-t)), chi(X)=F((|X|-4)/2) on 4<|X|<6,
with the specified constant extensions. Put u=2t-1 and
x=2u/(1-u^2). Direct differentiation gives

```text
|F'(t)|=2(1+u^2)/(1-u^2)^2 / cosh(x)^2.
cosh(x)^2 >= 1+x^2 = (1+u^2)^2/(1-u^2)^2.
```

Thus |F'|<=2/(1+u^2)<=2, with equality at t=1/2. Dividing by
the transition width proves **Cchi=||grad chi||_infinity=1** exactly.
The proposal's exponential argument giving Cchi<=4 is also valid.

For c0=||chi||_2 and c1=||grad chi||_2, support and the sharp derivative
bound give c0<=6sqrt(pi), c1<=sqrt(20pi). There is a further simple
improvement for this particular symmetric, monotone transition:

```text
c1^2=pi integral_0^1 (4+2t)|F'(t)|^2 dt
    =5pi integral_0^1 |F'(t)|^2 dt
    <=10pi integral_0^1 |F'(t)| dt =10pi.
```

Hence c1<=sqrt(10pi) is also certified analytically. The supplement's
4sqrt(20pi) is safe but unnecessarily large. These c0,c1 are L2 norms,
not Cchi or extra Fourier-normalization factors.

Since 0<=chi<=1, the supplement's min(a,c0 a_inf) and
min(g,c0 g_inf)+c1 a_inf bounds are correct. A weakly stronger common
choice, requiring no new hypothesis, is

```text
h(z)=min(a(z),c0 a_inf(z)) >= ||chi A(z)||_2,
d(z)=min(g(z),c0 g_inf(z))+min(Cchi a(z),c1 a_inf(z))
                                      >= ||grad(chi A(z))||_2.
```

Each minimum combines two bounds on the same term. The product rule
supplies both terms in d; multiplication by chi does not commute with
the boundary Fourier projection.

**Moment tails and their rates.** Let P A=I tr(A)-A,
Q_chi^Z=chi kappa integral_0^Z z P A(z)dz, and
delta Q_chi=Q_chi^infinity-Q_chi^Z. For real nonzero kappa and Z>R,
P is a Frobenius isometry in two dimensions, so Minkowski gives

```text
||delta Q_chi||_2 <= |kappa| integral_Z^infinity z h(z) dz,
||grad delta Q_chi||_2 <= eta_Z
                     = |kappa| integral_Z^infinity z d(z) dz.
```

Using h=a and d=g+Cchi a recovers the original proposal. Its global
envelopes have a=O(z^-4), g=O(z^-5); the retained window-gradient
term gives only O(Z^-2) in that estimate. For chi=1 the derivative
term is absent and the unwindowed gradient tail is O(Z^-3).

For the fixed finite window, a_inf=O(z^-5) and g_inf=O(z^-6)
instead give both the moment and its gradient tail O(Z^-3), including
the mask derivative. For direct use without quadrature, with b=Z-R,

```text
M_inf(Z)=integral_Z^infinity z a_inf(z) dz
 = J/pi [7/(4b^3)+9R/(4b^4)+4R^2/(5b^5)],
G_inf(Z)=integral_Z^infinity z g_inf(z) dz
 = J/pi [15/(2b^4)+53R/(5b^5)+4R^2/b^6],

||delta Q_chi||_2 <= |kappa| c0 M_inf(Z),
eta_Z <= |kappa| [c0 G_inf(Z)+c1 M_inf(Z)].
```

These formulas use finite c0,c1, already supplied by this window; they
are not global-source L2 estimates. Their constants cannot be held fixed
in an arbitrary window exhaustion. In particular chi_lambda(X)=chi(X/lambda)
has c0_lambda=lambda c0, c1_lambda=c1 in two dimensions: not every
constant grows, but this family is still not a uniform joint radial/spatial
estimate. No source-support or extra decay assumption was introduced.

**Volume and boundary omissions.** Use the true nonperiodic retained
N_Z=integral_0^Z z||chi A(z)||_2 dz and D_Z=||grad Q_chi^Z||_2.
The radial window is reflection invariant, so the two reflected sources
have the same N_Z,D_Z and tail bounds. Write

```text
I_Z=integral_Z^infinity h(t)/t dt,
E_Z=integral_Z^infinity h(t) dt,
T_Z=2 integral_Z^infinity [h(t)/t] integral_Z^t z h(z) dz dt.

|delta V| <= |kappa| [2 N_Z I_Z+T_Z]
           <= |kappa| [2 N_Z I_Z+E_Z^2],
|delta C| <= (2 D_Z eta_Z+eta_Z^2)/(2|kappa|).
```

The mixed retained/tail rectangles use K(z,t)=z/t for z<=Z<t.
T_Z is exactly the double integral of K h(z)h(t) over the tail square;
K<=1 proves T_Z<=E_Z^2. Thus the proposal's volume bound has the
correct factors and counts the tail square once. Retaining T_Z is a
simple improvement with no new source hypothesis. For the boundary form,
||Pi(p)||_F=1 for p!=0 and Plancherel give
|C(U,V)|<=||grad U||_2||grad V||_2/(2|kappa|); expansion into the
two mixed terms and the tail/tail term proves the displayed bound.

If an explicit envelope h(t)<=c t^-beta holds for every t>=Z, beta>1,
then direct triangle integration further gives

```text
T_Z <= c^2 Z^(2-2beta)/[beta(beta-1)].
```

This constant is exact for that power envelope: beta=4 gives 1/12
instead of the squared-integral coefficient 1/9; beta=5 gives 1/20
instead of 1/16. A mere asymptotic is insufficient. Such an envelope
is available here by replacing t/(t-R) by Z/(Z-R) in t^4 a(t),
or in t^5 c0 a_inf(t), respectively. Replacing a sharper rational
envelope by a power envelope need not improve its numerical bound.

**Normalization and implemented fields.** `CollarWeight.normalization`
is a quadrature approximation Zhat_w, not the exact Z_w. With exact
integration thereafter, its profile is rho w, rho=Z_w/Zhat_w:
legs scale by rho, stresses and moments by rho^2, and the quadratic
response by rho^4. For example, a proven |rho-1|<=delta_norm permits
leg envelopes multiplied by 1+delta_norm and stress envelopes by
(1+delta_norm)^2. Quadrature of base() returning one with its own
normalizing rule does not bound this discrepancy.

There is also separate radial-kernel quadrature. In exact arithmetic
its positive atomic measure mu_n tauhat(s_n), supported in [0,R],
obeys the same Fourier argument with
M1hat=sum_n mu_n s_n tauhat(s_n) replacing 1; the stress envelopes
then acquire M1hat^2. This bounds that approximate continuum kernel,
not its difference from the intended kernel. Cap-transform errors,
finite momentum bandwidth, periodic sampling, mode arithmetic, and
norm/integration errors remain separate. Continuum inversion/Plancherel
constants cannot simply be applied to a finite FFT sum.

**Fixed-box obstruction.** For an exact normalized kernel sampled on a
fixed scalar square of side L, the surviving scalar zero coefficient is

```text
c_b=N fhat_b(0)/L^2 > 0,
q_b^L(z,X) -> c_b,
A_ij^L(z,X) = -delta_ij sum_b j_b c_b^2/(2sqrt(2) z)+o(z^-1).
```

This verifies the proposed sign and coefficient. Write c_b rather than
q_b(0): the scalar boundary value q_b(z=0) is zero, while this is a
momentum-zero coefficient. Numerical normalization/kernel quadrature
changes the coefficient as above but does not remove the obstruction.
All-mode orthogonal rotation preserves sum j_b c_b^2 even if some modes
have vanishing mean.

The z-weighted moment therefore diverges linearly at fixed L, including
after multiplication by a fixed nonzero window. Its window-gradient
term also diverges for this smooth compact mask. The zero entry of the
p^2-weighted boundary form being zero does not cancel this effect:
masking a spatial constant produces nonzero Fourier frequencies.
A periodic continuation has no finite whole-plane L2 norm in the first
place. A torus norm or cropped norm does not repair the wrong radial
tail. Deleting the scalar zero mode changes the prescribed source.
Nonperiodic fields, or separately justified joint box/radial limits,
remain necessary, as already identified in the earlier review.

**Remaining issue.** The analytic inequalities above are established,
but no rigorous upper values for the true retained N_Z,D_Z, their
implemented-field errors, or the continuum-center quadrature error have
been supplied by this review. Saved periodic-grid norms may be used in
a clearly conditional feasibility calculation only. For example an
interior bound e(z)>=||chi(A-A_approx)(z)||_2 would justify
N_Z<=N_Z,approx+integral_0^Z z e(z)dz, and a controlled moment-gradient
error epsilon_D would justify D_Z<=D_Z,approx+epsilon_D; the numerical
norm integrations themselves also need bounds. Fixed-window radial
control does not bound spatial exhaustion. Numerical usefulness and
that remaining certification work are left to the parent as requested.
