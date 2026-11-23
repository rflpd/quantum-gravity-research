# Actual-cap compact interaction through angular Sobolev regularity

2026-10-28. Working derivation under two independent internal challenges.
This addresses the assembled Gaussian MATTER-VERTEX functional in the
fixed prepared state. It is not the complete selected graviton diagram,
endpoint rows, physical E/L value, surface term or full entropy.

## CS1. A finite angular average, without a uniform fixed-angle claim

Keep the original source, radial weight, heat Gaussian and cap filter.
Write F_c(x,y,z)=tau(z) f_c(x,y), where here tau=-w' is the PREPARATION
weight, not the gravitational trace. Let a=tan(pi/8),
P=(a^2-x^2-y^2-z^2)^2+4a^2 y^2 and N^2=P/(4a^2 z^2).
The exact optical source is Q_c,theta=sqrt(2pi)(Nz)^(5/2)F_c.
Since dV_E=N^3 dtheta dmu_opt=z^-3 dx dy dz,

```text
I0(c)=integral dtheta ||Q_c,theta||_L2(opt)^2
     =pi/(2a^2) integral P |F_c|^2 dx dy dz.             (CS1)
```

The optical spatial gradient is the projection orthogonal to the
Euclidean angular Killing direction. Consequently
|grad_opt Q|^2<=N^2|dQ|_gE^2=P|grad_xyz Q|^2/(4a^2).
In this formula Q as a function of (x,y,z) is
sqrt(2pi)(2a)^(-5/2)P^(5/4)F_c. Thus

```text
integral dtheta ||grad_opt Q_c,theta||_2^2
 <= pi/(8a^4) integral |P grad F_c+(5/4)F_c grad P|^2 dx dy dz.
                                                               (CS2)
```

All terms have polynomial weights and Gaussian decay in x,y, compact
radial support, and finite weak first derivatives. The original C2 w
gives tau in C1; its support joins introduce no delta into this first
derivative. The cap filter is smooth with bounded derivatives and the
gap is retained. The bound is uniform for centers in the original
compact center set. The degeneracy P=0 causes no inverse weight in
CS2; the source vanishes near the preparation gap there. Chart-exceptional
angles are measure zero, not independently assigned boundary rows.
Define I_half1(c) by the right sides of CS1 and CS2; it is finite.

For any fixed0<s<1/2 the odd extension across v=0 satisfies
||Q_odd||_H^s(H2)<=C_s ||Q||_H1(half H2) on the common compact support.
For an explicit jump check, the cross-boundary part of its Gagliardo
seminorm is bounded by C_s integral_0^V v^(-2s)||Q(v,.)||_L2u^2 dv.
The vector-valued one-dimensional H1 trace bound controls the supremum
of this L2u norm; the integral converges exactly for s<1/2. Same-side
terms are bounded by ordinary H1 extension on the fixed rectangle.
Smooth local geometry transfers this estimate to the optical half-plane.
This does NOT grant the forbidden H^(1/2) domain to a nonzero trace.

With the inherited odd/Dirichlet realization h^2=-Delta_opt-1/4,

```text
Is(c)=integral dtheta ||Q_c,theta||_(H_D^s)^2
              <= C_s I_half1(c) < infinity.             (CS3)
```

Here H_D^s uses1+h^2; its graph norm is the odd elliptic Sobolev norm.
The bound is for the angular integral, not a uniform fixed-angle norm.
Center differences obey the same estimate, since differentiating the
heat Gaussian in its center adds only finite polynomial moments.
For finite-variation J, integral |dJ(c)| Is(c) is therefore finite and
the paired center quadratures converge in this stronger topology too.

## CS2. Fractional scalar jets, including the conformal boundary

The original high-frequency resolved scalar leg is
u_epsilon(r)=exp(i epsilon r h)1_[1,infinity)(h)Q/(2h), optionally with
the original B_d(h) or C_d(h) thermal multiplier on one leg. These
multipliers are uniformly bounded at h>=1 in the original angle range.
Thus u is in H_D^(1+s), and u_t, grad_opt u are locally H^s, bounded
by C||Q||_H_D^s, uniformly in real r and endpoint angles. The physical
scalar is phi=N^(-1/2)u; keep the MINIMAL stress and its original time
jet sign, not a conformally improved stress.

Let B be any fixed CLOSED optical rectangle0<=v<=V, |u_coord|<=U.
Use a smooth even radial cutoff and a larger lateral cutoff. For a
smooth odd scalar f with zero trace, f(v,y)/v=integral_0^1 f_v(theta v,y)
dtheta. On the full flat chart, positive fractional Sobolev norms obey
||g(theta v,y)||_H^s<=theta^(-1/2)||g||_H^s for0<theta<=1, by Fourier
change of variables. Minkowski therefore gives

```text
||f/v||_H^s(B) <= C ||f||_H_D^(1+s)(B_larger).          (CS4)
```

Local cutoffs preserve oddness; their derivatives are included. Smooth
odd spectral approximants and the bounded operator estimate pass CS4
to the closed realization. Both coth(v)-1/v and csch(v)-1/v are smooth
at zero, so the same estimate controls coth(v)u and N u. This is not
a Hardy claim for the unevolved Q, whose trace need not vanish.

The two-dimensional fractional Sobolev embedding gives H^s into
L^p, p=2/(1-s). The primary statement is Theorem6.5 of
[Di Nezza--Palatucci--Valdinoci](https://arxiv.org/abs/1104.4345v3);
Lemma5.2 gives the bounded even fractional extension used in local charts.
The paper is archived locally. CS3 and the odd-source jump estimate are
derived here, not attributed to an extension theorem for zero traces.

Low-frequency thermal legs are taken in the SAME local spectral-kernel
limit as CF10--12. On B times the fixed source rectangle, that kernel
and its first derivatives are O(p_frequency^2); one Bose factor and one
covariance factor remove two powers. Its odd boundary value is zero,
so the mean-value theorem also bounds the quotient by v. The omitted
band0<p_frequency<mu is O(mu) for all required local jets. Without the
Bose factor it is smaller. These local limits need not be global L2
vectors. Combining them with the high-frequency estimate proves that
the resolved jets u_t, grad_opt u+(coth(v)/2)u e_v, and N u all belong
to L^p(B), uniformly in real propagation time and endpoint angles.

## CS3. The compact metric norm can be finite Lq rather than C0

In the static physical frame, dV=N^3 dt dmu_opt. The scalar derivative
jets have factor N^(-3/2); the mass term after this volume cancellation
is m^2 N^2 u_A u_B. Thus every component of the full minimal stress
form is a product of the jets just controlled, paired with the physical
metric components H_hat. No derivative of H, boundary integration by
parts, new counterterm or change to the negative scalar mass is made.
Holder with p=2/(1-s), q=1/s gives1/q+2/p=1 and

```text
|V_H(u_A,u_B)| <= C_B ||H_hat||_Lq(B)
                     ||Q_A||_H_D^s ||Q_B||_H_D^s.      (CS5)
```

Retain the original covariance1/(2h) on EACH leg, both Wick assignments,
the canonical vertex coefficient, endpoint ordering and both internal
branches. At common finite regulators the established divided-difference
identity CF4 applies before any bounds. Its real-time version CF13--14,
with the angular Cauchy--Schwarz bound (integral||Q||_H_D^s)^2<=2pi Is,
now yields

```text
Mq(H)=integral_R exp(-|t|)||H_hat(t)||_Lq(B,dmu_opt) dt,
|F_B[H]| <= C_(B,s,gap) Mq(H) integral |dJ(c)| Is(c).   (CS6)
```

First identify this with the old functional on smooth real metric tests
compactly supported away from v=0: use its SAME spectral/Fourier limits
and ordered finite-regulator identity. The high spectral tails converge
in the angular H_D^s norm by CS3 and dominated convergence. The low
band error is at most C mu Mq(H) integral |dJ|Is by the local first-jet
bound and Holder. No separate bare trunk limit is asserted.
Smooth compact metric tests are dense in this weighted L1_t Lq_B norm
(q finite). Remove their v=0 and time cutoffs by norm convergence and
then mollify on compact interior sets. Consequently CS6 defines a
unique continuous extension including the CLOSED optical rectangle.
The action is still the combined matter-vertex functional, with the
original time orientations; a nonsmooth metric is not evaluated at an
independently assigned imaginary time.

## CS4. The existing weak cap estimate supplies exactly this norm

Fix0<sigma<eta<sqrt(5)-2 and set r=6/(3-2sigma)>2. Choose

```text
1/r = 1/2-sigma/3 < s < 1/2,       q=1/s < r.          (CS7)
```

On B, A=cosh(v)cosh(u_coord) is bounded and
D=A+cosh(t) is comparable to exp(|t|). The exact coordinate map has
z=a sinh(v)/D and positive Jacobian

```text
dT dx dz = J dt dmu_opt,      J=(a/D)^3.               (CS8)
```

The physical frame boost obeys ||Lambda||<=2A uniformly in t on B.
For a tensor satisfying |q_P|<=C_a z^(1/2)|v_field|, define
f(t)^r=integral_B |v_field|^r J dmu_opt. Holder on each optical slice,
using finite volume of B and q<r, gives

```text
||H_hat(t)||_Lq(B) <= C_B exp[(3/r-1/2)|t|] f(t),
Mq(H) <= C_B integral exp(-sigma|t|)f(t)dt
      <= C_(B,sigma) ||v_field||_Lr(dT dx dz)
      <= C_(B,sigma) ||Ext(v_field)||_H^sigma(R3).      (CS9)
```

In the first line use z^(1/2)<=C_B exp(-|t|/2) and
J^(-1/r)<=C_B exp(3|t|/r). The time Holder exponent r/(r-1) is finite
and sigma>0 makes its exponential integrable. There is no lower bound
on v or z in this proof, and no replacement of an optical time slice
by a constant Poincare-time slice. CS8 handles the full change of
variables. Both signed time pullbacks give this bound; their values
and orientations are not identified with each other.

The actual cap is the sum of a, gamma, full trace, the finite Q_app,
and the two weak pieces -D(LQ_app) and r_hom. The weak pieces obey
CS9 by the already proved normalized H^sigma estimates. The other
four have bounded Poincare-frame values, also for source differences:
a is chiral with H_x^1 coefficients; gamma and full trace satisfy
the uniform slice bounds in the reviewed lift argument. For Q_app,
the finite profiles are bounded through r_front=T/z=1, with positive
fractional front powers. At large r_front their largest power is n+1,
giving z^(3+n)r_front^(n+1)=z^2 T^(n+1); lower powers and finite logs
are bounded on the wedge as well. The boundary repairs have positive
rho=z/T powers and positive total degree. Finite H_x^1 coefficient
norms bound x pointwise. Thus Q_app is bounded; its first front
derivative need not be square integrable. Since the boost is bounded
on B, each bounded piece has finite Mq. The same estimates control
differences in the reviewed source-preserving coefficient topology.

## CS5. Combined metric domain and physical scope

Take a fixed smooth optical spatial partition equal to one on the
closed compact region excluded by FD17. Use CS6 for this piece and
the frozen TD8 weighted tail bound for its complement. Both agree
with the same original smooth compact-tested functional on overlap.
The actual cap and its source-preserving approximants are Cauchy in
the sum of these two norms by CS9 and the reviewed lift assembly.
Bounded pieces admit ordinary dominated smooth approximations, and
the normalized weak pieces admit H^sigma approximation. Alternatively
weighted-Lebesgue density in the two overlapping norms gives common
compact smooth metric approximants after cutoffs and mollification.
Their limits are independent of that approximation. A different fixed
partition has compact overlap, where the two constructions already
agree, and therefore gives the same limit.

This gives a route to a well-defined assembled Gaussian matter-vertex
pairing with the actual homogeneous b-cap, keeping the original source,
both scalar ends, the contour identification and both time banks.
It neither produces a numerical value nor supplies the remaining ordered
endpoint/geodesic rows, normalization/reference contacts, physical current,
EH/GHY/RT and edge terms, state dictionary or single-real-scalar matter
correction. The entire entropy objective remains incomplete. Independent
review must confirm the source, boundary-jet and metric-domain steps
before this working argument is promoted to an accepted checkpoint.
