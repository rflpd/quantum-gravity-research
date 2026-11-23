# State tangents and the gravitational entropy ledger

October 1, 2026. First derivation under the new bulk-reconstruction goal.
The finite-matrix identities below are exact. Their application to the
continuum, interacting theory and the paper's Euclidean source is unfinished.

## Three different state families

The normalized primary excitation is a pure global state with one scalar
particle at leading order. The affine global mixture of that excitation
and vacuum is not pure except at its endpoints. The normalized state
prepared by a smooth double-trace Euclidean source is pure globally but
generally has a different excitation content. No exact identification of
these three families is asserted. Their reductions may nonetheless have
coincident first derivatives for a restricted perturbative calculation.

For a faithful regulated reduced vacuum rho and linear free-field insertion
X, set rho1=X rho X^dagger/Z, Z=Tr(X rho X^dagger), d=rho1-rho, and
L=rho^(-1/2) X rho^(1/2). Then

```text
B = rho^(-1/2) d rho^(-1/2) = L L^dagger/Z - I,
B >= -I, Tr(rho B)=0.
```

The order L L^dagger matters. For rho proportional to exp(-sum k_j N_j),
modular conjugation sends a_j to exp(-k_j/2)a_j and a_j^dagger to
exp(k_j/2)a_j^dagger. Thus L is linear and B is a centered quadratic
operator, including its scalar commutator term. A trace-class quadratic
sandwich can supply a Gaussian path with the same tangent. This does not
make the excited state or its affine mixture Gaussian.

## Deriving the single insertion reduction

For a finite Schmidt purification |Omega>=sum_i sqrt(p_i)|i>_R|i>_L,
apply Y=A_R tensor I + I tensor A_L. Its coefficient matrix is
C=A_R sqrt(rho)+sqrt(rho) A_L^T. Consequently

```text
X=A_R+sqrt(rho) A_L^T rho^(-1/2),
C=X sqrt(rho),
Tr_L[Y|Omega><Omega|Y^dagger]/||Y|Omega>||^2
    = X rho X^dagger / Tr(X rho X^dagger).
```

The transpose is in the matched Schmidt basis, NOT the adjoint. This proves
the single-X reduction for the specified regulated linear excitation,
rather than assuming it from the purity of the global state. The infinite
free thermal-mode analogue requires domain and convergence control. The
previous wavefunction/spectral derivation supplies the physical free mode
coefficients; this algebra alone does not independently reconstruct them.

Additional control fixed before execution: dimension 5, q=0.4,
A_R=0.7 a^dagger+0.1i a, A_L=0.2 a+0.3i a^dagger. Compare the explicitly
excited Schmidt vector's partial trace against the single-X density. A
deliberately wrong adjoint in place of transpose must disagree by norm
greater than 1e-3. This is supplementary to the already executed initial
matrix tests, not a retroactive change to their frozen protocol.

## Why a tangent can be enough

For sigma(t)=sqrt(rho) exp(tB) sqrt(rho)/Tr(rho exp(tB)),
sigma'(0)=d and its acceleration is
A=sqrt(rho)[B^2-Tr(rho B^2)I]sqrt(rho). With K=-log(rho),

```text
H_rho(d,d)=integral_0^infinity Tr[d R_s d R_s] ds,
R_s=(rho+sI)^(-1),
D''(0)=H_rho(d,d),
S''(0)=Tr(A K)-H_rho(d,d).
```

The affine path has A=0. Therefore relative-entropy Hessians match, but
entropy curvatures require subtracting Tr(AK). The report calls Q=H/2
the quadratic coefficient, so the correction there is Tr(AK)/2.
Generally Tr(rho B^2) is NOT H_rho(d,d) for noncommuting operators.

An elementary infinite-oscillator example shows why trace-class conditions
matter. For rho=(1-q)q^N, X=a^dagger and nbar=q/(1-q), B=N/nbar-I.
The tilted state is thermal with q_t=q exp(t/nbar), hence normalizable
only for t<(-log q)nbar. Its Hessian is (nbar+1)/nbar and
Tr(AK)=(-log q)(nbar+1)(2nbar+1)/nbar. A finite cutoff hiding this bound
is not a continuum proof. Negative t has a normalization bound from B>=-I,
but the needed derivatives and energy moments still require control.

## What must match at gravitational order

After fixing an identification of regulated algebras across G, write
rho_ref(G)=rho+G r+..., d(G)=d+G d1+..., with trace-zero r and d1.
The coefficient of G epsilon^2 in relative entropy is

```text
Q1 = g_rho(d,d1) + (1/2)(D_rho g)[r](d,d),
g_rho(u,v)=Tr[u Dlog(rho)[v]].
```

Equivalently at finite regulator,

```text
Q1 = integral_0^infinity
       {Tr[d1 R_s d R_s] - Tr[r R_s d R_s d R_s]} ds.
```

The second term follows from differentiating both resolvents and trace
cyclicity; the factor 1/2 cancels the two equal reference-variation terms.
It cannot be omitted just because the G=0 Hessian matches. For a curved
surrogate path, converting its entropy at this order also needs
(1/2)Tr(A1 K0 + A0 K1), with K1=-Dlog(rho)[r]. State normalization and
gravitational dressing can contribute to d1. None is supplied by the
finite G=0 matrix test.

Additional reference-variation check specified before execution: use
rho=diag(0.4,0.6), d=[[0.1,0.07i],[-0.07i,-0.1]],
d1=[[0.02,0.03],[0.03,-0.02]], r=[[0.05,0.01i],[-0.01i,-0.05]].
Compare the resolvent integral with the central G derivative of the full
matrix Hessian at steps 1e-4, 5e-5, 1e-5, requiring scaled error below
1e-7. Omitting the reference term must change the answer by more than
1e-4. These arbitrary matrices test the identity, NOT the physical values
of gravitational state corrections. No old replica coefficient is an input.

## Provisional bulk ledger

This is NOT yet the requested complete renormalized ledger. Use a common
regulated algebra, anchored surface and reference subtraction throughout.
For fixed surface X0 and g=g0+G h1+G^2 h2+..., area expansion gives

```text
[G] A(g,X0)/(4G) = (1/4) D_g A[h2]
                          + (1/8) D_g^2 A[h1,h1].
```

Take the epsilon^2 coefficient and vacuum difference only after assigning
the state dependence of each h. Bulk entropy at the same order includes
reference/state changes, metric dependence, and the consistent regulator
and counterterm variations. In gravity the algebra and dressing matter;
one cannot assume a matter Hilbert-space factorization solves them.

For surface displacement x, let H be the area Hessian on anchored normal
variations and let epsilon f be the combined first-order force from metric
and quantum entropy. The part of generalized entropy depending on x is
x^T H x/(8G)+epsilon f^T x. Stationarity gives

```text
x=-4G epsilon H^(-1)f,
Delta S_shape=-2G epsilon^2 f^T H^(-1)f.
```

The last expression ALREADY includes the quadratic area displacement and
linear bulk/metric force evaluated on the shifted surface. Adding those
terms again would double count. H must have the correct boundary conditions
and no untreated gauge zero modes; Lorentzian H is not generally positive.
The finite 2x2 test checks algebra only, not any actual Jacobi operator.

Unknown entries remain: the renormalized stress driving h2, interacting
state/reference corrections, actual shape kernel and entropy force,
surface/boundary counterterms, and gravitational entropy. The proposed
boundary-graviton vacuum cancellation in 2107 section 5.3 is unproved.
No selected graviton diagram or missing matter diagram has been evaluated
in this batch. The combined replica prediction is a comparison target,
not an input used to define any of these unknown entries.

## Feasibility decision for this batch

GO for finite-regulator tangent/Hessian controls and derivation of the
source map. NO-GO for copying the paper's diagram coefficients into the
affine family. This is a withheld inference, not a proof that such a map
cannot exist. Before that inference, establish an admissible smooth
Euclidean double-trace source, continuum/domain control, and the O(G)
reference/tangent corrections or their explicitly justified cancellation.
The next reproduction should stay in the paper's own state if matching
remains unproved. The full goal remains active.
