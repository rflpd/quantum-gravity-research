# Entropy remainder qualification protocol

September30,2026. Same goal; a mathematical feasibility test, not a new
physical sector or a claim of discovery. Frozen before calculation.

## Prior art

Gao and Rouze, Complete Entropic Inequalities for Quantum Markov Chains,
[published article](https://link.springer.com/article/10.1007/s00205-022-01785-1),
section2.3, Lemmas2.1-2.2 and Remark2.3: for faithful finite density matrices,
the BKM quadratic form H gives k(c)H <= D <= H when rho <= c sigma,
where k(c)=(c log(c)-c+1)/(c-1)^2. The upper inequality needs no such c.
The proof uses the Hessian along a straight state interpolation. This is
known mathematics, not our discovery. Archive the publisher PDF and its
extracted text, preserving hashes and any extraction warnings.

## Derived conditional consequence

Write delta=rho-sigma, D2=H_sigma(delta)/2. If
-epsilon sigma <= delta <= epsilon sigma with 0<=epsilon<1, then

```text
2 k(1+epsilon) D2 <= D <= 2 k(1-epsilon) D2.
```

Reason: sigma+t delta is between (1-t epsilon)sigma and
(1+t epsilon)sigma. The inverse BKM metric scales inversely under positive
scalar multiplication and reverses this order. Integrate its bounds with
weight 1-t for t in[0,1]. The deviation of the upper factor from1 is
epsilon/3+O(epsilon^2). Thus epsilon=O(R^3), IF proved uniformly, would
give an O(R^9) remainder when D2=O(R^6). This is a direct corollary, not
a proposed new theorem. Do not assume its hypothesis for the wedge state.

## Fixed tests

Use deterministic complex matrices in dimensions2,3,5; epsilon=.05,.2,.5,.9.
Construct a faithful sigma and a Hermitian relative perturbation with
sigma-weighted trace0 and operator norm1. Compute D by matrix logarithms,
D2 by eigenbasis divided differences, and independently integrate the
Hessian over t. Require absolute error<2e-10 and both bounds within2e-11.
Include a noncommuting control whose diagonal-only D2 is incorrect.
Validate argument rejection and the epsilon0 limiting factor.
Numerical checks support implementation, not the general proof.

## Occupation obstruction and weighted alternative

For sigma_n=(1-q)q^n and X=sum_i(u_i b_i^dagger+v_i b_i), with a finite
number of independent thermal modes and normalization N=Tr(X sigma X^dagger),
the diagonal ratio in the untruncated Fock basis is

```text
rho_nn / sigma_nn = sum_i[|u_i|^2 n_i/q_i + |v_i|^2 q_i(n_i+1)] / N.
```

It grows without bound along any occupied mode with nonzero coefficient.
Consequently rho<=c sigma fails for every finite c in this oscillator
setting, even if its BKM form is finite. Mixing a nonzero amount of this
state into sigma does not repair that uniform hypothesis. This rejects
the easy operator-norm route; it does not reject a weighted remainder bound.
The actual continuum wedge requires a separate algebra/limit argument.

For an exactly solvable COMMUTING diagnostic only, take q=.4, a=(1-q)/q,
tau_n/sigma_n=a n (a normalized photon-added thermal state), and
rho_lambda=(1-lambda)sigma+lambda tau. Then

```text
D2=lambda^2/(2q), E_sigma|a n-1|^3=(1+q)/q^2+2(1-q)=9.95,
|D-D2| <= lambda^3 * 9.95 / [6(1-lambda)^2], 0<lambda<1.
```

This follows directly from Taylor's theorem for
g(x)=(1+x)log(1+x)-x, |g'''(x)|=1/(1+x)^2, and x>=-lambda.
At q=.4 only n=0 has negative a n-1, giving the stated absolute moment.
The divergent maximum relative ratio therefore does not prevent a cubic
weighted bound. Setting lambda=R^3 illustrates power counting ONLY; this
toy family is NOT the physical wedge family.

Use lambda=.1,.05,.025; sum to n80 at80 decimal digits. For the positive
tail use g(x)<=x^2 and geometric memorylessness to bound it analytically.
Evaluate ratios at n10,100,1000 to illustrate growth. Floating evaluation
is not interval arithmetic. The analytic Taylor proof is the certificate
for the toy; the numerical sum is a check, not a continuum certificate.

## Decision

Do not claim that the desired R^9 wedge bound or an open community problem
has been established. Next investigate a noncommuting weighted third-order
remainder and its domain for the actual transformed scalar state. No new
grids or coefficients until that hypothesis/continuum gate is addressed.
