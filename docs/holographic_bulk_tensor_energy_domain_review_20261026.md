# Actual prepared tensor: energy-domain audit

2026-10-26. Bounded independent review. Only this file is edited.

**Decision.** The full positive component estimate cannot be imported from
scalar or physical-sector results. The parent's exact null-transport
diagnostic is consistent with T3; the action review's hypothetical-bound
argument excludes a universal six-component energy estimate. This does
not exclude the original prepared cap. A concrete partial result is proved
below: its full scalar trace has a continuous reflecting energy evolution
and belongs to the finite-fold L6 tail class. The remaining tracefree
prepared response requires a range-specific estimate, stated explicitly
below. No such estimate for all five remaining components is claimed.

## 1. Inputs and the distinction that matters

The full equations and inherited slow-trace conditions are
[T3--T4, lines 73--128](holographic_bulk_reflecting_tensor_domain_review_20261025.md).
The actual data are the sum of the two original ordered metric banks,
with the SAME completed source K_E=sqrt(2)S(L,L)-P, P included once:
[AF1--AF2, lines 10--48](holographic_bulk_assembled_fold_domain_20261026.md).
Those bounds give weighted H^(7/2) value and H^(5/2) normal derivative,
and convergence of globally recombined compact source approximants.
They do not assert that a separately masked bank has these norms.

Write q_ab=z^2 h_ab in the fixed Poincare orthonormal frame. The energy
weights controlled initially are

```text
E_0(q) = int dx dz { z^-1(|q_T|^2+|q_x|^2+|q_z|^2)
                                      +z^-3|q|^2 }.          (TD1)
```

The lapse and frame-connection conversion from the normal jet is included
in [D11, lines 234--249](holographic_bulk_actual_prepared_domain_review_20261025.md).
Higher *geometric* Sobolev regularity differentiates with z partial_x and
z partial_z. It is not a bound on arbitrary inverse powers of z times
ordinary derivatives, nor membership in every power of a reflecting
Lorentzian generator.

The full source is nonzero in the initial strip even though P is zero
there. The locally Wick-analytic sourced mean and the homogeneous cap
have the same first jets, not the same equation. This is already fixed by
[D12--D17, lines 251--416](holographic_bulk_actual_prepared_domain_review_20261025.md)
and [CB7--CB8](holographic_bulk_continued_cap_argument_20261025.md).
No sourced analytic continuation is substituted for the cap here.

## 2. Parent diagnostic: accepted with its exact scope

Reviewed parent version:
`holographic_bulk_tensor_energy_argument_20261026.md`, SHA256
`672b3a1b69c05fdde69d6e75afa711cdfe4dc889caa32f788462b7c2b5fbb8f7`.
TE1 follows componentwise from T3. Its positive and indefinite component
norms are different; TE3--TE5 describe leading transport, not an exact
solution of the full equation. The distinction in the parent's text is
essential and correct.

The companion [action review, TE4--TE9](holographic_bulk_tensor_energy_action_review_20261026.md)
adds a valid contradiction argument: assume a universal homogeneous
bound; use that same bound on compact velocity forcing in Duhamel; take
frequency to infinity at fixed radial support before moving the support
to z=0. The residual is O(1/frequency) in the required forcing norm for
each fixed support. No uniform geometric-optics error estimate in z is
being assumed. This excludes the universal bound if the stipulated
reflecting evolution exists. It is not a counterexample within the
original correlated preparation range. In particular the arbitrary
polarization is not identified with the actual constraints of that range.

## 3. An actual-source sector which does propagate

Let tau=tr_g h=-q_TT+q_xx+q_zz. The parallel trace decomposition is exact:

```text
h=h_tf+(g/3)tau,
P=-Box_tensor-2+2g tr,
P((g/3)tau)=(g/3)(-Box_scalar+4)tau.                    (TD2)
```

Thus the trace of the original homogeneous cap obeys the closed scalar
equation (D+4)tau=0. This is a projection of that same cap, not a replacement
of its source by a scalar model. In ordinary Poincare coordinates set
u=z^(-1/2)tau. Direct substitution gives

```text
u_TT+K_tau u=0,
K_tau=-partial_x^2-partial_z^2+19/(4z^2),
a_tau(u)=int (|u_x|^2+|u_z|^2+19|u|^2/(4z^2)) dx dz.    (TD3)
```

On compact smooth data, integration by parts gives exactly

```text
a_tau(u)=int [z^-1(|tau_x|^2+|tau_z|^2)
                                      +4z^-3|tau|^2],
||u_T||_2^2=int z^-1|tau_T|^2,
E_tau=(||u_T||_2^2+a_tau(u))/2.                          (TD4)
```

Use the Friedrichs realization of K_tau on the half-plane. Its fast
indicial branch is u~z^(1/2+sqrt(5)), precisely the trace slow-mode
exclusion of T4. The closed form admits general finite-form data; it
does not require that every such datum possess a pointwise homogeneous
Frobenius expansion at the initial corner.

Spectral calculus conserves TD4, first for compact data and then in the
homogeneous energy completion. This last qualification matters: TD1
does not by itself control the unweighted L2 norm of u at radial infinity.
Use the completion in a_tau^(1/2), with velocity in L2, rather than adding
an unjustified global L2(u) hypothesis. The potential term controls the
local representative and the original weighted norm of tau.

TD1 bounds TD4 for the actual trace and differences of the original
compact source approximants. Hence they converge in this scalar energy
space uniformly on bounded Poincare time intervals. The trace of their
compact-tested cap limit is the same scalar solution: trace is a parallel
algebraic operation, the compact kernels obey TD2, and the Friedrichs
solution is unique in this energy completion. This uses the existing
compact cap dictionary, not a new cap prescription.

On a finite slab the result controls

```text
int dT dx dz [z^-3 |tau|^2+z^-1 |partial_(T,x,z)tau|^2]
                                      <= C T0 E_tau(0). (TD5)
```

To apply the complete-H3 Sobolev inequality, multiply by smooth cutoffs
equal to one on the interval wedge, with z bounded above and time supported
inside a larger finite slab. A time-cutoff derivative costs z^-1|tau|^2,
bounded by C z^-3|tau|^2 on this radial support. All other cutoff costs
are controlled as well. TD5 is therefore the positive Riemannian H1
bound for the frame components of (g/3)tau, and implies

```text
||(g/3)tau||_(L6(D_R; positive Poincare frame))
                                      <= C_a E_tau(0)^(1/2). (TD6)
```

The same estimate holds for approximant differences. In particular the
actual trace component satisfies the *tail* Lq criterion of FD20 with
q=6. This is not a positivity assertion about the gravitational action,
nor a proof of the complete compact-region interaction or edge limit.

## 4. Boundary compatibility: what the actual bounds do not imply

A useful scalar domain check is tau_0=z^2 a(x)chi(z), smoothly cut off in
x and at large z. Then u_0=z^(3/2)a chi has finite TD3 form, while
K_tau u_0 has leading 4 z^(-1/2)a and is not L2 at z=0. Consequently
finite weighted geometric Sobolev regularity can coexist with failure
of the generator's operator domain. This is a domain example, NOT a
claim that the actual initial trace has this nonzero coefficient.

The actual preparation's lower-end affine term is retained. Where its
coefficient B_c is present on the Euclidean preparation cap, the forced
trace particular is +kappa B_c z^2; see
[D20, lines 420--440](holographic_bulk_actual_prepared_domain_review_20261025.md).
It cannot be removed by taking each compact approximant's homogeneous
boundary coefficient first. Nor can its cap coefficient be assumed
nonzero on the initial surface, where the preparation density vanishes.
The form argument above avoids both mistakes. For the coupled tracefree
blocks, repeated application of the homogeneous generator requires a
separate corner/compatibility proof.

An available primary tensor theorem is not an automatic solution:
[Enciso--Kamran, equations 4.2, 5.6, 8.2 and Theorem 8.3](https://arxiv.org/html/1412.4376)
uses a peeled residual and adapted compatibility norms. In n=2 its listed
mixed index is sqrt(3), whereas T3 has index 2. Its displayed reduced
time couplings also need an explicit matching map to T3's z^-1 partial_T
terms. Its residual scaling q_remainder=z^3 u would make an unpeeled
z^2 term u~z^-1, outside its L2(z dz) space. These are applicability checks,
not criticisms of that theorem. A matched subtraction and its resulting
forcing must be derived before invoking it for this operator/source.

## 5. The smallest remaining original-source estimate

Let A_E be the already fixed two-bank Euclidean-to-Cauchy map and U_H the
same compact reflecting harmonic evolution. Let Q_tf be parallel trace
removal. A sufficient remaining assertion, strictly weaker than universal
FD22, is continuity of

```text
K -> Q_tf U_H A_E K                                    (TD7)
```

from a proved norm on the ORIGINAL completed-source approximants into
L6(D_R) (or another Lq, q>2). The required source norm must include their
actual P once, their bulk part and both ordered banks. The known X2-to-Y2
bound proves the initial part of this map, not its evolution part.

An even weaker tail target is the specific weighted norm already earned
by the finite-fold contour estimate:

```text
N_tail(m)=int_tail dV_g e^-t tanh(v)^3 cosh(u)^(-3)
                                    ||Lambda||^2 |m_P|,
N_tail(Q_tf U_H A_E(K_n-K_l)) ->0.                       (TD8)
```

Here the static/Poincare frame conversion and the positive-fold variables
are exactly FD18--FD20, not a new metric prescription. This weighted
continuity suffices for that tail pairing even if uniform instantaneous
positive energy fails. A compact-region continuity estimate is still
needed separately. Neither TD7 nor TD8 follows from the universal
counterexample, positively or negatively.

The suggested fixed-gap Fourier improvement remains **unproved**. D12--D15
provide local analytic continuation on compact patches, not a uniform
global analytic norm. In particular P=0 in the strip does not make K_E=0
there. One cannot assign exp(-d times frequency) damping to the completed
metric data merely from the preparation gap. If using this route, one
must first bound the original A_E K_E in a specified ordinary tangential
Fourier/radial norm, including its boundary coefficients, and then prove
a propagator estimate in that same norm. Tangential exponential decay
alone would not control arbitrary inverse-radial weights. No such bound
is counted as an advance in this review.

## 6. Receipt and bounded conclusion

Actual-source advance: TD2--TD6 prove reflecting scalar-trace energy
continuity and actual trace L6 tail membership from the already established
initial data, without higher generator compatibility. Exact remaining
task: TD7 or the weaker TD8 on the five-component tracefree preparation
range. The general null-transport obstruction does not settle that task.

No numerical or source campaign, no agent, no frozen-file edits. Quota
guard at 10:42:32 UTC reported 70% weekly remaining, above the 35% stop
threshold. Parent diagnostic receipt above covers the version read, not
later additions. The action-review acceptance covers its sections 1--3
as read, without endorsing subsequent additions not yet inspected.
