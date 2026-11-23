# Rank-changing Euclidean proper-time interchange argument

Date: 2026-09-24. This extends the earlier fixed-plane argument to the
second derivatives needed by the two-node angular Hessian. It concerns the
mathematical retained kernel, not independent validation of every numerical
implementation, a computed tail constant, or a Lorentzian continuation.

## Compact domain for the current calculation

Fix r=2,eta=.5,mu1000,chi_h1,e=.3 and either angular node x=0 or sqrt(3/5).
Let each of the33 real normalized quotient coordinates have magnitude<=.001.
The only metric-value perturbations are h0,h1,G off-diagonal entries with
harmonic coefficients bounded by6 (using sqrt(5/(16*pi))<1).
The maximum absolute row sum of the metric perturbation is at most18*.001.
The smallest background diagonal entry at both nodes is f=3/8. Therefore

    lambda_min(g) >= 3/8-18/1000 = 357/1000 > 0.

This is a conservative norm bound, not sampled positive definiteness.
Metric and gauge derivative jets, the Cholesky frame, F,D,H,R,sqrt(g) and
their first two parameter derivatives are bounded on this compact box.
Canonical gauge amplitudes may be large, but their conversion factor is
fixed and finite. The field need not remain rank two or in fixed planes.
This domain does not include the horizon, angular coordinate poles, all
radii, complex wave amplitudes or a general Lorentzian metric.

## Matrix functions without eigenvalue division

For real Euclidean antisymmetric orthonormal F put A=i*t*F. A is Hermitian.
Every apparent division below is defined by its removable Taylor extension
at scalar x=0 and then by Hermitian matrix functional calculus. Rewriting
the functions in `allfield_matrix_response.py` gives

    B(x)=-(x*coth(x)-1)/(2*x^2),
    dotB(x)=-(coth(x)-1/x), G_F(x)=-tanh(x),
    ddotB(x)=-2*x*coth(x), dotG_F(x)=-2*x*tanh(x).

For d=1-2u in[-1,1], set p(x,d)=x*exp(-x*d)/sinh(x). The separated functions
are

    B_u=-(p+x*d-1)/(2*x^2),
    dotB_u=-(p-1)/x, G_F,u=exp(-x*d)/cosh(x).

At zero their limits are1/12-d^2/4,d,1; the coincident limits are
-1/6,0,0,-2,0. All functions are smooth across zero and repeated eigenvalues.
The matrix inverse implementation still cannot be called at singular F;
this is its functional-calculus extension, not a claim we changed that code.

## Uniform scalar and matrix bounds

On |x|<=1, Taylor extensions and their first two x derivatives are uniformly
bounded for d in[-1,1]. For x>=1,

    p(x,d)=2*x*exp(-(1+d)*x)/(1-exp(-2*x)).

The denominator is separated from zero. With alpha=1+d in[0,2], factors
(alpha*x)^j exp(-alpha*x) are uniformly bounded. It follows directly that
p grows at most linearly while its positive-order derivatives through two
are bounded. Division by x or x^2 in the separated combinations causes no
problem on this range. Negative x follows by x->-x,d->-d. The separated
functions and their first two derivatives are bounded on the entire real
axis, uniformly in u. The coincident functions have the same property except
ddotB,dotG_F, whose values grow linearly; their positive-order derivatives
remain bounded.

For Hermitian A with eigenvalues lambda_i the first derivative in an
eigenbasis is f[lambda_i,lambda_j]*E_ij. The second derivative is

    sum_k f[lambda_i,lambda_k,lambda_j]*(E_ik G_kj+G_ik E_kj).

Divided differences take their confluent limits at repeated eigenvalues.
Their integral representations bound them by sup|f'| and sup|f''|/2.
These formulas follow by differentiating matrix monomials and extending
to analytic functions on a neighborhood of the real spectral interval.
In fixed dimension4 they give norm bounds with finite dimension constants,
without differentiating individual eigenvectors or dividing by a spectral
gap. First/second parameter derivatives of A bring factors at most t/t^2.
For background on matrix derivative calculus see
[Higham and Relton (2014)](https://eprints.maths.manchester.ac.uk/2160/1/130945259.pdf).
Their special monotone-derivative condition-number equality in Theorem5.5
is NOT being assumed for all the functions above; we use the explicit
divided-difference bounds instead.

For J(A)=A*coth(A), every eigenvalue lies in[1,1+|lambda(A)|]. Thus
Delta=sqrt(det J(A)) is positive and bounded by C*(1+t)^2. The inverse of
J has norm<=1. Differentiating log(det J)/2 shows that Delta and its first
two parameter derivatives are bounded by C_n*(1+t)^(2+n). This estimate
continues through zero field eigenvalues.

## Integrable majorant

The kernel has at most three Green functions, an explicit prefactor at most
t^3 and one Delta factor. All remaining tensor contractions and their
parameter derivatives are bounded on the compact domain. A deliberately
loose bound for n=0,1,2 is therefore

    |partial_parameters^n K(t,u)| <= C_n*(1+t)^(8+n), t>=1,

uniformly in u. This bound includes sqrt(g) and the field-independent
counterterm. It does not give numerical values for C_n.

Near t=0, the coincident limits give -tR/18 from Ricci and -tR/36 from
Riemann terms; the +tR/12 subtraction cancels their sum identically for
every point in the parameter box. Even/odd Taylor expansions of the other
terms leave K=O(t^3). The same holds for its first two parameter derivatives,
uniformly in u, since this is an identity of smooth Taylor coefficients on
a compact domain. Intermediate finite t intervals have no Euclidean poles.

Consequently exp(-t)*K/t^3 and the first two parameter derivatives have an
integrable majorant: a constant near zero and a polynomial times exp(-t)
at infinity. Dominated differentiation permits the two Hessian derivatives
to pass through the exact proper-time and u integrals in this domain.
The finite weighted sum over the two angular nodes adds no interchange issue.
No fixed field rank or eigenplane assumption is required for this argument.

## Scope and verification limits

Tests verify the exact metric lower bound, coincident/separated scalar
transcriptions against the original complex expressions, and removable-zero
limits. They do NOT machine-prove the full functional-analysis argument or
establish computed tail constants. This derivation remains subject to review.
In particular, it is not a rigorous bound for a proposed finite cutoff,
quadrature bias, differentiated numerical eigenvector algorithms, higher
radial derivatives or Lorentzian electric poles. Do not use an existence
majorant as a claimed numerical uncertainty. The next proper-time calculation
still needs explicit endpoint/quadrature controls and a resource contract.
