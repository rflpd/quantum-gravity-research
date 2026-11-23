# Compact Smearing Controls And Method Choice

## Result

The declared compact source/readout windows are normalized and supported
strictly beyond the radial characteristic. Direct and integration-by-parts
time averages agree on the analytic controls after quadrature refinement.
Four focused tests pass. No black-hole smeared susceptibility is computed
in this batch, and no new physics is established.

The initial 64/96/128 quadrature run FAILED the fixed 1e-8 acceptance
criterion: 96-to-128 differences reached 4.287e-8. Its report is retained
as `data/derived/scalar-compact-smearing-v1/initial_96_failed.json`.
The 128/192/256 run passes unchanged criteria. Maximum fine identity error
is 1.711e-12 and 192-to-256 change is 2.373e-12.

## Window And Support

For z=x/sigma, d=1-z^2, the normalized window is

```
b(x) = exp(-1/d)/(sigma*I), |z|<1; zero otherwise
I = integral_-1^1 dz exp[-1/(1-z^2)] = 0.44399381616807937
b' = b*(-2*z/(sigma*d^2))
b'' = b*[4*z^2/(sigma^2*d^4)-2*(1+3*z^2)/(sigma^2*d^3)].
```

The exponential dominates every inverse power at the boundary, so the
window and all derivatives extend continuously as zero. Normalization I
uses adaptive quadrature independent of the Gauss-Legendre smearing grid.
At 128 nodes, both sigma=.1 and .02 have normalization error below 6.3e-15.
The integral of b' is below 6.6e-15, that of b'' below 3.7e-9, and
integral x^2*b'' differs from two by less than 1.4e-12. The reported
residuals reflect cancellation and floating-point quadrature, not failure
of the exact zero-integral identities.

With the previously fixed source/readout centers and widths, the smallest
radial timelike margin is 0.373705638880109. The code uses the full support
extrema, not only quadrature nodes, to establish that margin. This is a
radial projected-domain statement, not arbitrary four-dimensional point
separation or a completed contact prescription.

## Analytic Averaging Fixtures

For s(t-t')=cos(omega*(t-t')), compare

```
integral dt dt' a(t)*b(t')*(s''*g+s*g''-2*s'*g')
integral dt dt' b(t')*(a''*s+4*a'*s'+4*a*s'')*g.
```

The exact g is J0(mu*sqrt((t-t')^2-dx^2))/2, with analytic derivatives,
dx=rstar(4)-rstar(3), source time center zero and readout center three.
Both windows have half-width .1. Six fixtures combine mu=0,.4,1 and
omega=.2,.7 at three quadrature orders. These cosine factors are algebraic
fixtures, not the actual occupied black-hole radial mode sum.

All input derivatives are analytic here. Passing this test does not bound
how errors in a computed causal propagator behave under smearing.

## Consequential Method Decision

The integration-by-parts integrand's absolute integral divided by the
absolute result reaches about 17987. This is a measured cancellation
diagnostic, not a universal condition number. It warns that arbitrary
input errors in g can be strongly amplified even when quadrature converges.
The direct derivative result changes by only 2.521e-14 across the retained
128/192/256 orders in these fixtures.

Therefore use direct differentiated-kernel smearing as the PRIMARY route;
retain integration by parts as a crosscheck, not an assumed speedup. Do not
require tens of thousands of fresh causal solves just to evaluate a highly
cancelling four-dimensional quadrature point by point.

## Next Bounded Work

Build a controlled low-order interpolation of the smooth interior causal
kernel over the fixed tau,x,x' support box, with direct independent check
points and both characteristic-grid resolutions. Differentiate this smooth
representation and compare against the existing center derivative controls
and exact Bessel fixtures. It must pass value AND derivative refinement;
small value error alone does not certify derivatives. Pin the box, node
orders and error criteria before sampling. Reuse the existing state-mode
ODE with dense radial output over the narrow windows rather than solving
again at each quadrature node.

The actual target remains the frozen finite-window matter-stress response
defined in the previous document. The interpolation is a computational
method, not a replacement observable. No state-window optimization for
larger effects, detector claim or gravitational-pole inference is justified.

## Reproduction

```
python3 scripts/scalar_compact_smearing_control.py
python3 -m unittest discover -s tests -p test_scalar_compact_smearing_control.py -v
```

Report: `data/derived/scalar-compact-smearing-v1/report.json`.
It retains every direct/transferred-derivative comparison, moments,
cancellation ratio, fixed tolerance and failed-run path. Tests check support,
parity, finite-difference derivative agreement and invalid widths.
No full-suite claim, source downloads, new black-hole modes or observations.
