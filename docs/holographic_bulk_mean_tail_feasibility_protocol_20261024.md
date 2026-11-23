# Radial-tail feasibility evaluation protocol

2026-10-24, frozen before evaluating new norm/tail tables. The previous goal
turn made progress: it completed the integrated mean diagnostic, corrected
radial quadrature, quantified domain sensitivity and executed the separated
E/L contour test. This turn tests tail feasibility, not another field grid.

Read the original nonperiodic tail proposal and fixed-window supplement.
An independent review of both is running. Evaluate both envelope families:
global L2 with Cchi=4, and fixed-window supnorm with
c0=6sqrt(pi), c1=4sqrt(20pi). The exact target retains source8 weights,
heat width.16, radial epsilon.04/Rc.4 and the4/6 spatial window.

Use the saved L48/order12 array only to report proxy values
N4=sum w z ||chi A||_plane and D4=||grad Q4||_plane, the latter via
Fourier Parseval at boundary period64 and the full Frobenius norm.
These are numerical diagnostics, not certified true nonperiodic norms.
Keep this status in every derived conditional estimate.

For each envelope a(z), d(z) bounding ||chi A||2 and ||grad(chi A)||2,
evaluate from Z to infinity M=integral a, H=integral a/z,
N=integral z a, eta=|kappa| integral z d. At candidate Z>4 use the
conservative conditional retained bounds
Nret=N4+N(4)-N(Z), Dret=D4+eta(4)-eta(Z).
Then report

```
E_volume=|kappa| [2 Nret H(Z)+M(Z)^2],
E_boundary=[2 Dret eta(Z)+eta(Z)^2]/(2|kappa|).
```

Evaluate at Z=4,8,16,32,64,128,256,512,1024. These are prospective
truncation estimates for a future nonperiodic calculation through Z;
we have not computed the fields through those radii. The target1e-8 is
a resource-planning absolute scale, not a claimed physical precision.
Use exact upper mask constants above; separately evaluate actual mask
norms only as diagnostics.

Use50-digit arithmetic and u=1/z to map tail integrals onto finite
intervals. Compare selected integrals with70-digit evaluation; this is
a precision check, not interval arithmetic. Check the numerical radial
weight normalization against a high-precision integral of its exact
piecewise definition. Record source masses8/12/24/48/96 separately; no
quadrature-order agreement is called a continuum source-mass certificate.

Before adoption require unchanged input hashes, strictly positive source8
weights and nonnegative higher-order weights (record any underflow zeros),
consistent Gauss radial arrays, Fourier norm replay, precision agreement
below1e-10, normalized radial mass agreement below1e-12, and analytic
review disposition. No acceptance gate is set on a small estimated tail:
a large/loose result is a valid outcome of this feasibility diagnostic.
Keep all quantities positive and separate volume/boundary bounds.

No new field generation, old dense restart, regulator change or entropy
calculation is authorized by a passing arithmetic check. Decide next
representation/resources using the measured usefulness and qualifications.
