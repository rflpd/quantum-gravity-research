# Actual n=2 fold coefficient and unique critical image

2026-10-30. Full reconstruction goal ACTIVE and incomplete. The previous
turn made progress by proving smooth-mean dependence and isolating FM3.
This batch evaluates that original coefficient numerically and proves the
witness has no other coincident critical branch on the smooth cover.
The sign remains UNCERTIFIED: numerical agreement is not an error theorem.

## Exact receipts and formula scope

- Critical-image review:
  `1f0535591fce9809585a01022258a7b99903ec33edb1af9bf82e2b94f51df494`.
- Coefficient-formula review:
  `06f21c74c5f63ff45f9fb420efcf29dd96da64630f9664d180fae9892e3a5829`.
- Reviewed numerical implementation:
  `692bc0e91021adc510963eacaf3df46c13176e5ffadecb05752fb3b2b98f342d`.

The original positive-bank witness has x=sqrt(a^2-.13^2), y=.13,
r0=4*.13/sqrt(3), a=tan(pi/8). Its same-center H_J uses only BRA centers:
ket source factors at this X0 are zero. Weights are used once, with no
bank doubling or independent second center. Both radial measures are
sqrt(2pi)tau(r)dr/sqrt(r); the physical scalar Green function includes
sqrt(U U'). The derivative acts only on the first Green endpoint.
The lower radial limit, source factors, labels and C0 are held fixed.

The correct original-cell normalized map is
h0=(zeta+sqrt(zeta-a)sqrt(zeta+a))/2. The other cell has h1=a^2/(4h0),
not a freshly chosen asymptote-zeta root. The reviewed formula supplies
the exact Jacobi normalization kappa_V=sqrt(3)a; numerical centered
differences in the diagnostic agree. The external cap is scaled out for
conditioning and restored once; no physical source factor is removed.

## No additional critical branch cancels this image

In the common q=exp(w/2) target, put t=|q|^2. The critical image has
U^2+|Z|^2=t(t^2+3)/(3t^2+1), strictly increasing in t>0. With t fixed,
Re Z is a strictly increasing cubic in Re q, while sign(Im Z)=sign(Im q).
These invariants uniquely recover q. They prove critical-image injectivity
across both original banks and both n=2 cells; they do not prove a global
inverse for the full three-dimensional map.

Compactness and the already established ordinary-fold condition give
an isolated smooth critical-image patch at the witness. Its two nearby
regular fold preimages have the SAME limiting velocity and add with
positive coarea weights. There is no other critical velocity there.
Deck-related points are distinct cover points, not missing coincident
preimages. Source centers change the coefficient, not that velocity.
Thirteen exact algebra controls pass for this geometry. Seven formula
controls pass for branches, affine speed, reflection, null direction,
physical Green derivative and a dropped-normalization negative control.

## Numerical evidence, not a sign certificate

All reports are in `../data/derived/holographic-n2-coefficient-20261030/`.
`summary-v1.json` records the raw values, configuration and report hashes.
The table gives B_N multiplied by10^14; orders are center/plane/radial/outer.

| Run | Orders | 10^14 B_N |
| --- | --- | ---: |
| coarse | 8/8/10/16 | 3.6113681463 |
| medium | 12/12/14/24 | 3.8576696768 |
| fine | 16/16/18/32 | 3.8501595680 |
| center_refine | 20/12/14/24 | 3.8498513506 |
| finer | 24/24/24/48 | 3.8499301383 |
| tail_reparameterized | 24/24/24/48 | 3.8499301383 |
| radial_outer_refine | 24/20/36/64 | 3.8499276329 |
| center_high | 40/24/24/48 | 3.8499188932 |
| plane_radial_high | 28/28/32/64 | 3.8499270124 |

The last five configurations span2.92085 parts per million relative to
center_high. Rational transformations integrate the full horizontal
tails; no finite Gaussian box or source cutoff is introduced. Changing
the tail-map scale from.4 to.8 changes the reported value by about1e-13
relatively. These statements describe observed quadrature behavior,
not an analytic or statistical error envelope.

On the SAME center_high grid, integrating the absolute directional kernel
gives3.8590733960861666e-14. Its positive contribution is about
3.854496144663031e-14 and negative magnitude4.577251423135789e-17,
or0.118892% of the net coefficient. This is a cancellation diagnostic,
not a changed physical source or a rigorous bound on the negative part.
The formula review explains why the integrand has both signs; symmetry
does not force the positive-x witness to vanish.

Nine signed runs and one absolute-integrand diagnostic completed, with
up to6,021,120 source quadrature points and64 outer nodes. Independent
resolutions ran concurrently with one BLAS thread each, avoiding nested
oversubscription. No source ensemble or homogeneous mode was fitted.

## The exact remaining decision

The evidence favors a nonzero coefficient at an isolated actual fold.
If certified, FM4's bounded-H1 test sequence would reject the usual
proper metric-form dual for this unchanged forward source. We have NOT
yet established that actual-source counterexample as a theorem.

NEXT: obtain a quantitative absolute error below the observed coefficient.
Use the reviewed SAME-center Gaussian-product identity to bound horizontal
tails; bound unresolved near-diagonal regions through the actual fold-mass
estimate integral_(d<delta)|grad G|d|mu|<=C sqrt(delta), with explicit
constants and the exact Jacobi factor. Then certify the resolved center,
radial and plane integrals with their existing joins retained. Mere
agreement of more quadrature grids is not a substitute for this step.

Even a certified H1-dual obstruction would not prove divergent physical
graviton exchange: the leading rank-one term cancels in I-g tr. That
faithful complete tensor/trace pairing and common-regulator limit remain
the next alternative if needed. Keep physical state/BRST, contacts,
ordered cuts, noninteger continuation, selected volume AND surface,
counterterms, missing real-scalar matter and the full unfitted sum open.
No completed entropy calculation, empirical anomaly or new physics claim.

## Operations and preserved failure

Parent began08:43:54UTC at59%. Direct checks through09:04:21 were all
within120seconds; the longest observed interval was104.541455seconds.
Some commentary gaps exceeded60seconds. Formula reviewer complied with
direct cadence, maximum105.176seconds. Geometry reviewer recorded a
176.993562second lapse; its watcher does not cure that violation.

The initial persisted preflight report controls-v1.json failed during
JSON serialization of a NumPy boolean. Its partial bytes are preserved.
Casting gate values to native bool produced controls-v2.json with all
seven UNCHANGED mathematical checks passing; no tolerance was relaxed.
The numerical formula script was unchanged after its report receipts.

All ten numerical integrals, preflight checks and geometry replay are
terminal. Both reviewers closed and their monitors stopped. Parent
watcher43961 was inspected through09:02:33UTC at57% and stopped with
confirmed exit1/KeyboardInterrupt before the09:02:55 direct check.
No research agent, numerical job or monitor remains. Latest observed
direct09:04:21UTC:57%. Reserve30% WEEKLY; stop35% or unknown unchanged.
Fresh guard before any continuation/batch, target45--60s drafting blocks.
