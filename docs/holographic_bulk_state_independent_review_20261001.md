# Independent review of the state tangent argument

October 1, 2026. Parent-persisted record of the completed independent
analytic review by agent Zeno, handle
`01a0f978-c52d-7b72-8fa3-bbf92a655628`. The agent could not read files or
write its document because its execution environment still returned the
sandbox initialization error after the parent environment recovered.
The analysis below was returned in its completion notification; this file
was saved by the parent. No code or primary-source inspection by that
reviewer is claimed. A subsequent message to its handle returned not-found;
the completed result was retained, not silently replaced by a new review.

## Verdict

The finite-regulator Hessian argument is sound. The main risks are the
assumed single-X state reduction, continuum normalizability, Euclidean
source accessibility and missing G-dependent reference/tangent corrections.
This is independent analytic scrutiny, not an independent numerical replay.

## Checked derivation

For faithful rho, normalized rho1=X rho X^dagger/Z and d=rho1-rho,
define L=rho^(-1/2) X rho^(1/2). The centered generator is
B=L L^dagger/Z-I, not L^dagger L. It obeys B>=-I and Tr(rho B)=0.
Thermal modular conjugation preserves linearity of X, so B is quadratic
with its scalar ordering term retained.

For the normalized sandwich exponential, sigma'(0)=d and
sigma''(0)=sqrt(rho)[B^2-CI]sqrt(rho), C=Tr(rho B^2).
Every normalized twice-differentiable path with this tangent has the same
relative-entropy second derivative H_rho(d,d), where
H_rho(d,d)=integral Tr[d(rho+sI)^(-1)d(rho+sI)^(-1)] ds.
Its entropy second derivative is instead Tr(sigma''(0)K)-H_rho(d,d).
Subtract the acceleration modular-energy term to infer affine curvature.
In general C differs from H, so replacing the Hessian with a raw quadratic
variance would be an error.

The reviewer supplied a check with rho=(1-q)q^N and X=a^dagger:
B=N/nbar-I, nbar=q/(1-q); the tilted thermal parameter is q exp(t/nbar).
Normalization requires t<(-log q)nbar. The Hessian is (nbar+1)/nbar and
the acceleration modular energy is
(-log q)(nbar+1)(2nbar+1)/nbar, strictly positive. This exhibits both the
missing entropy term and a positive-parameter normalizability limit.

## Restrictions

- Finite matrices justify differential identities, but an occupation cutoff
  changes the CCR. Do not use exact bosonic covariance entropy formulas
  on those truncated matrices.
- In an untruncated free theory the trace-class quadratic sandwich is
  Gaussian under appropriate domain assumptions. The affine excited-state
  mixture generally is not.
- Finite insertion norm alone does not establish exponential moments,
  second moments, finite Hessian or finite modular-energy traces.
- A common domain alone does not establish self-adjoint exponentiation,
  a normal continuum state or regulator-uniform curvature bounds. Type-III
  local algebras require algebraic relative entropy and an entropy regulator.
- The single-X reduction must follow from the actual global excitation.
  A linear source generally gives a displacement tangent; the required
  quadratic tangent needs a suitable quadratic source kernel or a justified
  different parameterization. Generic purification is insufficient.
- The Euclidean double-trace-source formula does not establish accessibility
  without an explicit source map and its support/normalizability conditions.

## Next gravitational order

After identifying the regulated algebras across G, expand the reference as
rho+G r and the tangent as d+G d1. If g_rho is the logarithmic Hessian
bilinear form, the G epsilon^2 relative-entropy coefficient is
`g_rho(d,d1)+(1/2)(D_rho g)[r](d,d)`. Both terms are required.

Converting a curved surrogate's entropy also needs its acceleration
corrections A0,A1 and K1=-Dlog(rho)[r]: the second-derivative correction
is Tr(A1 K0+A0 K1), or half this for the quadratic coefficient convention.
The regulator, algebra identification, source kernel and dressing are
physical inputs, not determined by a finite G=0 matrix experiment.

## Parent response and evidence boundary

The parent subsequently derived and tested a finite Schmidt-purification
reduction, using an explicitly linear excitation on the two factors and
the correct transpose rather than adjoint. It also added a resolvent test
of the reference-variation identity. Those additions address parts of the
review, but were NOT inspected by this reviewer. Their derivations,
fixed inputs and remaining limitations are recorded in
[the argument](holographic_bulk_state_argument_20261001.md).
Source accessibility, continuum control and physical order-G corrections
remain unresolved. The full reconstruction goal is not complete.
