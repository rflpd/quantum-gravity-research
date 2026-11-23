# Local correlation-rank obstruction: derivation for review

Date: 2026-10-24. Status at drafting: candidate argument awaiting adversarial
review and numerical controls. This supplement does not change any frozen
state, source, propagator or entropy comparison. It addresses the G=0 state
dictionary, not an order-G entropy contribution.

## Statement and assumptions

Consider the standard-quantized free real scalar on vacuum AdS3 with L=1,
Delta=3/2 and m^2=-3/4. Let R contain an open subset of its t=0 spatial
slice. Compare the first derivatives at vacuum of:

1. The affine path rho(e)=(1-e)|0><0|+e|1_u><1_u|, where |1_u> is any
   normalized one-particle wavepacket (including the global primary).
2. The normalized ket prepared with exp(-lambda integral_lower J Q),
   Q=:O^2:/sqrt(2), with reflected bra. J is real, nonnegative, positive
   on an open set, smooth and compactly supported away from t_E=0.

We claim there exist three admissible real spatial smearings in R whose
covariance derivatives have ranks at most two and exactly three,
respectively. Thus these two restricted state tangents cannot be identical,
even after a nonzero overall rescaling or sign reversal of lambda.
All covariance matrices here are changes from vacuum, not the vacuum
covariance itself. The claim is about local free matter observables; any
inference to a boundary interval requires the same leading bulk-region
identification on both sides. No gravitational dressing is supplied here.

## Affine one-particle tangent

For real smooth compact spatial test functions f_i, let Phi_i=Phi(f_i),
u_i=<0|Phi_i|1_u> and
C_ij=(1/2)<Phi_i Phi_j+Phi_j Phi_i>. The one-particle state has zero
one-point function. Canonical commutators or Wick contraction give

```text
dC_aff,ij = u_i conjugate(u_j) + conjugate(u_i) u_j
         = 2(a_i a_j + b_i b_j),  u_i=a_i+i b_i.
```

Its real rank is at most two on ANY finite collection of real linear field
measurements, independent of the one-particle wavepacket. The restriction
to a region does not change this necessary covariance identity.

## Positive local Euclidean source

Normal ordering makes <0|dpsi>=0. The normalized ket tangent is therefore

```text
|dpsi> = - integral_lower J(b,tau) :O(b,tau)^2: |0> db dtau / sqrt(2).
```

For equal reflection-time bulk smearings the mixed Euclidean contraction
K_i(b,tau)=<0|Phi_i O(b,tau)|0> is real. There are two cross-contractions
with :O^2:. The ket term in dC is -sqrt(2) integral_lower J K_i K_j;
the reflected bra gives the same term. Consequently

```text
dC_src,ij = -2 sqrt(2) G_ij,
G_ij = integral_lower J K_i K_j db dtau.
```

If the integral is instead defined over ket AND bra, its coefficient is
-sqrt(2). Mixing these conventions would give a factor-of-two error.
The source sign fixes the sign above, but rank is unaffected by changing
the sign or normalization. The fixed compact cylinder source and its
mapped plane source satisfy the positivity and support assumptions:
[source protocol](holographic_bulk_source_compact_protocol_20261001.md).

## Why the Gram matrix has rank three

First use point kernels as a device for constructing smooth observables,
not as well-defined point-field measurements. At common depth z0>0 and
distinct horizontal locations x_i inside R, the free kernel has the form

```text
k_i(b,tau) = C [z0/(z0^2+(b-x_i)^2+tau^2)]^Delta,  C != 0.
```

Suppose a real linear combination has zero Gram norm. Positivity of J
implies sum_i c_i k_i=0 almost everywhere on an open support subset.
Continuity gives zero everywhere there. Select a horizontal interval at
one tau0 in that subset. Real analyticity in b extends this equality to
all real b. For A=z0^2+tau0^2>0, the Fourier transform of
h(b)=(A+b^2)^(-Delta) is strictly positive for real p when Delta>1/2:

```text
h(b) = 1/Gamma(Delta) integral_0^infinity
       s^(Delta-1) exp[-s A-s b^2] ds,
h_hat(p) = sqrt(pi)/Gamma(Delta) integral_0^infinity
           s^(Delta-3/2) exp[-s A-p^2/(4s)] ds > 0.
```

The integrability condition justifies the Fourier representation for our
Delta=3/2. Translation gives h_hat(p) sum_i c_i exp(-i p x_i)=0.
Differentiating the finite exponential sum at p=0 through order n-1 gives
a Vandermonde system. Distinct x_i imply every c_i=0. Thus the point-kernel
Gram matrix is positive definite for any finite number of such points.

Now replace each point by a real nonnegative C-infinity bump of unit
integral supported in a small spatial neighborhood entirely inside R.
The Euclidean source is compact and separated from the reflection slice,
so the smeared kernels converge uniformly on its support to the point
kernels. Their Gram matrices converge entrywise. Positive definiteness is
open in finite dimension, so sufficiently small but nonzero bumps retain
rank three. This proves existence of admissible smearings; it does not
provide a certified numerical width for a particular chosen bump.

## Bounded observables and the local conclusion

Spatially smeared free bulk fields have finite vacuum fluctuations for
these interior smooth test functions. The compact time-gapped source has
a finite two-particle tangent and the target is a finite one-particle
excitation. Their local Weyl characteristic-function derivatives are a
vacuum Gaussian times a quadratic polynomial. For real theta,

```text
W(theta) = exp(i sum_i theta_i Phi_i),
d <W(theta)> = -(1/2) theta^T dC theta <W(theta)>_vac.
```

This follows by projecting W(theta)|0> into the zero-, one- and
two-particle sectors; it is not a claim that the affine mixture is Gaussian
at finite e. Distinct dC therefore give different derivatives of bounded
local observables. This avoids inferring equality of unbounded point
operators from density-matrix equality. It also avoids assuming a literal
continuum tensor-product factorization of the local algebra.

## Applicability to the saved calculation

The later metric/source implementation uses the Cayley convention
w=i(zeta-1)/(zeta+1), a rotation of the earlier compact-source convention.
The cylinder source is angularly uniform, so the continuum source measure
is unchanged by this rotation. Use the IMPLEMENTED convention in the pilot.
Its source_grid weights represent the lower half-plane only. Canonical
mixed-kernel normalization is C=1/sqrt(2 pi), as fixed in
[the metric protocol](holographic_bulk_metric_protocol_20261004.md).

The saved main interval has ball radius tan(pi/8). Three centers
(z,x)=(0.2,-0.12),(0.2,0),(0.2,0.12) and sufficiently small spatial
bumps all lie strictly inside its t=0 bulk region. The theorem applies
to any open interior region, not just these centers or a half-space.

The continuum kernel in this argument is NOT the saved finite heat/cap/
radial approximation. Numerical rank of that approximation alone would
not prove this continuum statement. Conversely this theorem does not
certify any stored regulated field or convergence of its entropy integral.

## Limits, alternatives and novelty

The obstruction applies to this positive LOCAL derivative-free quadratic
source class. Positivity and independence are essential: a single source
point or three repeated test functions yield a rank-one Gram matrix.
Signed sources, bilocal kernels, mixtures of preparations, different
purifications and other operators are not excluded. A nonzero source
amplitude cannot fix rank, and no fitted replica number enters the proof.

Different tangents can have the same relative-entropy Hessian value. Thus
the result does not prove inequality of the final scalar entropy numbers;
it removes tangent equality as justification for transplanting the diagram.
It does not invalidate the paper's calculation in its own source state,
nor holography, string theory, GR or quantum mechanics.

The broader use of nonlocal multi-trace sources to control bulk states and
entanglement already appears in Haehl et al., especially sections 1 and 2:
[primary paper, 1904.01584v2](https://arxiv.org/html/1904.01584v2).
Its general Gaussian-state construction uses a larger source class and
does not contradict this positivity-restricted test. The targeted search
on October 24 is not a completed novelty review. No originality or new
physics claim is made.
