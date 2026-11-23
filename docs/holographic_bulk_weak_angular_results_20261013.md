# Spatial-first weak contour selects the primitive extension

## Result and scope

The declared spatial-first weak analytic boundary-value prescription
selects the primitive extension for the particular h_pp correlator.
The two earlier extensions are not interchangeable under this additional
requirement. This resolves the conditional mathematical selection question,
NOT the selection of the full physical constrained mixed correlator.

Let a=A rho, g=-2pi b p^3/[A^2(A-bp)^2], C=3/sqrt(2).
Since h_pp=-(C/2)q^3 d_p^4[1/(Aq-p)], the negative vertical contour
on a compact-interior spatial test phi is

    C/2 integral dtheta W q^3 integral dp phi''''(p)/(Aq-p).

Near p=a, theta=0 (signed across the angular seam),
Aq-p=-(p-a)+ia theta+O(theta^2). Its reciprocal is locally absolutely
integrable in two real dimensions. Away from this crossing it is smooth;
compact support therefore permits Fubini after derivative transfer.
The elementary angular integral equals -g(p)Theta(a-p), giving
-C/2 Dp^4[g Theta(a-p)]. This is an equality of distributions on the
OPEN wedge. It makes no assumption of uniform fixed-angle bounds.

For exp(-alpha p), alpha>0, integration by parts also contributes
four p=0 jets. Only the first has angular zero mode, yielding
T=-6pi C b/A^4. Thus

    I=T+C alpha^4/2 integral dtheta W q^3 J(Aq)
     =T-C alpha^4/2 integral_0^a dp g(p) exp(-alpha p),
    J(c)=-exp(-alpha c) E1(-alpha c).

The principal E1 branch retains the upper/lower imaginary parts; deleting
them would change the contour prescription. General right-boundary tests
have T phi(0). Zero extension across p=0 changes the boundary contact.
The alpha=0 case is a limit; J itself then diverges and must not be
evaluated using this formula at alpha=0.

## Verification

Frozen report: data/derived/holographic-bulk-weak-angular-v1/report.json
SHA256: 90c0d918c5054105fc53a1aa995e3c8a4c5082ea844e9c4561be12f911cc856d.
All five predeclared gates pass; fresh full replay matches. Three focused
tests pass. No full-project test claim. No failures occurred in this batch.

- 16 parameter samples: independent angular and spatial routes differ
  by at most 1.492e-15 relative to |T|.
- Angular order128/256 refinement difference <=1.961e-14 on that scale.
- Six direct real-p integrations verify complex E1 values to 6.685e-16.
- Omitting the p=0 jets misses the answer by one target unit.
- The first extension differs by up to1.351 target units in this broader
  single-kernel sample set; this is NOT the previous source-smeared5.341%.

The branch, selected-route and exact moving-edge contact-difference tests
all pass. Internal analytic reviewer Boyle verified signs, local L1/Fubini,
boundary jets, principal E1 branches and the conditional scope. Agent
01a13558-91c4-7612-b243-4733588f967b completed and was closed. Review was
read-only and analytic, not an independent numerical run or external review.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_weak_angular.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_weak_angular.py -v
```

## Next physical requirement

Do not spend another batch comparing alternative arbitrary extensions.
For the published selected diagram, establish whether the regulated full
mixed correlator induces this boundary-value prescription. In particular:
separate h_part from its homogeneous/gauge completion; enforce the
asymptotic source boundary condition and Ward constraints; identify any
additional contacts before changing to the generalized HW surface gauge.
Then evaluate the actual surface symplectic pairing with the actual
Euclidean double-trace source, not an exponential test as its substitute.

The pinned paper's equations4.26-4.29 distinguish Wightman analytic
continuations from the causal SK commutator and warn about gauge-dependent
spacelike cuts. These are constraints to establish, not consequences of
the numerical agreement here. The physical inverse and full surface
term remain open. Matter, full order-G entropy, novelty and unification
are not established by this result.
