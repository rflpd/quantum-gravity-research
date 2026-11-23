# Actual Source Window and Scalar Boundary Protocol

October 4, 2026. Test the actual compact probe's combined original-fold
window and the scalar parts of its conformal-boundary projector current.
This is a necessary part of the full physical-kernel reconstruction, not
a substitute for the vector current, prepared pairing, or selected diagram.
All older frozen reports remain unchanged.

## Source and Window

Use the existing plane source j(s,b)=bump(s;1,.3)bump(b;2,.3), with the
same source Jacobian and canonical stress normalization. A right-wedge
null bulk-boundary pair obeys

```text
cosh(T_B-T)=rho*cosh(Y-Y_B)/sqrt(rho^2-1).
```

For rho<=R the time separation is at least atanh(1/R)>0. Thus the
insertion-dependent factor Theta(T_B-T) selects the advanced scalar
distribution, including its differentiated H tensor, on any compact
interior set. Upper-step contact derivatives have no bulk support there.
After smearing, the bulk source is J=Theta(T) alpha H[q_A], with
alpha=3/(16pi sqrt(2)), not a global commutator with a common upper step.
This argument is NOT uniform at the conformal boundary.

At t>=0 the advanced source support lies within x-t>=.4, x+t<=3.6,
z<=1.3, and T<=atanh(13/17). It therefore avoids the Rindler horizon and
admits outer faces outside support. The original initial surface T=0 is
t=0. A z=epsilon regulator inside this supported original wedge defines
a finite common cutoff; it is not a proof of regulator independence.

## Stable Normal Stress and Boundary Current

Let u=z^2, R=sqrt(u+(x-b)^2), and
F=(1/2) integral db j(t+R,b)/R. Then

```text
q_A=-pi*z^3*partial_u^2 F,
Box_boundary F=-4(partial_u F+u*partial_u^2 F),
H_zz[q_A]=-pi*z/4 * Box_boundary^2 F
        =-pi*z/8 integral db (Box_boundary^2 j)(t+R,b)/R.
```

The boundary d'Alembertian is -partial_s^2+partial_b^2. Transfer spatial
derivatives to the smooth compact source by integration by parts; no source
endpoint remains. Compute the integral using b=x+z*sinh(v), so db/R=dv,
and differentiate at fixed original b to obtain the t,z jets. This avoids
the cancellation of order z^-3 terms in the original Hessian formula.
It also bounds every fixed tangential derivative by O(z log(1/z)).

For X=(0,z_X,x_X), the lower-z directed scalar face, without alpha, is

```text
S_mu = epsilon integral dt dx
       (H_zt partial_t C_mu-H_zz partial_epsilon C_mu-H_zx partial_x C_mu)
     = (1-epsilon partial_epsilon) I_mu,
I_mu = integral dt dx H_zz C_mu.
```

The second equality uses conservation and tangential integration by parts;
the causal kernel has no t=0 support at epsilon<z_X. For mu=0,3, write
nu=sqrt(1+mu)=1,2, ell=2*z_X*epsilon, and
t_theta=sqrt(z_X^2+epsilon^2+(x-x_X)^2-ell*cos(theta)). The exact direct
and reflected null-front distribution has support -1<Z<1 and gives

```text
I_mu=-ell/(4pi) integral dx integral_0^pi dtheta
                  cos(nu*theta) H_zz(t_theta,epsilon,x)/t_theta.
```

Differentiate this smooth fixed-angle integral for S_mu; do not evaluate
singular derivatives of the causal kernel pointwise. Chebyshev orthogonality
annihilates all polynomials of degree less than nu. Taylor expansion in
ell, with t_theta bounded away from zero, predicts S_0=O(epsilon^3 log)
and S_3=O(epsilon^4 log) in finite smooth observation test norms. These
scalar estimates do not establish the vector normal block or full cut.

## Frozen Checks

1. Check future/past root selection and the positive Rindler gap at
   nonzero-depth samples. Demonstrate a nonzero late-time global commutator
   after the advanced response has vanished.
2. Verify the radial differential identities symbolically and the stable
   H_zz against the independent existing Hessian at three points, relative
   tolerance 1e-6. Check analytic t,z derivatives with symmetric numerical
   derivatives at tolerance 1e-5.
3. Verify the nu=1,2 vanishing Chebyshev moments and first surviving moment.
4. Evaluate the actual scalar face at epsilon=.08,.04,.02,.01 for the
   original-fold observation (T,rho,Y)=(0,1.95,.5). Base quadrature is
   (x,angle,source)=(160,48,512); independently refine the .02 case to
   (224,64,512) and (160,48,768). Require relative face changes <1e-4.
   Require final halving to decrease both absolute face values; report
   ratios without claiming that these alone prove the asymptotic bound.
5. Keep failures, perform full replay, and obtain an independent analytic
   challenge of the conformal boundary and especially the vector sector.

No fitted normalization, full-window tensor Ward identity, gravitational
cut, entropy value, or novelty follows solely from these gates.
