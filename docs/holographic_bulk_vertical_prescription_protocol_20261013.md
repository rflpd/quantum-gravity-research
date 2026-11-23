# Finite-contour prescription challenge

The v1 contour report passed its10 computational gates, but a unit test
incorrectly required strictly positive double-precision weights for a
flat bump; underflow gives zero near support endpoints. Preserve the
original test under data/derived/holographic-bulk-vertical-edge-v1 and
correct it to finite nonnegative weights with positive total mass.
The v1 test hash now resolves to that archived input, not the live test.
All other v1 hashes must still match. Preserve v1 unchanged.

Independent review supplied a second, derivative-compatible extension.
For g(p)=-2pi*b*p^3/[A^2*(A-bp)^2], g''/2=f. The simple-pole joint
kernel is locally integrable near the contour crossing. Taking its
distributional derivatives gives scalar extension Dp^2[g*Theta]/2,
not just f*Theta. The tensor difference is
C/2*g'(a)*delta_a''+C/2*g(a)*delta_a''', a=A*rho.

On tests smooth up to the right boundary with no added boundary contact,
the second prescription has pairing target-C/2*integral_0^a g*phi''''.
For phi=exp(-alpha*p) this differs at finite rho from v1 but has the SAME
target. Freeze Y=0,.5,1., alpha=.7,1.3 and rho=.1,.05,.025,.0125.
Require exact symbolic g''/2=f, independent edge-difference evaluation
agreement to1e-9 relative, second prescription's finest limit error<1e-4
and at least factor8 decrease per halving (except below1e-12).
Require a finite-rho difference >1e-6 relative at rho=.1 in at least one
actual-source case. Quadrature24/16 must agree to1e-9 relative.
Rerun v1 calculations with corrected live-test provenance in a separate
supplement report, not overwriting v1. Verify old computational values
unchanged and retain the old input hash via the archived test.

This tests nonuniqueness of the finite extension, not the actual physical
i0 prescription. In distributions on the OPEN wedge the limit is zero;
the nonzero right-boundary delta lives in the declared space of tests
smooth up to p=0. Differentiating a zero extension across p=0 instead
adds a boundary contact that cancels this limiting coefficient. Do not
silently switch test spaces or infer the physical QES current from a
shared limiting coefficient.
