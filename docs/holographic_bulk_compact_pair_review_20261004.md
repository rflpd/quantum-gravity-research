# Compact Paired Fold: Independent Review

October 4, 2026. **Finalized after parent audit.** Bounded analytic sidecar
to the [prospective route](holographic_bulk_compact_fold_next_20261004.md).
Only this new document is written. No numerical report, parent module,
frozen review, or source quadrature is changed or rerun.

The parent read the complete 449-line draft and found the fixed-width
joint majorants, short-distance residues and eta-uniform initial-pairing
argument consistent under the frozen inverse inputs. This records the
project audit, not external expert review or a novelty claim. Finalization
does not close the cap-bilinear uniform-jet gap or identify the ordered
functional with an original six-dimensional common-regulator limit.

## Findings

1. The proposed two minus signs survive, but the stated explanation of
   the radial sign needs correction: r=infinity is the UPPER radial face.
   Its minus sign comes from the advanced scalar's negative boundary
   coefficient, not a lower-face orientation. The initial face is lower.
2. At fixed admissible eta, there is an absolutely integrable JOINT
   cap/initial-slice majorant. It licenses inserting A_eta=H[F]+J_eta
   under the initial integral, for the actual continuum preparation and
   compact smooth positive-time external source. This is not an extension
   of the fixed-X cap theorem by assertion.
3. At initial time the complete Euclidean TT kernel is O(1/d), not
   O(d^-3) or O(d^-5). Its local singularity is integrable. An additional
   two-depth estimate below controls coincidence approaching the boundary.
   These estimates also prove removal of eta in the INITIAL PAIRING.
4. Full eta removal of the reduced paired functional is not certified
   here: a uniform cap-bilinear estimate after external smearing is still
   required. Neither that step nor arbitrary joint removal of the original
   Lorentzian radial and contour regulators follows from the fixed-width
   result. The known diagonal-regulator counterexample remains applicable
   to replacing the exact advanced response by a finite-width truncation.

## Domain and Inputs

Set N=r^2-1 and use the ORIGINAL wedge metrics

```text
g_L=-N dt^2+dr^2/N+r^2 dY^2,
g_E= N d tau^2+dr^2/N+r^2 dY^2,  t=-i tau,
dV_L=r dt dr dY,  dV_E=r d tau dr dY,
H[f]=nabla nabla f-g f.                                      (1)
```

All contractions are complex bilinear. U is the complete trace-corrected
fastest TT kernel G2, without 32pi G. Its cap indices are Euclidean and
its Lorentzian indices have the explicit Wick conversion. The specified
physical continuation, distributional TT identity and Euclidean inverse
normalization are inputs, as in the
[inverse review](holographic_bulk_inverse_projector_review_20261004.md).
No independently integrated scalar Hodge component is substituted for U.
No additional source-metric vertex or contact counterterm is included.

F is the actual SMOOTH CONTINUUM bra-plus-ket preparation, not a finite
node approximation. Its definitions and conformal weight are those in
the [cap review](holographic_bulk_cap_exhaustion_review_20261004.md):

```text
j_prep(s)=exp(-s-1/s-1/(2-s)),  0<s<2,
zc=exp(-s-.5+i phi),  w=i(zc-1)/(zc+1),
w=a tanh((Y+i tau)/2),  a=tan(pi/8),
J_R=(Omega_cyl/Omega_R)J_cyl,
Omega_R=a/(cosh Y+cos tau).                                  (2)
```

Its compact boundary support has |Y|<=1.112710 and a strict angular gap
eta_* approximately 1.067975 from tau=0 modulo 2pi. Work at
0<eta<eta_*, including eta=.35. The analytic support construction, not
rounded endpoints, defines eta_*. The zero extension at s=0,2 is smooth.

The external source j_R is fixed in C_c^infinity of the positive-time
right boundary wedge, with support contained in
[s_0,S_0] x [-M,M], s_0>0. It includes the correct conformal source weight.
The parent's specified plane bump, supported at s in (.7,1.3), b in
(1.7,2.3), is one example after the smooth change to boundary Rindler
coordinates. No limiting sequence of delta sources is considered.

q_A is the EXACT advanced scalar boundary pairing, with convention
q_A=-pi r j_R/2+O(r^-1) at a boundary point in the external source.
It is not a one-sided finite-eta integral. Define

```text
P_j(x)=integral j_R(b) K_W(x;b) db,                           (3)
```

with the mixed Wightman scalar on the same sheet as U. A causal scalar
or causal TT kernel is not a replacement for either Wightman factor.

The following preparation estimates, including regular polar frames at
r=1, follow from the explicit continuum source and are used below:

```text
|H_E F| <= C/r                   on a bounded Y cylinder,
|H_E F| <= C(r cosh Y)^-3        for |Y| sufficiently large,
|H_E F|+|nabla F| <= C r^-3      in a fixed angular band at the cut.
                                                               (4)
```

The last bound is uniform as tau approaches either bank of the cut.
Constants depend on the fixed source, not cap spatial cutoffs.

## Exact Causal Localization

For a bulk point (t,r,Y) to lie in the causal past of an external
boundary point (s,Y_b), it is necessary that

```text
0<=t<=s,
cosh(Y-Y_b)<=sqrt(1-r^-2) cosh(s-t).                         (5)
```

This follows from the null boundary denominator in the original Rindler
geometry. With any S>S_0 and enlarged transverse interval, q_A and its
derivatives vanish for t>S_0, r<coth S, or |Y|>M+S, on t>=0.
These are support statements about q_A, NOT about U. Thus horizon,
late-time and transverse faces vanish once their cutoffs lie outside
this support. The radial direction remains unbounded.

On Sigma_0, let Pi_0=N^-1/2 partial_t q_A and D_i be orthonormal spatial
derivatives. Smooth compact external smearing with s_0>0 gives

```text
|Pi_0|+|D q_A(0)| <= C r^-3,
r>=r_0>1,  |Y|<=M_0;  zero outside these spatial bounds.     (6)
```

One justification of the boundary estimate is particularly direct in
the plane chart: the exact future-root delta-double-prime expression
has R=sqrt(z^2+(v-b)^2). Wherever its source derivatives are nonzero at
initial time, R>=u_0>0 because the external source has a positive plane
time gap on its compact support. Its coefficient and derivatives are
therefore smooth functions of z^2; q_A=z^3 a(z^2,v,t) there. The conformal
map is regular on the bounded initial Y interval. This proves (6),
including the needed jets, without a finite-width approximation. The
time orthonormal derivative actually has an additional boundary power;
the weaker bound (6) suffices.

## Finite Lorentz-First Signs

Hold x in a finite cap with eta>0 and take
D=[0,t_*] x [r_l,R] x [-L,L]. Put V^a=U_x{}^{ab} partial_b q_A,
raising BOTH source indices with g_L. Source TT gives exactly

```text
integral_D U:H_L[q_A] dV_L
 = B_top-B_0+B_R-B_l+B_+-B_-,
B_0 = integral r dr dY U_x{}^{tb} partial_b q_A(0,r,Y),
B_R = integral dt dY r [N^2 U_x,rr q_r
                        -U_x,rt q_t+(N/r^2)U_x,rY q_Y]_(r=R).
                                                               (7)
```

Here every B is the positively parameterized coordinate-face integral;
the displayed signs supply its orientation. An oppositely oriented
Lorentzian contour branch reverses ALL the face signs. There is no extra
Wick i in (7), nor an additional discontinuity applied to the already
exact q_A. The Euclidean cap convention instead has
V_E^tau=i V_L^t; it must not be transplanted to a real Lorentzian face.

Choose t_*>S_0, r_l<coth S and L>M+S. All faces except B_R and B_0
vanish by (5). At fixed x in a compact cap and fixed eta the scalar
branch asymptotics of the full U give

```text
U_x,rr=(2/pi)r^-5 H_E,x[K_W]+O(r^-6 log r),
U_x,ri=O(r^-3 log r),  i=t,Y,
q_r=-pi j_R/2+O(r^-2),  q_i=O(r).
                                                               (8)
```

The errors are uniform on the compact time/transverse face integration
region and compact cap x. Consequently B_R tends to -H_E[P_j]. The
leading sign is (2/pi)*(-pi/2) on the UPPER radial face. In particular
the route's proposed formula is correct but its phrase "lower radial"
does not describe r=R. The exhausted Lorentz-first identity is

```text
I(x):=lim_R integral_D U:H_L[q_A] = -H_E[P_j](x)-B_0(x).      (9)
```

This is initially a locally uniform identity on finite caps. It is not
yet an estimate uniform on an exhausting cap, or uniform as eta->0.

## Joint Fixed-Width Bound

At initial time y=(0,r_y,Y_y), the mixed kernel is a real Euclidean H3
kernel followed by unit-modulus Wick factors on its observation time
indices. In orthonormal frames its chordal invariant is

```text
Z=r_x r_y cosh(Y_x-Y_y)-sqrt(N_x N_y) cos tau_x
 >= (1-cos eta) r_x r_y cosh(Y_x-Y_y).                       (10)
```

This uses eta<eta_*<pi/2. Since r_y>=r_0>1, there is also a strictly
positive hyperbolic distance between this slice support and the cap at
fixed eta, even when x approaches the polar axis. The full Euclidean
large-distance estimate |U|<=C(1+d)e^-2d therefore implies

```text
|U(x,y)| <= C_eta [1+log(r_x r_y cosh(Y_x-Y_y))]
                   /[r_x^2 r_y^2 cosh^2(Y_x-Y_y)].           (11)
```

Unlike a fixed-X estimate, (11) holds jointly as BOTH points escape.
It includes the r_x/r_y hierarchy and the overlapping transverse corner.

For sign and measure clarity, the initial contraction in (7) is

```text
B_0(x)=integral_Sigma dSigma
             [U_x,hat0hat0 Pi_0 - sum_i U_x,hat0hati D_i q_0],
dSigma=r_y/sqrt(N_y) dr_y dY_y.                             (12)
```

The measure is comparable to dr_y dY_y on (6). Multiplying (11) by
|H_E F(x)| dV_x and the norm in (6) gives, on bounded Y_x, the majorant

```text
C_eta r_x^-2 r_y^-5 (1+log r_x+log r_y) dr_x dr_y,            (13)
```

with finite angular/transverse factors suppressed. At large |Y_x| it
gives instead

```text
C_eta r_x^-4 r_y^-5 cosh(Y_x)^-5
 (1+log r_x+log r_y+|Y_x|) dr_x dr_y dY_x.                   (14)
```

Both are integrable. Polar regularity handles r_x=1; r_y never reaches
its horizon. Thus Fubini and dominated convergence apply to the complete
cap/initial pairing, independently of cap or slice spatial cutoff order.
They also give a useful uniform truncated-cap bound

```text
|A_eta(0,r_y,Y_y)| <= C_eta r_y^-2(1+log r_y),
initial pairing tail beyond r_y=R = O_eta(R^-4(1+log R)).     (15)
```

Integrating the pointwise identity from the frozen cap theorem is now
licensed by (13)-(15):

```text
integral_Sigma r dr dY A_eta{}^{tb} partial_b q_0
 = integral_Sigma r dr dY (H_L[F]+J_eta)^{tb} partial_b q_0.  (16)
```

J_eta retains its EXACT two complex endpoints, with the convention

```text
J_eta(X)=i integral r dr dY
 [U_+{}^{tb} partial_b F(+i eta)-U_-{}^{tb} partial_b F(-i eta)].
                                                               (17)
```

There is no replacement by a real initial jet in (16).

## Fixed-Width Reduced Functional

The scalar boundary denominator at cap x and external b is
L=r_x cosh(Y_x-Y_b)-sqrt(N_x) cosh(s+i tau_x), K_W=1/(8L^3).
For fixed eta and fixed compact external support, it is uniformly
separated from zero after division by r_x cosh Y_x. The compactified
limit has no zero: for a nonreal angular argument this follows from its
imaginary part, and at tau=pi its real terms have the same sign. The
interior and polar regions are regular. Differentiation yields

```text
|H_E[P_j](x)| <= C_eta (r_x cosh Y_x)^-3.                    (18)
```

Together with (4), this proves absolute convergence of
I_eta^cap=integral_Eeta H_E[F]:H_E[P_j] dV_E. Define the original
two-vertex functional with the following admissible ORDER:

1. Construct exact q_A with its causal boundary prescription.
2. Fix eta>0 and finite cap spatial cutoffs. Exhaust the Lorentzian
   region, using (5), then R->infinity in (8).
3. Exhaust cap and initial-slice spatial cutoffs. They can be taken in
   any order at this stage, by (13)-(14) and (18).

For this ordered functional D_eta^LF, the proven fixed-width reduction is

```text
D_eta^LF = -I_eta^cap
           -integral_Sigma r dr dY (H_L[F]+J_eta)^{tb} partial_b q_0.
                                                               (19)
```

This does not assert absolute convergence or arbitrary simultaneous
cutoff interchange of the original six-dimensional Lorentzian volume.
In particular it has not bounded the remainder in (8) after integrating
an already exhausted cap. That stronger statement is unnecessary for
the explicitly ordered definition, but would require a new estimate.

## Complete Kernel at Coincidence

The local estimate used for eta removal must concern the FULL kernel.
It can be checked directly from
[tensor_coefficients](../scripts/holographic_bulk_inverse.py), without
executing the parent's numerical routines. Put x=cosh^2(d/2), v=x-1.
The complete generating function in that file is

```text
g(x)=3(2x-3)/(32pi x^(5/2) sqrt(x-1))
      -3/(10pi) hypergeom(2,4;7/2;1-x).
```

The hypergeometric series is analytic at x=1. Hence
g=a v^-1/2+b+O(v^1/2), with termwise twice differentiable expansion and
a=-3/(32pi). The reconstruction uses g, g', g'', multiplied by sufficient
powers of v. In particular, with D=x(x-1),

```text
G1=[D^2 g''+4D(2x-1)g'+(12D+1)g]/3,
G3=-[2D^2 g''/3+8D(2x-1)g'/3+(8D+1)g]/2,
G4=-4D[D g''/4+(2x-1)g'+3g]/3,
G5=-(x-1)[x^2(x-1)g''/3+x(8x-5)g'/3+(4x-1)g],
G2=4G5-3G4.                                                (20)
```

Direct substitution gives the v^-1/2 residues divided by a:

```text
(G1,G2,G3,G4,G5): (-1/12,-1/4,-1/12,5/12,1/4).              (21)
```

There is no stronger singular power. The invariant tensor basis consists
of metrics, unit geodesic vectors and parallel propagators, all bounded
in Euclidean orthonormal frames. Thus |U|<=C/d for 0<d<=1. Directional
nonuniqueness of a unit geodesic vector at coincidence does not change
this bound. The regular remainder is controlled by the displayed local
series. This is stronger evidence than quoting an isolated generating
function or scalar branch. Standalone exact SymPy substitution reproduced
(21); no parent module was imported.

The large-distance reconstruction likewise gives
|U|<=C(1+d)e^-2d. Its asymptotic cancellation and differentiated expansion
are recorded in the
[exchange review](holographic_bulk_exchange_review_20261004.md).
Only the complete, locally integrable kernel with the stated inverse
extension is used; adding a new distribution supported at coincidence
would change this input and the inverse normalization.

## Initial Pairing as Eta Vanishes

At y on Sigma_0, the whole cap, including both shrinking endpoint bands,
is still real Euclidean geometry. We can improve on the eta-dependent
bound (11). In boundary charts let z be the depth of x, w that of y,
and u the TWO boundary-coordinate differences. For d>=1 the Euclidean
bound gives, with A=z^2+w^2,

```text
|U|<=C (zw)^2/(A+|u|^2)^2 [1+log((A+|u|^2)/(zw))],
integral_R2 du RHS
 = C pi (zw)^2/A [2+log(A/(zw))].                           (22)
```

The moment follows by polar integration; differentiation of
-(2+log((A+v)/(zw)))/(A+v) verifies its primitive exactly.

Near the boundary of the initial slice the preparation is source-free.
Here |HF(x)|<=C z^3, |Dq_0|+|Pi_0|<=C w^3, whereas the cap and slice
measures are z^-3 dz d^2b_x and w^-2 dw db_y. After (22), the joint
integrand is bounded by

```text
C z^2 w^3/(z^2+w^2) [2+log((z^2+w^2)/(zw))] dz dw db_y.     (23)
```

This is integrable, including either hierarchy z/w->0 or infinity.
For d<=1, z and w are comparable and the hyperbolic integral of 1/d over
a unit three-dimensional ball is bounded. First integrating x gives
O(w^3) from HF, then multiplying by w^3 w^-2 gives O(w^4 dw db_y).
This explicitly controls equal-time coincidence approaching infinity,
not just coincidence in a fixed compact set.

Near the preparation support, HF may only be O(z), but that support is
separated from the boundary of Sigma_0. The kernel then contributes
O(z^2 w^2(1+|log z|+|log w|)); with both measures the bound is
O(w^3(1+|log z|+|log w|) dz dw). It is again integrable. The remaining
boundary patches have either the same separation or the improved
normalizable source bound. The slice has compact Y support. Interior
coincidences are integrable by (21), and its horizon is absent by (5).

Consequently the cap/initial absolute integral has a majorant independent
of eta down to zero. Applying the full Euclidean inverse on this actual
smooth source, with observation time-index Wick conversion, gives

```text
lim_(eta->0) integral_Sigma r A_eta{}^{tb} partial_b q_0
 = integral_Sigma r H_L[F]^{tb} partial_b q_0,
lim_(eta->0) integral_Sigma r J_eta{}^{tb} partial_b q_0 = 0. (24)
```

The integrals include dr dY. Cap and initial spatial exhaustion may be
interchanged with eta removal for THIS pairing. No positive-time
pointwise join limit or boundary-observation uniformity is asserted.

## Remaining Gap and Failure Boundary

Equation (24) does NOT remove eta from all of (19). A remaining sufficient
estimate is a one-sided, uniform bound for the externally smeared scalar
and its Hessian at the shrinking cap endpoints, including the radial
corner. On each source-free boundary chart near the cut it would suffice
to prove P_j=z^3 p_j with a uniformly bounded finite jet of p_j as
z->0 and Euclidean time e->0 from either prescribed bank, together with
bounded interior jets and the transverse tail of (18). This would
dominate I_eta^cap and identify its bankwise eta=0 integral.

There is a plausible local route, but it is not used as a theorem here:
in a plane chart the scalar denominator is
z^2+(v-b)^2+(e-i s)^2, and its derivative in external time is
-2s-2i e. Compact positive-time support keeps this derivative nonzero.
A uniform distributional pullback argument, including derivatives in
z^2,e,v and the smooth conformal weights, should be applied BEFORE
removing e. Pointwise fixed-z boundary values alone do not establish the
joint jet bound. This is the smallest remaining cap-bilinear derivation,
not a missing local TT coincidence estimate. No proof of that scalar
uniform-jet assertion is claimed in this bounded review.

Even after that step, identifying an arbitrary common-regulator original
six-dimensional limit with D_eta^LF would need a uniform integrated
Lorentzian outer-face remainder; (8) alone is not that estimate. The
cap bilinear also has its own time faces. It must not be replaced by a
radial-only Ward expression or canceled against (24) without deriving
the bank discontinuity and its signs.

There is a concrete counterexample to an adjacent, tempting shortcut.
For the finite-width one-sided scalar used in the frozen
[challenge](holographic_bulk_boundary_challenge_20261004.md), eta=kappa z
changes its boundary coefficient by

```text
rho(kappa)=1-3 beta/2+beta^3/2,
beta=kappa/sqrt(1+kappa^2),
rho(1)=1-5/(4sqrt(2)) != 1.                                 (25)
```

Compact smooth external smearing does not remove that local coefficient
error where the source is nonzero. Thus a finite-width surrogate cannot
be silently exchanged for exact q_A in a joint radial/contour limit.
It is not a counterexample to (19), which uses exact q_A first.

The preparation gap, external positive-time gap, continuum smoothness,
corrected complete kernel and stated inverse/contact scheme are genuine
assumptions. Removing any of them requires a new argument. No bound here
is uniform in infinite boost, expanding external support, source delta
limits, or observation time extending to infinity. The original modular
weight, endpoint terms, physical adaptation and full fold remain undone.
Parent finite-box or radial exploratory numbers are not premises of any
analytic estimate in this review. Numerical validation of the entire
collapse remains outstanding: the parent reports that an ordinary
rectangular initial-face grid fails by more than 200% and is testing
source-centered polar integration. Neither a successful full-collapse
comparison nor a mathematical counterexample is inferred from that
unqualified quadrature.

## Finalization Checks

Local Markdown links and code fences were checked. The four frozen
cap-exhaustion, Rindler-boundary, boundary-challenge and original-boundary
review hashes match their pre-review values. The read-only coefficient
source `scripts/holographic_bulk_inverse.py` has SHA-256
`3e765cc0ee7681c2c8e21913b0f5564f8cd5bfe1809f1b7a373a8b0c539e7552`
at finalization. No parent numerical routines were run for these checks.
