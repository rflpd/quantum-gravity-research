# Actual-Source Cap Spatial Exhaustion

October 4, 2026. Independent bounded analytic sidecar. Only this document
was written. The accepted graph/challenge reviews remain frozen. No
parent module, source quadrature, cap-face numerical calculation, report,
or test suite was run. This proof concerns the continuum prepared source
at a fixed nonzero cap width, not a full Lorentzian fold.

## Result and Exact Domain

For the actual smooth compact prepared source, the complete corrected TT
kernel on its physical mixed Euclidean/Lorentzian sheet, and the declared
bulk-only source scheme, the spatially exhausted cap obeys

```text
A_eta(X)=H_L[F](X)+J_eta(X).                                 (1)
```

This is proved at every fixed `0<eta<eta_*`, in particular eta=.35.
Here eta_* is the actual source's angular gap from the preparation cut,
specified below. Observation X lies in a fixed compact interior part of
the Lorentzian right wedge. Its real time T may range over any fixed
compact interval; no pre-boundary-arrival restriction is needed while
eta stays positive. Constants are uniform for
`eta in [eta_0,eta_1]`, `0<eta_0<=eta_1<eta_*`.

The radial face tends to `H_L[F]`, the small horizon/polar face vanishes,
and both transverse faces vanish. The exact complex-endpoint join
J_eta is absolutely convergent and is NOT replaced by initial jets.
The cap volume is also absolutely convergent for this smooth continuum
source. All spatial cutoffs may therefore be exhausted in any order or
along any simultaneous sequence at fixed eta. A quantitative sufficient
error bound is given in (19).

No uniform eta->0 estimate, observation-to-boundary limit, infinite
modular limit, physical state adaptation, or complete diagram is claimed.
The previous graph theorem is not integrated through a cap to obtain (1).

## Inputs and Normalization

Read the actual source definitions in
[metric.source_grid](../scripts/holographic_bulk_metric.py) and
[join.source_jet/source_hessian](../scripts/holographic_bulk_join.py),
the [compact source protocol](holographic_bulk_source_compact_protocol_20261001.md),
[inverse argument](holographic_bulk_inverse_argument_20261004.md),
[inverse review](holographic_bulk_inverse_projector_review_20261004.md),
[cap/exchange review](holographic_bulk_exchange_review_20261004.md),
[join review](holographic_bulk_join_review_20261004.md), and
[global review](holographic_bulk_global_review_20261004.md).
The finite-domain Wick/face convention was also checked read-only in
[join.cap_ward](../scripts/holographic_bulk_join.py) and
[finite fold](../scripts/holographic_bulk_fold.py).

Use radius one, `N=r^2-1`,

```text
ds_E^2=N d tau^2+dr^2/N+r^2 dY^2,  dV_E=r d tau dr dY,
t=-i tau,  H[F]=nabla nabla F-g F.
```

U is G2 without `32pi G`, with observation indices already converted to
Lorentzian covariant indices, and source indices Euclidean unless marked
L. The complete trace-corrected fastest kernel, its distributional Ward
identity, and its inverse normalization are inputs. Isolated scalar
Hodge pieces are used only for boundary asymptotics, not as separately
integrated bulk kernels.

For finite cutoffs define

```text
E_(eta,delta,R,L)={eta<=tau<=2pi-eta,
                  1+delta<=r<=R, |Y|<=L},
A_(eta,delta,R,L)(X)=integral_E dV_E U_X{}^{ab} H_E[F]_ab,
V^a=U_X{}^{ab} partial_b F.
```

The source contraction is complex bilinear. Stokes and source TT give

```text
A_cut=B_R+B_inner+B_Y+ +B_Y-+J_(eta,cut),
J_(eta,cut)=integral r dr dY
 [V^tau(2pi-eta)-V^tau(eta)].                                (2)
```

Upper coordinate faces have positive signs; lower faces have negative
signs. The cap measure is d tau with no additional overall i. Restoring
the canonical mixed-leg normalization later gives `h_cap=3G A_eta`;
source-variation and unit-composite factors are separate conventions.

## Actual Source and Strict Cap Inclusion

Write `a=tan(pi/8)` for the ball parameter, and

```text
j(s)=exp(-s-1/s-1/(2-s)),  0<s<2,
zc=exp(-s-.5+i phi),
w=i(zc-1)/(zc+1),
Omega_cyl=2|zc|/|1+zc|^2.
```

The continuum ket measure represented by source_grid is
`Omega_cyl^3 j(s) ds d phi/(2pi)`, pushed forward to w. Indeed its
Gauss weight `wu*wv/2` represents `ds d phi/(2pi)`.
Equivalently `J_cyl=j/(2pi)` and `J_plane=Omega_cyl J_cyl`.
The bra is the reflected copy. The source is flat at s=0,2, so its
zero extension is C-infinity, not a sharp annular source.

The actual boundary Rindler map and conformal weight are

```text
q=(a+w)/(a-w)=exp(Y+i tau),
w=a tanh((Y+i tau)/2),
Omega_R=a/(cosh Y+cos tau),
J_R=(Omega_cyl/Omega_R) J_cyl                                (3)
```

on each source copy. This is the weight-one source convention at
dimension three. Both maps and their conformal factors are smooth and
nonzero on the source support. The compact source avoids the poles of
these charts. The primary kernel transforms oppositely so that
`F(X)=integral J_R(b) K_R(X;b) d tau dY` has precisely the original
plane-source normalization.

The image of the outer disk `|zc|<=exp(-.5)` is contained in the q disk
with

```text
c=(a^2-1)/(a^2+1)-i [2a/(1+a^2)]coth(.5),
R_q=[2a/(1+a^2)]csch(.5),  |c|^2-R_q^2=1.
```

The source annulus is a subset of this disk. It lies strictly below the
real q axis since `-Im c>R_q`. Let `theta_c=arg c in (-pi,0)` and
`alpha_q=atan(R_q)`. Tangency from the origin and the radial extrema of
the disk give

```text
|Y|<=L_s:=asinh(R_q),
theta_c-alpha_q<=arg q<=theta_c+alpha_q,
eta_*:=-(theta_c+alpha_q)>0.                                (4)
```

The ket angles are taken modulo 2pi; the bra is their reflection.
Thus all source support lies strictly between eta and 2pi-eta whenever
`eta<eta_*`. The parent's supplied endpoint values put eta_* near
1.06797495239 and L_s near 1.11270981588; they are not needed as numerical
premises. In particular eta=.35 is safely admissible. The disk formulas
also leave a positive gap from tau=pi for this source. No source is lost
at a cap edge or at either Y endpoint.

For a direct analytic check of admissibility at .35, set
`alpha=(1+a^2)/(2a)=sqrt(2)`, `beta=(1-a^2)/(2a)=1`.
The endpoint separation condition is

```text
(alpha+beta cos eta)tanh(.5)-sin eta>0.
```

It holds at .35 already using `tanh(.5)>.4`, `sqrt(2)>1.4`,
`cos(.35)>1-.35^2/2`, and `sin(.35)<.35`. This also gives a positive
neighborhood of admissible widths without relying on rounded support
endpoints.

## Source Regularity and Decay

The angularly integrated source_jet expression gives useful exact
bounds. In the Euclidean cap put

```text
v_h=sqrt(r^2-1),  P=v_h cos tau,  Q=v_h sin tau,
u=alpha r cosh Y+beta P,
ell=s+.5,  ch=cosh ell,  sh=sinh ell,
a_+/-=u ch +/- Q sh,
spatial=u^2-Q^2-1.
```

This is the code's analytic substitution `t=-i tau`. A real hyperbolic
embedding gives
`spatial=(r sinh Y)^2+(beta r cosh Y+alpha P)^2>=0` and `u>|Q|`.
For BOTH terms in the source expression,

```text
d_+/-=a_+/-^2-spatial=1+(u sh +/- Q ch)^2>=1,
n_+/-=2 a_+/-^2+spatial,
F=integral_0^2 ds j(s) sum_(+/-) n_+/-/[16 d_+/-^(5/2)].     (5)
```

All fractional powers in this Euclidean cap expression are positive
real powers. Thus the source's principal powers agree with the physical
Euclidean sheet throughout the cap. No angular branch reset is being
used to cross a zero of d.

Near the polar axis r=1, (5) is smooth in regular Cartesian coordinates
(P,Q,Y), because `r=sqrt(1+P^2+Q^2)` and every d is positive. The
coordinate singularities of F_r or source tensor components in polar
coordinates are not field singularities.

Put `W=r cosh Y`. Outside a fixed `|Y|<=L_0`, uniformly for all r>=1
and cap angles, `u` is comparable to W and `|u sh +/- Q ch|>=c W`.
This follows from `sh>=sinh(.5)>0`, `|Q|<=r`, and `u~alpha r cosh Y`.
Differentiating (5) in regular Euclidean orthonormal frames then gives,
for every fixed finite derivative order k,

```text
|nabla^k F|<=C_k W^-3,  |Y|>=L_0.                          (6)
```

Derivatives of the embedding coordinate functions are O(W); their
additional numerator powers are compensated by the differentiated
denominators. This supplies a bound uniform in the overlapping
`r->infinity, |Y|->infinity` corner.

On each time face tau=eta or 2pi-eta, the strict source gap similarly
gives `|u sh +/- Q ch|>=c_eta W` for ALL r,Y. In fact, after division
by `r cosh Y`, the minimum is bounded below by the smaller of
`alpha sh` and `(alpha+beta cos eta)sh-sin eta ch`; these are positive
for the stated admissible widths. Consequently

```text
|nabla F|+|H_E[F]|<=C_eta W^-3                              (7)
```

on both endpoints. Constants are uniform on a closed interval of
admissible eta values. The fixed finite derivatives needed below obey
the same bound.

Finally, on a fixed compact boundary cylinder patch, smoothness of J_R
gives the usual dimension-three scalar expansion, here with `rho=1/r`:

```text
F=pi J_R/(2rho)+(pi rho/8)(Delta_cyl-1)J_R
        +O_(C^k)(rho^3(1+|log rho|)),
Delta_cyl=partial_tau^2+partial_Y^2.                        (8)
```

The -1 comes from this Rindler defining function, not a flat-space
Taylor coefficient. Substitution in the Euclidean scalar equation
checks it: for `F=A/rho+rho B`, the order-rho coefficient of
`(Box-3)F` is `-A+Delta_cyl A-4B`.
The differentiated smooth-source Poisson expansion justifies the
remainder. Its Hessian cancellation gives
`|H_E[F]|_orth<=C/r` in this collar, while `|nabla F|_orth<=C r`.
For example `H_rho rho[A/rho]=0` exactly and
`H_rho rho[rho B]=-2rho B/(1-rho^2)` for radially constant A,B.
The leading growth of F must not be used as a bound for H without
this cancellation.

## Uniform Mixed-Kernel Control at Fixed Width

Write the observation `X=(T,r_X,Y_X)`, `a_X=sqrt(r_X^2-1)`.
For the Euclidean source point, the invariant is

```text
Z=r_X r cosh(Y-Y_X)-a_X sqrt(r^2-1) cosh(T+i tau).            (9)
```

The sign of its imaginary part follows the fixed mixed ordering.
At T=0 the pairs are Euclidean separated. Continuing real T to a fixed
compact range crosses neither Z=1 nor Z=-1 for cap angles away from
0 and 2pi. Indeed `Im Z=-a_X sqrt(N) sinh T sin tau`. It can vanish
only at T=0, tau=pi, or r=1; in each case the real Z is strictly greater
than one on this fixed-width cap. At T=0 this is the separated real
hyperbolic distance, with a uniform gap because eta>0 and r_X stays
away from 1. At tau=pi or r=1 the inequality is immediate.

There is also uniform large-distance control. Divide (9) by
`r cosh(Y-Y_X)` and write
`k=sqrt(1-r^-2)/cosh(Y-Y_X) in [0,1]`. The resulting expression
`r_X-a_X k cosh(T+i tau)` never vanishes: its possible zero-imaginary
cases have positive real part. Compactness in k, the observation, and
the cap angle therefore gives

```text
c W<=|Z|<=C W,  W=r cosh Y.                                (10)
```

On bounded W the distance from Z=+/-1 is positive; on large W use (10).
This proves a separated complex domain uniformly over the ENTIRE cap,
not just a finite box. The physical branch is continued from T=0 with
the separate roots and logarithm of the global argument. It passes
between the two banks through positive Z at tau=pi, with no additional
modular winding. Resetting constituent branches after an extra winding
is not covered.

The complete fastest kernel has all geodesic coefficients bounded by
`C(1+log W)W^-2` at large W, with the differentiated generating-function
cancellations of the inverse argument. Its observation geodesic vectors
and source-to-observation transports are bounded in fixed observation
frames and regular Euclidean orthonormal source frames. To see the latter
without assuming positive norms for a complex transport, use real
hyperbolic polar coordinates `y=cosh v o+sinh v n`. A unit source
angular vector has bounded embedding components. Its transport is

```text
P_(y->X) e=e+<X,e>(X+y)/(1+Z).
```

Both `<X,e>` and `(X+y)/(1+Z)` are bounded. For the radial unit vector
`e_v=sinh v o+cosh v n`, use
`<X,e_v>=-Z+O(exp(-v))` and `e_v-y=O(exp(-v))` to cancel its large
embedding components in the same formula. Equation (10) supplies the
denominator bound. The observation geodesic vector is bounded for the
same reason. On bounded W, regularity and separation suffice. Hence

```text
|U_X|_orth<=C_eta (1+log W) W^-2.                           (11)
```

The norm means component absolute values, with only the source measured
in a real Euclidean orthonormal frame. The observation tensor is fixed
in a smooth frame on its compact set. The same needed finite observation
derivatives are controlled by the separated analytic domain.

This is a fixed-observation complex-kernel estimate proved directly on
the cap. It does not integrate the earlier Lorentzian graph theorem
over observation points.

## Three Spatial Faces and the Exact Join

### Outer Radial Face

On any fixed compact `(tau,Y)` patch of this separated cap, the analytic
inverse asymptotics in the Rindler defining function rho are uniform:

```text
U_X,rho rho=(2/pi)rho H_X[K_R(X;tau,Y)]
                    +O(rho^2(1+|log rho|)),
U_X,rho i=O(rho(1+|log rho|)),
U_X,ij=O(1+|log rho|).                                    (12)
```

One way to obtain (12) is to expand the analytic scalar Hodge piece
`(1/2)H_X H_y G3`, with `G3=rho^3 K_R/(2pi)+O(rho^5)`, and use the
normal-normal/mixed geodesic identities on the even/log residual. The
factor `H_y,rho rho rho^3=8rho+O(rho^3)` fixes the leading coefficient.
Explicitly, with
`mathcal_L=r_X cosh(Y-Y_X)-a_X cosh(T+i tau)`, the boundary kernel is
`K_R=1/(8 mathcal_L^3)`. Since `Z=r mathcal_L+O(r^-1)` and
`G3~1/(16pi Z^3)`, its coefficient follows without fitting a radial flux.
The source coordinate change differs from a geodesic defining function
only at order rho^3. Because (9)-(10) are separated, the convergent
large-Z expansions and all coefficients have uniform bounds on this
patch. There is no Lorentzian boundary distribution to interchange with
the cap integral in (12).

In r coordinates, (12) gives
`U_rr=(2/pi)r^-5 H_X[K_R]+O(r^-6 log r)` and
`U_ri=O(r^-3 log r)`. The outward radial density is exactly

```text
r V^r=r N^2 U_rr F_r+r U_r tau F_tau+(N/r)U_rY F_Y.          (13)
```

There are no Euclidean minus signs between these source contractions.
To compare directly with the parent's Lorentz-component flux, hold the
already converted observation indices fixed. Since `t=-i tau`,

```text
U_E,r tau=-i U_L,rt,  F_E,tau=-i F_L,t,
U_E,r tau F_E,tau=-U_L,rt F_L,t,
r V_E^r=r [N^2 U_L,rr F_L,r-U_L,rt F_L,t
                         +(N/r^2)U_L,rY F_L,Y].
```

Thus the positive Euclidean mixed term in (13) is exactly the negative
time-raised Lorentzian term used by the parent, evaluated at complex
source time. There is no additional i on a radial face. The separate
`V_E^tau=i V_L^t` factor belongs only to the cap time faces in (18).
Using (8), its first term tends to `J_R H_X[K_R]`; its leading radial
factor is `(1-R^-2)^2`. Each remainder or mixed term is
`O((1+log R)/R)` on a fixed boundary patch.

The large-|Y| complement is uniform as well. From (6),(11), the absolute
radial density there is at most

```text
C R sqrt(R^2-1) (1+log(R cosh Y))/(R cosh Y)^5.              (14)
```

Its integral is `O(R^-3(1+log R))`, and this remains an upper bound
after truncating at any L. Thus (12) need only be used on a fixed
compact Y patch containing the actual source. For all sufficiently
large L,

```text
B_R=integral_cap d tau dY J_R H_X[K_R]
           +O((1+log R)/R)
   =H_L[F](X)+O((1+log R)/R),                              (15)
```

uniformly in L. The last equality uses the full actual source support
inside the cap and the physical scalar continuation in (3); it is not
analytic continuation of an already integrated unrestricted tensor
convolution. If the cap cut through the source, this last equality
would fail and the following endpoint bounds would also need revision.

### Horizon/Polar Face

Use `v_h=sqrt(r^2-1)`. Near the axis the metric is
`dv_h^2/(1+v_h^2)+v_h^2 d tau^2+(1+v_h^2)dY^2`, regular in P,Q.
Both U and F extend regularly across P=Q=0. The observation-source
invariant there is `r_X cosh(Y-Y_X)>1`, uniformly on the observation
compact set. The radial current density satisfies

```text
r V^r=v_h V^(v_h),
|V^(v_h)|<=C (1+log cosh Y)(cosh Y)^-5
```

after enlarging the constant on a compact Y interval. This combines
regularity near the axis with (6),(11) in the Y tails. The inner face
therefore obeys

```text
|B_inner|<=C sqrt((1+delta)^2-1)=O(sqrt(delta)),             (16)
```

uniformly in L. It is a small Euclidean polar tube, not a claim that
all Lorentzian horizon charges vanish. A full-circle cancellation could
give a stronger rate, but is not used for this angularly truncated cap.

### Transverse Faces and Time-Face Join

At fixed Y, the induced Euclidean face density is `d tau dr`. The unit
normal is along `r^-1 partial_Y`, so `r V^Y` is the orthonormal current
component. Equations (6),(11) imply

```text
|r V^Y|<=C (1+log(r cosh L))/(r cosh L)^5,
|B_Y+|+|B_Y-|<=C(1+L)exp(-5L).                            (17)
```

The r integral has been bounded on the WHOLE interval `[1,infinity)`;
therefore the estimate is uniform in delta and R. This explicitly
controls the transverse/radial and transverse/polar corners.

The join is retained at its exact complex endpoints. Wick conversion
gives `V_E^tau=i U_L^{tb} partial_b F_L`. With U_+ at source t=+i eta
(relative time T-i eta) and U_- at source t=-i eta, define

```text
J_eta=i integral_1^infinity r dr integral_R dY
 [U_+{}^{tb} partial_b F_L(+i eta,r,Y)
  -U_-{}^{tb} partial_b F_L(-i eta,r,Y)].                   (18)
```

This is exactly the upper-minus-lower time term in (2). The scalar
periodicity needed to identify tau=2pi-eta with t=+i eta follows from
the regular Euclidean expression (5); it is not a permission to reset
a tensor branch. The tensor banks remain those of (9).

For EACH endpoint separately, (7),(11) bound its absolute coordinate
density by

```text
C_eta r/sqrt(r^2-1)
       * (1+log(r cosh Y))/(r cosh Y)^5 dr dY.
```

It is integrable at infinity, at both Y ends, and at r=1. Near the axis,
`r dr=v_h dv_h` cancels the `1/v_h` from the time unit vector, leaving
an integrable dv_h density. Thus (18) exists absolutely, with cutoff
errors bounded by `C_eta[sqrt(delta)+R^-4(1+log R)+(1+L)e^-5L]`.
The exact endpoint time derivatives need not vanish. Reflection symmetry
does not justify substituting `partial F(0)` at finite eta.

## Exhaustion, Corners, and Limit Order

The volume itself has an integrable majorant. On compact Y near the
conformal boundary, (8),(11) give

```text
r |U:H[F]| dr d tau dY <= C(1+log r)r^-2 dr d tau dY.
```

In the Y tails, (6),(11) give
`C r(1+log W)W^-5 dr d tau dY`; near the polar axis both fields are
regular and `r dr=v_h dv_h`. These bounds prove absolute convergence
uniformly on the stated compact observation set and eta interval.
There is no observation-point coincidence inside this separated cap.

Combining the finite identity (2) with (15)-(18) yields, for R,L large
and delta small,

```text
|A_(eta,delta,R,L)-H_L[F]-J_eta|
 <= C_eta [sqrt(delta)+(1+log R)/R+(1+L)exp(-5L)].            (19)
```

This holds componentwise, or in any fixed observation-frame tensor norm.
It proves (1). Its constants are not certified numerical error bars.

The precise admissible order is: choose the smooth continuum source,
the physical sheet, a fixed positive eta below its source gap, and a
fixed compact observation domain FIRST. Then send `delta->0`, `R->infinity`
and `L->infinity` in any order, or simultaneously with no ratio condition.
All three face bounds and the endpoint error bound are uniform in the
other spatial cutoffs, so no hidden corner coefficient is left by this
choice. One can alternatively take L first, then delta, then R; the
answer is identical.

The use of corners here is only coordinate Stokes for the single current
U grad F. Smoothly rounding intersections produces no extra term under
the displayed integrable bounds. It does not derive or discard corner
momenta in a gravitational action, or current improvements in a later
Einstein/symplectic rewriting.

## Obstructions and Claim Ceiling

The following distinctions are required for this result:

1. **Continuum source versus quadrature.** Equation (5) means the exact
   s integral. At fixed order, source_jet replaces it by a finite sum of
   angularly integrated source rings; source_grid at fixed orders is a
   finite point quadrature. They are not themselves the smooth source
   used in the C^k and volume-majorant estimates. They are valid finite-
   cutoff numerical approximations, but this proof does not assert its
   smooth-source constants are uniform in those discretizations. A safe
   numerical interpretation refines source quadrature at each fixed
   spatial cutoff before appealing to the continuum exhaustion. A
   separate weak-source argument would be needed to promote a fixed-order
   source approximation directly to an exhausted cap theorem.
2. **Physical sheet.** Source denominators in (5) are positive throughout
   the Euclidean cap. The tensor is continued from T=0 according to (9).
   Additional modular windings, independent principal-branch resets, or
   removal of the angular gap invalidate the separated-domain argument.
3. **Source scheme.** The bare bulk response is finite by the displayed
   estimates, although H[F] itself is not an L2 source. No subtraction is
   needed for this particular fixed-X bulk convolution. Nevertheless
   finite source-metric vertices, composite mixing, or counterterm
   currents in a different renormalized source prescription could add to
   the physical mixed leg. Equation (1) is in the declared bulk-only,
   leading-primary scheme; it does not establish that scheme's complete
   interacting variational principle.
4. **Eta removal.** Constants in (10)-(19) may grow as eta->0 when direct
   and reflected real null surfaces return. Thus no arbitrary joint
   eta/spatial limit follows. Removing eta would require a separate
   join/contour convergence argument on the intended observation domain.
   This sidecar stops at fixed positive eta and makes no eta->0 extension,
   either before or after boundary arrival.

The result leaves the complete Lorentzian fold, observation integration,
projector/constraint flux Q=L A, other contour faces and endpieces,
infinite modular range, interacting state/reference map, matter and other
placements, entropy/surface matching, and full renormalized order-G
calculation undone. No adaptation or full-completion claim follows.

## Verification and Preservation

In-memory symbolic checks verified the source denominator identity in
(5) using `ch^2-sh^2=1`, the radial Hessian cancellation, the Euclidean
scalar subleading coefficient, and the exact leading radial-flux factor
`(1-R^-2)^2`. No parent module was imported or numerical evidence rerun.
The primary work here is the analytic separated-domain, tail and face
estimates, not another precision comparison.

Frozen graph-review SHA256 read at entry:
`4e6bde07ffe6fbd209ba969fd68a9b3f72afc34bc78bdca69e27a74e044d536e`.
Frozen challenge SHA256 read at entry:
`580876c5f1843ccd3a69ecc9e6894272f83512abb0efd791fe78c1289c590b35`.
Both frozen hashes were unchanged at finalization. Local links, ASCII
encoding and balanced code fences in this new sidecar were checked.
