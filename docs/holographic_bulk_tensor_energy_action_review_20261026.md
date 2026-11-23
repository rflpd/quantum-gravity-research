# Full harmonic tensor energy: action and evolution review

2026-10-26, bounded interval ending 10:50:12 UTC. Core saved at 10:39 UTC;
final review completed before the requested early handoff. Only this new file is edited. The original action,
source, charged sector, reflecting traces and regulators are unchanged.

**Core conclusion:** the proposed positive component energy cannot obey a
uniform finite-time propagation bound on all compact smooth six-component
harmonic Cauchy data. An exact null-transport ansatz and the hypothetical
bound itself give a contradiction. This does **not** disprove the restricted
bound on differences of the actual Euclidean-cap approximants in FD22.

## 1. Equation and the norm being tested

Use the full equations T3 and reflecting traces T4 in
[the reflecting-domain review](holographic_bulk_reflecting_tensor_domain_review_20261025.md),
and FD21--22 in [the finite-fold domain review](holographic_bulk_finite_fold_domain_review_20261026.md).
Set q=z^2 h, eta=diag(-1,1), and

```text
y=(a,b,V_t,V_x,T,U),
A_tt=A_xx=a, A_tx=b,
q_tt=a-T/2, q_xx=a+T/2, q_tx=b, q_zi=V_i, q_zz=U.

L y := y_tt-y_xx-y_zz+z^-1 y_z
       +z^-1(B_t y_t+B_x y_x)+z^-2 M y=0,
M=diag(0,0,3,3,4,4).                                      (TE1)
```

The nonzero matrix entries, with indices ordered as y above, are

```text
B_t: (a,Vt)=2, (b,Vx)=2, (Vt,a)=2, (Vt,T)=-1,
     (Vt,U)=2, (Vx,b)=2, (T,Vt)=-4, (U,Vt)=4;
B_x: (a,Vx)=2, (b,Vt)=2, (Vt,b)=-2, (Vx,a)=-2,
     (Vx,T)=-1, (Vx,U)=2, (T,Vx)=4, (U,Vx)=-4.              (TE2)
```

The frame Frobenius norm is y^* H y with
H=diag(2,2,2,2,1/2,1). All fixed positive component conventions are
equivalent to this norm. Write

```text
E_t(y)=int dx dz [z^-1 (|y_t|_H^2+|y_x|_H^2+|y_z|_H^2)
                         +z^-3 |y|_H^2].                  (TE3)
```

No F(h)=0 equation or TT projection has been imposed.

## 2. Exact transport and a compact approximate solution

Choose the phase x-t, so rays move towards increasing x at constant z.
The opposite phase t+x used in the parent's diagnostics is equivalent.
Put

```text
N=(B_x-B_t)/2,
A(t,x,z)=exp[(t/z)N] e chi(x-t) chi_z(z),
y_lambda=lambda^-1 exp[i lambda(x-t)] A(t,x,z).             (TE4)
```

Here chi and chi_z are smooth and compact; chi_z is supported in
[z0,(1+eta)z0], with fixed eta>0. Direct substitution gives

```text
(partial_t+partial_x)A=z^-1 N A,
L y_lambda=lambda^-1 exp[i lambda(x-t)] L A.               (TE5)
```

Thus the lambda^2 and lambda terms vanish **exactly**. For each fixed
z0>0 and finite T, every coefficient and derivative in L A is bounded on
the moving compact support, so

```text
int_0^T ||L y_lambda(s)||_(L2(z^-1 dx dz;H)) ds
                                      <= C_(z0,T)/lambda. (TE6)
```

No uniformity in z0 is needed or claimed in (TE6). The order of limits is
lambda to infinity at fixed z0, followed by z0 to zero. The ansatz is zero
near the AdS boundary and radial infinity at every finite time, so it
satisfies T4 and introduces no horizon data.

Direct exact matrix algebra gives rank(N^j)=4,3,2,1,0 for j=1,...,5.
For example e=e_U gives

```text
exp[tau N]e_U=(tau^2,-tau^2,-tau,tau,0,1),
|exp[tau N]e_U|_H^2=1+4 tau^2+4 tau^4.                    (TE7)
```

The potential M and radial amplitude derivatives remain in the residual;
they have not been dropped from the exact equation.

## 3. Why a universal FD22 bound is impossible

Suppose the SAME reflecting homogeneous evolution U(t) exists and obeys
E_t <= C_T E_0 uniformly on all compact smooth data. The stationary equation
then gives, by Duhamel and Minkowski,

```text
E_t(w)^(1/2) <= sqrt(C_T) int_0^t ||f(s)||_(L2(z^-1;H)) ds (TE8)
```

for the zero-data solution Lw=f. This uses the hypothetical estimate only
on velocity data (0,f(s)); those data are compact smooth in this argument.
It is not an independent assumption of an inhomogeneous energy theorem.
Equivalently, integrate the same compact reflecting causal solution over
its source time. Standard time smoothing can make the endpoints smooth.

Let u_lambda be the exact reflecting solution with the Cauchy data of
y_lambda. Equation (TE8), applied to u_lambda-y_lambda, makes their energy
norm difference O_(z0,T)(lambda^-1). On the other hand,

```text
lim_(lambda->infty) E_t(y_lambda)
 =2 int dx dz z^-1 |exp[(t/z)N]e|_H^2 |chi(x-t)chi_z(z)|^2. (TE9)
```

For e_U, the ratio of this limit at t=T to its value at t=0 is at least
1+4[T/((1+eta)z0)]^2+4[T/((1+eta)z0)]^4. Choosing z0 sufficiently small
contradicts any proposed C_T at every fixed T>0. Real data suffice: the
real and imaginary parts obey the same bound and their energies add.

This is a contradiction to the universal estimate, not a claimed new
existence theorem. It uses no unproved uniform wavepacket error estimate:
the assumed propagation bound controls the explicitly computed residual.
If the same reflecting evolution did not exist for these data, the proposed
universal statement would already fail at existence. The compact-kernel
construction supplies the intended reflecting solution concept.

The parent's e_a polarization for the opposite-moving ray gives the
stronger limiting amplification
1+2(T/z)^2+4(T/z)^4+2(T/z)^6+(T/z)^8/2. The same residual argument applies.
Neither this polynomial nor (TE7) is asserted to be an exact finite-frequency
solution. Compact support of the *approximate* field does not imply compact
support of the exact reflected field for arbitrary times; (TE8) controls
their difference globally under the assumed estimate, including reflection.

## 4. Initial harmonic gauge is a separate restriction

The exact covariant components of F(h), in these variables, are

```text
F_t=-a_t+b_x+(V_t)_z-3V_t/z-U_t/2,
F_x=-b_t+a_x+(V_x)_z-3V_x/z-U_x/2,
F_z=-(V_t)_t+(V_x)_x+(U_z-T_z)/2+(T-2U)/z.               (TE10)
```

For the phase x-t, the principal constraint is
a+b=0, U=0, V_t+V_x=0. It is preserved by N. A growing polarization in
this principal constraint space is

```text
exp[tau N] e_T=(-tau^2/2,tau^2/2,tau/2,-tau/2,1,0),
|exp[tau N] e_T|_H^2=tau^4+tau^2+1/2.                  (TE11)
```

For the normalized ansatz (TE4), its exact initial F is
O_(z0)(lambda^-1), with compact support. It can be set to zero exactly
without changing the initial field: add to the initial velocities
delta a_t=F_t, delta b_t=F_x, delta(V_t)_t=F_z, and leave all other
velocities unchanged. Equation (TE10) verifies this correction directly.
Its initial energy tends to zero at fixed z0. No normal derivative of F
has been set to zero, and no Einstein constraint has been removed.

This strengthens the diagnostic: the leading growing polarization is not
excluded merely by initial F=0, and exactly compatible initial data lie
arbitrarily close in the energy norm. Under the hypothesized **universal**
bound, the correction also stays small and the contradiction still applies.
It does NOT by itself prove a new contradiction from an estimate assumed
only on the F=0 subspace: (TE8) uses arbitrary velocity source data, which
need not satisfy that constraint. This logical distinction is retained.

The actual cap has F(h)|Sigma=0 but generally nonzero normal derivative of
F, fixed by its original source constraints. Replacing that statement by
F=0 throughout evolution would change the prepared response. The argument
does not impose such a replacement.

## 5. What the original quadratic action does conserve

The contraction in the harmonic action is trace reversed, rather than the
positive H. For real fields define the constant symmetric matrix K by

```text
y^t K y=q_ab q^ab-(tr q)^2/2
       =2a^2-2b^2-2V_t^2+2V_x^2+U^2/2-T U,

K=diag(2,-2,-2,2,0,1/2), with K_(T,U)=K_(U,T)=-1/2.
K B_t=-(K B_t)^t,  K B_x=-(K B_x)^t,  K M=(K M)^t.       (TE12)
```

K has signature (3,3). With E_H=S P/2 and the unchanged positive source
half-vertex, the Lorentzian bulk quadratic action is

```text
I_H^(2)=-<h,E_H h>/(4kappa)=-<h,S P h>/(8kappa).
I_source=+<h,J>/2  => E_H h=kappa J.                    (TE13)
```

Integration by parts on common smooth fields writes I_H^(2) as
(4kappa)^-1 times the integral of

```text
ell=(1/(2z)) [ y_t^t K y_t-y_x^t K y_x-y_z^t K y_z
              -z^-2 y^t K M y
              -z^-1 y^t K B_t y_t-z^-1 y^t K B_x y_x ]. (TE14)
```

The Euler equation of (TE14) is z^-1 K L y=0. Its time-translation
Noether energy, with the same overall factor (4kappa)^-1 suppressed, is

```text
E_K=(1/2) int dx dz z^-1 [ y_t^t K y_t+y_x^t K y_x
               +y_z^t K y_z+z^-2 y^t K M y
               +z^-1 y^t K B_x y_x ].                  (TE15)
```

The time-connection term cancels in the Legendre transform. Differentiating
(TE15), using (TE1), and integrating the x cross-term by parts verifies
conservation up to the boundary flux. Conservation holds for smooth
solutions for which that flux vanishes; no new global energy-domain theorem
is smuggled into this statement. At finite faces retain the corresponding
action boundary terms. No RT restriction or change to the EH/GHY/joint
polarization is being made in this whole-slice calculation.

This is an indefinite auxiliary harmonic energy, not a positive physical
graviton norm. The parent instead displays the simpler Lorentz contraction
G; both G and K are preserved by the null transport, since the trace is
preserved as well. Neither controls (TE3). In particular B_t has real
eigenvalues 4,-4,2,-2,0,0; it cannot be skew-adjoint for any constant
positive inner product. More generally, the counterexample rules out any
conserved or finite-time bounded norm uniformly equivalent to (TE3) on
all six-component data. A norm with additional boundary weights or
derivatives is not excluded, but it would need its own estimate.

## 6. Actual-source consequence and accepted parent receipt

**Reject the universal propagation shortcut; leave the actual cap question
open.** FD22 as written in the domain review is restricted to differences
of the original cap approximants. The compact oscillatory data above have
not been shown to lie in that preparation range. Its Euclidean regularity,
bank correlations and source-forced boundary coefficients may support a
stronger initial norm or a direct real-time bound. Initial Y2 control alone
does not establish either statement. Conversely this calculation does not
show divergence of the actual response or failure of its Lq criterion.

The smallest remaining application-specific obligation is an estimate for
the **same** prepared-source difference map into the previously identified
compact-region metric norm plus the finite-fold tail norm. One can instead
prove a reflecting evolution bound with an explicitly stronger weighted
initial norm and show that the actual cap approximants converge in it.
An ordinary higher-derivative norm cannot be declared sufficient just from
this diagnostic; the near-boundary transport loss must be controlled. No
new boundary condition, source subtraction, TT truncation or replacement
of the homogeneous cap by the sourced mean is justified here.

Accepted input:
[parent tensor-energy argument](holographic_bulk_tensor_energy_argument_20261026.md),
TE1--TE5 and its stated scope, SHA256

```text
672b3a1b69c05fdde69d6e75afa711cdfe4dc889caa32f788462b7c2b5fbb8f7
```

Its matrices agree with (TE2), its opposite null direction explains the
sign difference in (TE4), and its transported positive and indefinite
norms agree with direct exact algebra. No parent correction is required.
The parent reports six mechanical checks including a direct Christoffel
derivation of the tensor PDE. Those checks were not rerun here; this review
performed its own small exact matrix calculations and the residual argument.
No numerical source or continuum claim follows from the mechanical checks.

## Operational receipt

AGENTS.md, AGENT_HANDOFF.md and docs/RESEARCH_STATE.md were read. Live guard
checks at 10:35:27, 10:36:33 and 10:39:05 UTC reported 71%; checks at
10:40:22, 10:41:36 and 10:43:41 reported 70%, above the 35% stop threshold.
The 10:36:33--10:39:05 and 10:41:36--10:43:41 composition intervals exceeded
the requested two-minute cadence; they are recorded rather than described
as compliant. Final live check at 10:44:33 UTC reported 69% remaining,
decision continue. All fifteen equation labels are unique, code fences
are balanced, local links resolve, and the accepted parent hash is unchanged.
No agents, new scripts, numerical campaign, frozen edits or source changes.
