# Bilocal-source alternative and analytic continuation test

Date: 2026-10-24. Prospective derivation for adversarial review. The prior
positive-local-source rank argument remains frozen. This supplement tests
an extension; it does not change the adopted state or claim an entropy result.

## A same-mode pair already fails the momentum test

Use the standard real scalar on global AdS3, Delta=3/2, with
ds^2=sec^2(chi)(-dt^2+dchi^2+sin^2(chi)dphi^2). The primary mode is
u0(t,chi,phi)=e^(-i Delta t) f0(chi),
f0=cos(chi)^Delta/sqrt(2pi), with KG norm one.

The affine vacuum/primary tangent is
d rho_aff=|1_0><1_0|-|0><0|. Give a pure quadratic preparation its most
favorable ideal single-mode tangent

```text
|dpsi_kappa> = (kappa/2) (a0^dagger)^2 |0>.
```

This is a legitimate finite-norm pure-state tangent, whether or not an
admissible boundary source realizes it. For a real smooth interior spatial
bump g, define Q=integral dSigma g Phi and
P=integral dSigma g n^mu partial_mu Phi, with n^t=cos(chi).
Let A=integral dSigma g f0 and B=Delta integral dSigma g cos(chi) f0.
Both are nonzero for a nonnegative nonzero bump. Their single-mode overlaps
are A and -iB. Symmetrized covariance derivatives are

```text
affine:  [[2 A^2, 0], [0, 2 B^2]],
pair:    [[2 A^2 Re(kappa), 2 A B Im(kappa)],
          [2 A B Im(kappa), -2 B^2 Re(kappa)]].
```

Matching Q variance forces Re(kappa)=1; matching P variance forces
Re(kappa)=-1. Thus even this idealized same-mode pair cannot represent the
same local tangent. Matching only field correlations would miss the failure.
This argument permits every complex amplitude; it is not an artifact of
choosing one source sign. The state change is not inferred from the energy
of the entire system.

## Candidate extension: any analytic pure two-particle tangent

Choose a real spatial normal-mode basis f_a(X) with positive frequencies
omega_a on the global slice. For a symmetric complex Hilbert-Schmidt K,
write the pure even tangent as

```text
|dpsi_K> = (1/2) sum_ab K_ab a_a^dagger a_b^dagger |0>,
F(X,Y) = sum_ab K_ab f_a(X) f_b(Y).
```

The time-dependent modes have phase e^(-i omega_a t). Therefore

```text
d <Phi(X) Phi(Y)>_sym = 2 Re F(X,Y),
d <partial_t Phi(X) partial_t Phi(Y)>_sym
    = -2 Re sum_ab omega_a omega_b K_ab f_a(X) f_b(Y).
```

For the affine primary these kernels are instead +2 f0(X) f0(Y) and
+2 Delta^2 f0(X) f0(Y), respectively. Spatial lapse/proper-measure factors
for normal momentum do not change the relative sign.

Suppose Re F is real analytic on the connected interior spatial product
Sigma x Sigma, and the frequency-weighted expansion and uniqueness of
normal-mode coefficients are justified. If local field covariance kernels
agree on any open R x R, analytic continuation forces
Re F=f0 tensor f0 throughout the interior. The real mode coefficients must
then be Re K_ab=delta_a0 delta_b0. Imaginary coefficients do not contribute
to the real momentum-momentum covariance at reflection time. Consequently
the pure tangent has the NEGATIVE primary momentum change everywhere,
contradicting local momentum matching.

This is a candidate exact no-go for analytic pure quadratic tangents. It
does NOT exclude approximation on a region or general nonanalytic Gaussian
purifications. It needs the analytic and mode-domain assumptions stated
above, which are the main subjects of the independent review.

## Why compact time-gapped Euclidean bilocal sources may qualify

Let J(b1,b2) be a smooth compact complex symmetric kernel with both
Euclidean times tau1,tau2 <= -delta <0. Prepare a pure ket with a normally
ordered bilocal quadratic insertion; reflect and conjugate it for the bra.
Allow either sign and complex phases. Its tangent has only a two-particle
component after the vacuum normalization term is removed. Its F is an
integral of two mixed bulk-boundary kernels against J.

On a compact interior spatial neighborhood, the time gap separates all
Euclidean kernel singularities. The kernels and their local analytic
extensions have uniform bounds there. Compact J integration should preserve
real analyticity; it does not require J itself to be analytic. Equivalently,
each mode coefficient has exponential suppression in the individual
frequencies, times polynomial spectral factors. These properties should
justify uniqueness and frequency weighting, including the mode sums near
the boundary with standard reflecting quantization.

These points must be checked rather than assumed from smoothness alone.
The numerical pilot cannot establish continuum analytic continuation.
If they fail, restrict the theorem to the ideal single-mode case instead.

## Sanity check: local Gaussian purification is still possible

The finite regulated thermal state construction from October 1 permits
arbitrary quadratic purification tangents. That does not contradict the
candidate theorem: a finite collection of oscillators has no connected
spatial analyticity property. In a continuum extension, a purification
matching one region need not be time-gapped Euclidean-preparable or globally
analytic with the required mode-domain control.

A useful test is a two-oscillator Schmidt vacuum
|Omega_q>=sqrt(1-q) sum_n q^(n/2)|n_R,n_L>, 0<q<1.
Its annihilators b_R=(a_R-sqrt(q) a_L^dagger)/sqrt(1-q) and
b_L=(a_L-sqrt(q) a_R^dagger)/sqrt(1-q) obey b_R/L |Omega_q>=0.
For |1>=alpha b_R^dagger|Omega_q>+beta b_L^dagger|Omega_q>,
|alpha|^2+|beta|^2=1, an explicit candidate purification tangent is

```text
|dPsi> = (1/2)[alpha beta* sqrt(q) (b_R^dagger)^2
          + alpha* beta/sqrt(q) (b_L^dagger)^2
          + (|alpha|^2/sqrt(q)+|beta|^2 sqrt(q)) b_R^dagger b_L^dagger]
          |Omega_q>.
```

Derivation: the right reduced excited state is X rho X^dagger with
X=alpha sqrt(1-q) a_R^dagger + beta sqrt((1-q)/q) a_R.
Set B=rho^(-1/2)(X rho X^dagger-rho)rho^(-1/2); it is a centered quadratic.
Then |dPsi>=(I tensor B^T)|Omega_q>/2 has the desired right tangent.
The transpose in the Schmidt basis is essential. Expanding in b operators
gives the expression above. The pilot must test the FULL reduced density
matrix tangent, not only its covariance. The norm may diverge as q->0;
no uniform infinite-mode or continuum bound is claimed.

## Literature and decision boundary

General nonlocal multi-trace preparation is established literature. Haehl
et al. section2.3, equations8-10, also distinguish pure preparations within
each half-plane from mixed preparations coupling opposite sides of the cut:
[1904.01584v2](https://arxiv.org/html/1904.01584v2).
Neither arbitrary source freedom nor a finite-regulator purification proves
the particular compact/gapped source map required here. No originality is
claimed for these observations or candidate obstructions.

If the stronger claim survives review, the smallest safe change in strategy
is to keep the pure-source benchmark and the affine target separate, or to
derive a mixed preparation across the cut with its own entropy ledger.
Do not tune a source to one scalar replica value or silently take a singular
zero-gap/infinite-past limit. Such limits require their own convergence and
normalization analysis.
