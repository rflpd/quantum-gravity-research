# Primary Source Diagnostic Protocol

October 4, 2026. Prospective bounded diagnostic for the fixed compact
cylinder source, not a substitute for physical bulk reconstruction.
The previous finite shape batch made progress. The finite-matrix first-law
and reference-variation identities already exist and will not be repeated.

## Conditional Observable

Let Q_D be a unit-normalized scalar primary of dimension D, with cylinder
two-point function [2(cosh T-cos phi)]^(-D). Hold the CYLINDER source fixed:
j(s)=exp(-s-1/s-1/(2-s)), s in(0,2), Euclidean gap1/2, angular measure
dphi/(2pi). Our leading composite has D=3. A unit-primary interacting
lift is a proposed explicit scheme, not already proved equivalent to the
paper's renormalized composite or to the affine mixture.

Compute the quadratic source relative-entropy functional Q(D,a) through
an auxiliary canonical AdS3 scalar of mass D(D-2), with boundary operator
sqrt(2pi) r^D Phi. This uses equality of the primary two-point function
and geometric vacuum modular flow. It does NOT identify this auxiliary
field with the physical dimension-3/2 scalar or replace its missing diagrams.
Analytic review must challenge this use and its normalization.

## Independent Representations

At t=0, A=sqrt(1+r^2), tau=s+1/2:

```text
Phi_D(r)=-sqrt(2/pi) integral ds j(s) average_phi
                    [2(A cosh(tau)-r cos(phi))]^(-D).
Phi_D(r)=-2 sum_k (D)_k/k! M(D+2k) f_k0^D(r),
f_k0^D=(-1)^k A^(-D) P_k^(0,D-1)((1-r^2)/(1+r^2))/sqrt(2pi).
```

Differentiate the source kernel analytically in r and D, including the
logarithm and derivative of mass squared. Compare the field and radial
derivative at r=0,.5,1,2,10 with Jacobi modes; require relative differences
below1e-7 with explicit zero radial derivative at the center. Source
64x128 versus96x192 and shells24versus32 test separate truncations.

For alpha=2 atan(a), integrate the canonical modular energy over the
global wedge r>=cot(alpha), |phi|<=acos(cos(alpha)A/r). The angular
integral is analytic. Independently integrate on the Poincare half disc
rho<a using Jacobi fields. Require relative agreement below1e-6.
Independently check the full-slice energy against
sum_k (D+2k)[(D)_k/k! M(D+2k)]^2 to1e-7. Missing bra makes the classical
quadratic energy a quarter of the correct answer; record that control.

For a=tan(pi/8) and controls a=.2,.6, calculate Q(3,a) and partial_D Q
using source-differentiated integrals. Vary radial quadrature128/192/256,
source quadrature64x128/96x192 independently. Require1e-6 relative change
and agreement with central D differences at steps1e-3,5e-4 to1e-5.
This is numerical convergence, not a certified continuum error enclosure.

## Scheme and Physical Gates

Do not hard-code a total dimension shift from a chiral logarithm: re-read
the frozen exchange/binding derivation and obtain independent review.
Only after identifying a justified Delta_Q^(1) may one report the
CONDITIONAL primary-scheme target Q1=Delta_Q^(1) partial_D Q|3.
At fixed source, finite Q_G->(1+zG)Q_G changes Q1 by2zQ0; leading data
alone cannot fix this. If the plane source is used, its dimension-dependent
Weyl weight must be differentiated. Unit normalization is an extra condition.

Freeze the report with provenance and scope flags. Preserve failures.
No inferred missing-matter coefficient from total-minus-selected is to be
labelled an independent matter calculation. Primary-source target, physical
selected modular diagram and affine replica target remain distinct.
Up to12 numerical workers plus at most2 review workers, BLAS1.
