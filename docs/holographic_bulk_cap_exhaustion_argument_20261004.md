# Actual Prepared Cap: Support and Spatial Faces

October 4, 2026. This continues the full reconstruction objective, after
the [finite double-fold test](holographic_bulk_fold_results_20261004.md).
The [protocol](holographic_bulk_cap_exhaustion_protocol_20261004.md) freezes
thresholds, source, observation and retained failed branches. The analytic
spatial exhaustion is assigned to a separate review; this numerical
argument does not assume that review's outcome.

## Actual Source in the Original Cap

The source is unchanged: smooth compact cylinder profile
`j(s)=exp(-s-1/s-1/(2-s))`,0<s<2, Euclidean preparation gap .5,
uniform angular density1/(2pi), with its reflected bra and frozen
leading-primary conformal weights. Put zc=exp(-s-.5+i phi) and
w=i(zc-1)/(zc+1). In the original ball/interval chart, a=tan(pi/8),

```text
q=(a+w)/(a-w)=exp(Y+i tau),
w=a tanh((Y+i tau)/2),
Omega_R=|dw/d(Y+i tau)|=a/(coshY+cos tau).
```

The disk |zc|<=r0=exp(-.5) maps to a disk with center and radius

```text
c=(a^2-1)/(a^2+1)-i[2a/(1+a^2)]coth(.5),
R=[2a/(1+a^2)]csch(.5), |c|^2-R^2=1.
```

These follow directly from the circle image of the fractional linear
map `q=((a+i)zc+(a-i))/((a-i)zc+(a+i))`. The disk does not contain0.
Its extremal moduli are sqrt(1+R^2)+/-R, so |Y|<=asinh(R), and its
angular half-width is atan(R). The ket occupies the lower q half-plane;
reflect the interval for the bra. The annulus of actual support is a
subset of this disk, so these are rigorous enclosing bounds, not fitted
extrema of the sampled source grid.

Numerically |Y|<=1.11270981588. Bra tau is enclosed by
[1.06797495239,2.93938718443], ket by[3.34379812274,5.21521035479].
Thus the entire actual source is inside the cap [.35,2pi-.35] and is
separated from its joins and from the polar-coordinate infinity at tau=pi.
The source itself, extended by zero, is smooth and compact in these
boundary coordinates. This statement is about the Euclidean source;
it is not a compact-support assertion about a finite-width bulk kernel.

With Omega_cyl=2|zc|/|1+zc|^2, the source transforms as
`J_R=Omega_cyl J_cyl/Omega_R`. Independently, the complex conformal
derivative has magnitude
`|4ia zc/((a^2-w^2)(1+zc)^2)|=Omega_cyl/Omega_R`.
The scalar F and its gradients in production remain the same angularly
integrated compact source used in the preceding join and fold batches.

## Finite Spatial Face Computation

Fix observation(T,r,Y)=(.6,2.4,.35), cap time t=-i tau and eta=.35.
Use the COMPLETE corrected TT covariance with its continued closed
generating function and Lorentz source metric g=diag(-N,1/N,r^2).
For each observation tensor component, the coordinate flux density is

```text
r U_mn,ab g^ac g^bd partial_d F.
```

The outward radial face uses c=r with positive sign, the horizon face
the opposite sign. The two transverse faces use c=Y with opposite
signs. The two cap-time faces use c=t and the additional factor i
from partial_t=i partial_tau. The lower cap face is negative and the
upper positive. All complex source endpoint derivatives are retained.

Each face is evaluated independently. The outer radial face is compared
to the unfitted actual-source H[F] at the observation. Horizon and
transverse fluxes are tested for approach to zero, not for approach to
H[F]. Exact time-face sums are recorded as J_eta and are NOT discarded
or replaced by their eta=0 initial-data proxy. The normalized metric
response would be the six-face sum if the regulated Ward identity and
all spatial limits are qualified; a full-volume computation on these
larger regions is not claimed from the earlier finite-box control.

Use r=cosh(chi) for radial integrations on time/transverse faces; the
Jacobian sinh(chi) is retained. Radial-face integrations have finite Y
windows and cap-time panels containing the support endpoints. Source,
surface quadrature and finite-window changes are separate uncertainties.
The positive-radius target differences are cutoff differences, not
quadrature error estimates or a fitted extrapolation.

## Arithmetic and Verification

Extended-precision geometry/raw tensor contraction limits large-radius
cancellation. Three separated full fluxes are checked with50-digit
derivatives of the invariant, the scalar generating function and the
actual finite-quadrature source. This is different from checking only
the scalar coefficient or trace. A tiny trace cannot certify quadrature.

The factored gradient replaces d^(5/2),d^(7/2) by integer powers times
the SAME principal sqrt(d). It is algebraically identical to the frozen
helper and tested across both cap banks. The old helper is unchanged.
Source quadrature remains finite; neither50-digit control arithmetic
nor a2x local speedup certifies all integrated digits.

## Analytic Obligation and Limits

The intended analytic claim at fixed eta is a spatially exhausted cap
response H[F]+J_eta, with vanishing horizon/transverse faces and the
outer radial source pairing H[F]. This still requires bounds uniform
over the cap coordinates and a stated order of cutoffs, including corners
and continued banks. It is not established by the plotted trends alone.
The independent review must supply or reject that claim.

The existing Rindler graph theorem is fixed-observation and compact-test;
it cannot silently be integrated through a cap boundary. The diagonal
finite-width scalar counterexample also remains valid. No arbitrary
joint eta/radial limit, full Lorentzian fold, infinite modular integral,
surface charge matching, same-order counterterm/matter completion,
state transfer, unfitted total entropy comparison or new physics follows
from this batch. Canonical factors and the source-variation sign remain
outside the normalized numerical face components.
