# Vertical contour: tested extensions, unresolved physical selection

The latest goal turn makes concrete progress, but does NOT reproduce the
physical selected modular-Witten diagram or its actual QES charge.
Read this before interpreting the numerical agreement as physical closure.

## Definition and extension challenge

On the affine right horizon m=0, set A=2cosh(Y-Yb), b=exp(i*tau),
q=rho*exp(i*theta), C=3/sqrt(2). The scalar negative-vertical contour
has ordinary value f(p)*Theta(A*rho-p) for p>0 away from the crossing,
where f(p)=-6pi*b*p/(A-b*p)^4. Direct angular integration verifies it.
Declare the particular tensor extension to be -C times its second
distributional derivative. With a=A*rho this contains

    -C*f''*Theta(a-p)+C*f'(a)*delta_a+C*f(a)*delta'_a.

On probes smooth up to p=0, with no added boundary contact, its pairing is
C*f'(0)*phi(0)-C*integral_0^a f*phi''. Its boundary limit is
-6pi*C*b/A^4 times a right delta of unit weight. It is zero as a limit
in distributions on the OPEN wedge, whose compact tests avoid p=0.
Differentiating the zero extension across p=0 adds a contact cancelling
the displayed boundary limit. The test-space convention is substantive.

Internal reviewer Sagan supplied a different derivative-compatible
extension. The joint simple-pole kernel is locally integrable at the
crossing. Its angular primitive is g(p)*Theta(a-p),

    g(p)=-2pi*b*p^3/[A^2*(A-b*p)^2], g''/2=f.

Defining the scalar extension by Dp^2[g*Theta]/2 changes the tensor by
C*g'(a)*delta_a''/2+C*g(a)*delta_a'''/2. With the same boundary convention,
its pairing is target-C*integral_0^a g*phi''''/2. This has O(rho^4)
corrections instead of O(rho^2), yet the SAME horizon limit. Both agree
with the ordinary tensor contour away from the crossing.

These examples show that the limiting coefficient alone does not select
a finite-contour extension. They do not prove nonuniqueness once all
physical Wightman, Ward, boundary and folded-inverse requirements are
imposed. Those additional conditions remain the required selection test.
The source gap permits the known ordinary Euclidean-phase horizon
integral, with h_pp=-12C*b^2/(A-b*p)^5, giving integral h_pp=3C*b/A^4.
No new independent horizon value is claimed: that was computed earlier.

## Evidence and preserved test failure

First report: data/derived/holographic-bulk-vertical-edge-v1/report.json
SHA256 cec1cae5d37b7e304c77d1de7734b9fb7b030b7282ef8849656d89f91bb5e6a8.
All10 computational gates pass. A unit test incorrectly required strictly
positive floating-point weights for a flat bump and failed on underflow
zeros. Its exact input is preserved as test_holographic_bulk_vertical_edge.pre-fix.py
in that report directory. The live test now requires finite nonnegative
weights and positive total mass. The original report is unchanged.
Its original test hash refers to the archived file, not the corrected
live path; standalone original --verify will therefore reject that
metadata difference. Use the supplement replay for the accepted run.

Supplement: data/derived/holographic-bulk-vertical-prescription-v1/report.json
SHA256 549490597427f066d44b486421e00d37dacfa2527f7d07952be91dd60f313e43.
All9 challenge gates pass, including recomputation of every original
numerical result and verification of the archived old test hash. Fresh
full supplement replay matches. All12 nested/immediate provenance entries
match their declared current or archived inputs. Six focused tests pass.

Direct ordinary contour error <=1.331e-12 on the stated scale. At rho=.0125,
first-extension relative limit error <=8.719e-4; alternate <=1.606e-7.
At rho=.1 the extensions differ by up to5.341% of the actual-source target.
The independent edge-contact difference agrees to1.402e-16 at the finest
samples. These are consistency/refinement diagnostics, not physical error
bars, independent selection of a prescription, or evidence of novelty.

Actual-source target coefficients at Y=0,.5,1 are respectively
.008818637909356547, .007190824677930633, .003442097912244590.
They use both reflected compact-source supports and their Rindler weights.
No compact Lorentzian bump or substitute source was used.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_vertical_prescription.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_vertical*.py' -v
```

Sagan (01a1354e-a6ad-7b02-9178-db8a738ef2dd) completed a read-only analytic
review and was closed. No external review is claimed. All owned command
sessions completed. Pinned paper text equations4.47-4.69 were inspected;
the physical inverse, full spacelike slice and symplectic contraction
were not computed by this horizon diagnostic.

## Next physical and publication gates

Specify the contour boundary-value/extension from the actual regulated
mixed correlator, not by choosing the extension with preferred convergence.
Test its contact terms against Ward identities, constraints, source
reference and both asymptotic/QES boundary conditions. Only then use it
in the published surface symplectic pairing. The local fixed-wall endpoint
ledger does not supply a unique prescription for singular modular probes.

Publication readiness is UNESTABLISHED. Most work so far reproduces known
identities or checks consistency of our implementation. The finite-contour
counterexample is a possible methods observation, not a certified novel
physical ambiguity. A focused literature comparison, a sharply stated
claim that survives physical prescription selection, reproducible minimal
evidence and independent expert review are required before calling it a
publishable result. The main entropy/unification objective remains open.
