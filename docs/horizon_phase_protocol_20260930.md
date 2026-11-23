# Phase Sensitivity and Horizon Regularity

Frozen scope before execution, September 30, 2026. This follows the BTZ
benchmark under the approved quantum-information goal. It is a restricted
phase/coherence test, not a prediction of physical black-hole firewalls.

## Question

Can unchanged thermal occupation numbers certify a smooth horizon? What
part of a reflection or entanglement phase cannot be removed by changing
a common time origin? Separate this limited question from whether a full
string state has a regular target-space geometry.

Primary references selected for distinct roles:

- Ben-Israel et al., arXiv:1512.01554v1: exact nonperturbative reflection
  factor, equations3.3/3.7; conditional free-field phase state and kernel,
  equationsA.7/A.10/A.16; slicing qualifications in section5.1.
- Papadodimas and Raju, arXiv:1502.06692v1: relative time shifts and
  relational observables, equations1-3 and sectionsIII-IV. Do not import
  its stronger state-dependence claims as established by our calculation.
- Jafferis and Schneider, arXiv:2104.07233v3: a prospective string-worldsheet
  route between connected geometry and entangled descriptions. Archive and
  scope only in this batch; do not claim to have reproduced this construction.

## Fixed Model and Tests

Use one free massless chiral scalar in a locally Rindler background and the
boost-diagonal Gaussian phase family. This is neither the complete BTZ CFT
nor the complete string worldsheet theory. In q=omega/a units, the kernels are

```
B[theta] = integral_0^infinity dq sin(theta(q)/2)^2 / sinh(pi*q)^2
A[theta,s] = integral_0^infinity dq q*[cos(theta(q)+q*s)-cos(q*s)]/sinh(pi*q)
delta G(V1,V2) = A/(4*pi*V1*V2), s=log(-V1/V2).
```

At fixed gluing, V1=-epsilon*exp(s/2), V2=epsilon*exp(-s/2) imply
deltaG=-A/(4*pi*epsilon^2). This scaling is a regularity warning relative
to the SAME local background and observable definition. A constant linear
phase can instead be represented by changing the relative null-coordinate
identification; its Jacobian must be included. No all-geometries no-go claim.

For the supplied supersymmetric cigar reflection factor, alpha'=2,
a=1/sqrt(2*k), and massless identification E=p, its nonperturbative phase
in these units is theta(q)=2 Im log Gamma(1+i*q/k). Remove its linear
low-frequency term -2*EulerGamma*q/k before the diagnostic. This is a
declared reference choice, not a fitted cure or a minimum over all slicings.

Tests, fixed before results:

1. Derive the vacuum cosine integral and linear-phase coordinate pullback.
   Test s in {-2,-.4,0,.8,2}, linear slopes {-.7,.3,1.1}; tolerance1e-11.
2. Compare mode-pair occupation with explicit finite oscillator states at
   q={.3,.8,1.7}, theta={0,.2,.7}, cutoffs16/24; fine tolerance1e-11.
3. Evaluate the exact phase at k={5,10,20,40}, and kernels at
   s={-2,-.4,0,.8,2}. Frequency cutoffs16/24, adaptive integration with
   epsabs1e-20/epsrel3e-10 and retained errors. Agreement tolerance
   1e-16+1e-7*abs(reference); derive analytic tail bounds separately.
4. Include a smooth phase supported only on .5<q<1.5 with peak .4.
   It is UV-trivial but can still fail the fixed-background smoothness
   diagnostic. This rejects a UV-only rule in that fixed setting, not
   all possible geometric continuations.
5. Verify a second-frequency-difference phase is invariant under an affine
   phase offset and nonzero for the exact gamma ratio. q={.5,1,2,4},
   spacing=.1; affine slopes/offsets fixed to .7/-.2. Tolerance1e-12.
6. Compare the large-k scaling of B and A(s=0) to an analytic low-frequency
   expansion. Require relative error below .01 at k=40, not equality at
   every k. No extrapolation from this expansion to arbitrarily high q.
7. Separately check selected kernels with 60-digit mpmath, using the gamma
   expression directly rather than the small-q numerical series.

## Decision and Limits

An apparent divergence for the linear-phase control is a failed method,
not evidence for new physics. Nonlinear phases with nonzero A establish
failure of the fixed-background subtraction only. Promote none to a
stringy singularity without a consistent state, geometry and observable
map. Reflection-phase curvature is insensitive to affine reference phases,
not to arbitrary frequency-dependent changes of scattering basis.

This batch must deliver a concrete constraint on what can be inferred from
thermal marginals, and a choice of the next physical calculation. Known
phase sensitivity is prior art. No many-worlds interpretation is selected.
No astronomical downloads, installations, paid work or external contact.
At most three PDFs and 10MiB new data; ordinary single-thread numerical work.
