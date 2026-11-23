# Noncommuting cubic entropy remainder

September30,2026. Frozen before numerical tests. Goal unchanged. This batch
derives and challenges a finite-dimensional weighted remainder estimate,
then checks the same two-mode algebra used in the scalar calculation.
It does NOT establish the continuum wedge bound or claim novelty.

## Source comparison

[Grace and Guha,2106.05533v3](https://arxiv.org/html/2106.05533v3),
sectionIII, Theorems1-3, give support-preserving matrix-function and entropy
expansions with cubic-order remainders. Their displayed small-perturbation
expansion is not by itself a regulator-uniform certificate for our field
state. Versioned HTML was read, not archived; do not claim a local PDF.
Gao-Rouze2022 section2.3, already archived, supplies the Hessian framework.
The derivation below combines that framework with the Schatten ideal
inequality and Taylor's integral remainder. Regard it as a working
derivation from standard mathematics, not a new theorem announcement.

## Finite dimensional derivation

Let sigma>0 be a normalized finite matrix, delta=delta^dagger be traceless,
rho=sigma+delta>=0, and delta>=-a sigma with 0<=a<=1. Define

```text
B_s=(sigma+s I)^(-1/2) delta (sigma+s I)^(-1/2),
M3_sigma(delta)=integral_0^infinity Tr|B_s|^3 ds,
D2=1/2 integral_0^infinity Tr[delta(sigma+s I)^(-1)]^2 ds,
J(a)=integral_0^1 (1-t)^2/(1-a t)^2 dt.
```

The trace in D2 is of the matrix square, not a square of the trace.
Set f(t)=D(sigma+t delta || sigma). Differentiating its Hessian gives

```text
f'''(t)=-2 integral_0^infinity Tr[(sigma+t delta+s I)^(-1) delta]^3 ds.
```

Inside the trace this cube is similar to the cube of a Hermitian sandwich,
so its absolute trace is bounded by that sandwich's Schatten3 norm cubed.
Put c=1-a t>0, G=c sigma+s I and A=sigma+t delta+s I>=G. Then
T=A^(-1/2)G^(1/2) is a contraction, since T^dagger T<=I. The sandwich
for A is T times the sandwich for G times T^dagger. The ideal inequality
||T B T^dagger||_3<=||B||_3 and s=c u give

```text
|f'''(t)| <= 2 M3_sigma(delta)/(1-a t)^2.
```

Taylor's integral remainder therefore yields

```text
|D(rho||sigma)-D2| <= J(a) M3_sigma(delta) <= M3_sigma(delta).
```

For a<1 all steps are ordinary finite-matrix differentiation/integration.
For a=1 first stop at t=h<1 and take h to1; continuity of finite-matrix
entropy and the integrable weighted upper bound justify the endpoint,
including singular rho. J(0)=1/3 and J(1)=1. No upper operator-order
bound on delta is used. M3 is homogeneous of degree3 in delta; it is NOT
the scalar absolute moment from the earlier commuting diagnostic.

In a commuting basis M3=sum_i |delta_i|^3/(2 sigma_i^2), providing an
analytic control. A unitary basis change leaves all quantities unchanged.
The estimate becomes useful for the field only IF a regulator-uniform
M3<=C R^9 can be established. This is precisely the missing step.

## Numerical protocol

Integrate M3 after s=exp(y). Resolve the interval between log(min sigma)-28
and log(max sigma)+28. Bound omitted integrals by

```text
low <= s_low Tr|sigma^(-1/2)delta sigma^(-1/2)|^3,
high <= Tr|delta|^3/(2 s_high^2).
```

Use adaptive quadrature with logarithmic subdivisions and repeat at tighter
tolerance. These analytic tail estimates do not turn floating quadrature
error estimates into rigorous intervals. Report both separately.
Require relative quadrature change<2e-6. For well-conditioned complex
controls verify the signed third derivative by finite differences of the
Hessian (<2e-6 relative) and direct D within the bound (2e-11 allowance).
Include a pure-state endpoint and unitary invariance.

For the scalar-algebra control retain the old frequencies(.7,1.1),
momenta(.3,-.4), spectral amplitudes(.3,.2), time.5,center.7,Delta1.5.
Use exact old chiral parameters and amplitude
a_mode=[sin(s_plus)sin(s_minus)]^(Delta/2), radii.08,.04,.02,
and occupation cutoffs4,6,8. Construct X with the same alpha,beta phases.
Let N=Tr(X sigma X^dagger); when N<1 form the positive normalized matrix

```text
rho_S=X sigma X^dagger+(1-N)sigma,
delta_S=X sigma X^dagger-N sigma >= -N sigma.
```

This is the algebra of a subsystem after tracing an independent thermal
complement whose excitation norm is1-N. Check N<1, trace, Hermiticity and
positivity, and compute J(N)M3. This family is an EXISTING two-mode algebraic
diagnostic with arbitrary fixed spectral amplitudes, NOT a converged
frequency discretization of the physical continuum state. In particular
it does not implement wave packets or fix a field-theory regulator.

Require each resolved direct-D remainder be enclosed; report cutoff changes
without treating them as continuum error bars. Diagonalizing extremely
ill-conditioned rho can give tiny negative eigenvalues; retain their value,
allow only roundoff scale (>=-1e-14), and use x log x=0 at nonpositive
roundoff eigenvalues. Record rather than conceal this numerical convention.
Do not infer a uniform physical bound from apparent cutoff stability.

## Next decision

Either find a regulator-uniform M3 estimate for the actual scalar wedge,
or diagnose its failure. Independently qualify prior art before calling
any question open or any inequality novel. The existence of a finite
matrix bound alone does not satisfy the original goal's open-question gate.
