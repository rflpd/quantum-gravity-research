# Separate adversarial review of the local state-rank argument

Date: 2026-10-24. Reviewer: separately prompted model agent Epicurus,
thread `01a16cde-02ce-70c2-86c9-149dc261df2e`. Read-only assignment;
reviewer closed after returning its result. This is an internal mathematical
challenge, not independent human peer review or a novelty endorsement.

## Assignment and materials

Independently try to refute
[the argument](holographic_local_state_rank_argument_20261024.md), focusing
on source normalization, ket/bra reflection, local observables, the analytic
independence proof, smearing, interval applicability and excluded source
classes. Read its prospective protocol and referenced state/source protocols.
The parent developed numerical controls concurrently. The reviewer did not
use those numerical results to decide the continuum theorem.

## Verdict

The reviewer found no substantive gap blocking the stated first-order G=0
continuum conclusion. The following points were independently checked:

- The affine covariance derivative is 2(aa^T+bb^T), of rank at most two,
  for u_i=a_i+i b_i=<0|Phi_i|1_u>.
- Normal ordering removes the first-order normalization term. Two Wick
  contractions give -sqrt(2) times the lower-half-plane Gram matrix per
  ket/bra contribution, hence -2sqrt(2) for their sum.
- A vanishing positive Gram norm gives an analytic linear relation on an
  open source set. Fourier transformation and the positive transform of
  (A+b^2)^(-3/2) reduce this to a finite exponential polynomial. Its
  Vandermonde system is nonsingular. Differentiation acts on that finite
  polynomial, not on derivatives of the Fourier transform.
- Uniform approximation of the point kernels by compact smooth bulk
  smearings preserves positive definiteness for sufficiently small widths.
- The rotated Cayley convention preserves this angularly uniform source.
  Chosen square supports obey z>=0.18 and z^2+x^2<=0.068<tan(pi/8)^2.

## Explicit bounded observable supplied by the reviewer

Choose a nonzero real three-vector c orthogonal to both a and b, and let
X=sum_i c_i Phi_i. Then for any real t != 0,

```text
d_e <cos(tX)>_aff |0 = 0,
d_lambda <cos(tX)>_src |0
    = sqrt(2) t^2 (c^T G c) exp[-t^2 <X^2>_vac/2] > 0.
```

This follows from the Weyl characteristic-function derivative in the
argument and c^T G c>0. Cos(tX) is a bounded Hermitian local observable.
Any nonzero overall rescaling changes the second expression by a nonzero
factor, so cannot make the derivatives equal. This sharpens the covariance
test into a local state-functional distinction without invoking continuum
tensor-product factorization.

The reviewer also supplied a finiteness estimate. For the unit-normalized
boundary composite with Euclidean dimension3 and source gap delta>0,

```text
||dpsi||^2 <= (2 delta)^(-6) ||J||_1^2.
```

It follows from the reflected composite two-point function and compact
source support. The parent checked the factor and power against the
normal-ordered Q=:O^2:/sqrt(2) convention. This bounds the first-insertion
tangent; it does not prove a full finite-lambda exponential exists.

## Necessary scope restrictions

A boundary reduced-state conclusion is conditional on the common leading
bulk-algebra identification. No G>0 dressed-algebra construction follows.
The positivity argument does not apply to sign-changing J. A separable
bilocal source gives a rank-one rather than full-rank covariance perturbation:

```text
Q_h = :[integral h O]^2:/sqrt(2),
v_i = integral h K_i,
dC = -2sqrt(2) v v^T
```

for the real reflection-compatible case. Thus bilocality removes THIS rank
obstruction; it does not establish complete local tangent matching. The
parent accepts this as a candidate alternative to investigate, not an
adopted source replacement. General purifications are also outside the
theorem. Unequal tangents need not imply unequal scalar entropy Hessians.

Neither the review nor the parent claims originality, new physics, a
completed state dictionary for all source classes, or a complete entropy
calculation. The original pilot's underflow gate failure is handled in a
separate retained numerical supplement, not used to alter this verdict.
