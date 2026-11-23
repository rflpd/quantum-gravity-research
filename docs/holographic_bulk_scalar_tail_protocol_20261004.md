# Longitudinal Scalar Tail Protocol

October 4, 2026. Supplement the actual-source window analysis with the
noninteger scalar mass required by the vector longitudinal projector.
The earlier finite-face quadrature failed refinement and remains frozen.
This supplement does not repair or replace those numerical values.

For G_mu=exp(-nu*d)/(4pi sinh d), nu=sqrt(1+mu), its causal difference
with observation earlier than the source is, writing Z=cos(theta) or
Z=-cosh(s),

```text
k_nu(Z)=-cos(nu*theta)/(2pi*sin(theta)),        -1<Z<1;
k_nu(Z)= sin(pi*nu)*exp(-nu*s)/(2pi*sinh(s)),   Z<-1;
k_nu(Z)=0,                                   Z>1.
```

For mu=4, nu=sqrt(5), the second branch is nonzero and cannot be omitted.
For every integer n<nu, the moment integral of Z^n*k_nu over (-infinity,1)
vanishes. In particular n=0,1,2 vanish for sqrt(5). This follows by
integrating cos(nu*theta)*cos(theta)^n on the finite branch and
exp(-nu*s)*(-cosh(s))^n on the tail. Test the exact cancellation and the
continued Green-function banks independently, including the reflected tail.

## Distribution Estimate

Write C_mu(X;Y)=k_nu(D/ell), with ell=2*z_X*epsilon. On a compact interior
observation collar around time zero, a change from source time to D has
a smooth nonzero Jacobian on the causal support. For a smooth compact test
f(D), subtract its Taylor polynomial through degree 2. The three zero
moments allow this globally; k_nu(Z)=O(|Z|^(-nu-1)) as Z tends to minus
infinity. Split the remainder integral at |Z|=1/ell. For 2<nu<3, the
near part is bounded by ell^4 times an integral growing as ell^(nu-3),
and the far part by ell^(nu+1) times finitely many test seminorms. Hence

```text
<k_nu(D/ell),f(D)> = O(ell^(nu+1)).
```

The same estimate holds for logarithmic scale differentiation ell*partial_ell
and any fixed observation derivative by transferring D derivatives onto
the smooth tests. Integer nu=1,2 instead use finite-interval moments and
ordinary Taylor remainders, giving ell^2 and ell^3, respectively.

From the exact normal-stress source formula in the
[source-window protocol](holographic_bulk_full_window_protocol_20261004.md),
H_zz and its fixed tangential derivatives are O(epsilon log(1/epsilon));
epsilon*partial_epsilon H_zz has the same bound. Therefore the scalar
conformal face S_mu=(1-epsilon*partial_epsilon) integral H_zz C_mu obeys

```text
S_0 = O(epsilon^3 log(1/epsilon)),
S_3 = O(epsilon^4 log(1/epsilon)),
S_4 = O(epsilon^(2+sqrt(5)) log(1/epsilon)).
```

These estimates apply with a fixed smooth compact probe and an interior
observation collar; they do not assert a uniform bound as that observation
approaches the conformal boundary, a horizon, or a corner. Their use for
the scalar York terms is distinct from the still-required direct covector
causal kernel bound. No full physical-cut or entropy conclusion follows.

## Checks and Claim Ceiling

At 50-digit precision check the first three sqrt(5) moments, both causal
banks against the Euclidean expression, and the separated scalar equation.
For ell=.1,.05,.025,.0125 compare direct pairing of a fixed Gaussian test
with a moment-subtracted evaluation, including its analytic polynomial
tail. Require agreement <1e-25 relative, moments <1e-40 absolute,
bank error <1e-7, and normalized wave residual <1e-35. Omitting the
noninteger tail must leave a nonzero zeroth moment. Record scaled pairings
but do not use a few grid values as proof of the distribution estimate.

This is a scalar-kernel check on a synthetic smooth test, not a new
converged calculation of the actual finite scalar face. Full replay and
independent analytic review are required; all frozen failures are retained.
