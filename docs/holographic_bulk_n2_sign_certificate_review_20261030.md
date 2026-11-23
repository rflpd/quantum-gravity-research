# Quantitative near-diagonal bound for the actual n=2 coefficient

Independent bounded review,2026-10-30. Only this new note and optional
matching certificate script owned; no agents. Started09:08:16UTC at57%,
watcher41273 live; stop09:24UTC. Numerical positivity is not yet certified.

## SC1. A concrete local geometry constant to validate

Use the actual cell0 normalized Roberts map E(r,x,y), not a model fold.
Let k=3a^2 r^2/(4|a^2-zeta^2|^2), so the actual critical locus is k=1.
Choose two ordinary target coordinates E_i,E_j whose differentials span
range(DE) at the witness. The map F=(E_i,E_j,k-1) has an invertible
Jacobian there because the critical null direction is transverse to k=1.
In q=(p1,p2,s)=F(label) coordinates write the remaining target coordinate
as W(p,s). At s=0, W_s=0, and the ordinary-fold condition gives W_ss!=0.

Suppose a verified chart box has |det DF|>=d>0 and W_ss has one sign
with |W_ss|>=c>0. For a target Euclidean ball of radius delta, its two
projected coordinates range over a rectangle of area<=4delta^2. On each
s interval, strict convexity bounds the preimage of an interval of length
2delta under W by total length<=4sqrt(delta/c). Consequently any label
density bounded by A in this chart has pushforward mass in that ball
at most C_fold delta^(5/2), C_fold=16 A/(d sqrt(c)).       (SC1)
All preimages within the certified chart are counted. This is a bound
for that restricted label region; other preimages must be covered or
excluded separately before calling it a global near-diagonal estimate.

For numerical interval evaluation no inverse chart needs to be sampled:
u=(DF)^-1 e3,
W_ss=u^T(D2 E_l)u-DE_l (DF)^-1 (u^T(D2 F)u).             (SC2)
Every factor is an explicit first/second derivative of the actual map.
The planned interval certificate evaluates these rational/square-root
expressions on a source box and checks a one-to-one chart there.

## SC2. Actual validated geometry and source constants

The matching script evaluates outward interval second-order jets at45
decimal digits on the original source cube of radius1e-5 around
(r0,x0,y0)=(13/(25sqrt(3)),sqrt((sqrt(2)-1)^2-.13^2),.13).
It selects F=(U,Re Z,k-1), W=Im Z. Returned enclosures include
det DF in[-23.901414,-22.792335], W_ss in[.0382000,.120566].
Thus the deliberately relaxed rational bounds d=22 and c=.03 are valid.
For a fixed rational preconditioner A approximating DF(center)^-1,
||I-A DF||_infinity<.05 and ||A||_infinity<1.55 on the cube.
The contraction map p->p+A(q-F(p)) therefore maps the cube into itself
for |q-F(center)|_infinity<=3e-6: 1.55*3e-6+.05*1e-5<1e-5.
This proves an inverse on that FULL product q box, not just samplewise
invertibility. Restrict the source to the inverse image of this box only
for estimating its contribution; the original integral is not truncated.

Let M_J be the original bra center mass. Using the exact Gaussian-product
upper bound and the actual positive cap, the label density with the
external cap(y0) factored out obeys A_density<1.5e-5 M_J on this cube.
The interval computation uses Z>=1-exp(-5), since the radial cutoff is1
on0<=r<=R/2. Its tau surrogate bounds tau from above by.302533, and
cap_+(y)<=2.626004e-7. It does not claim this surrogate's lower endpoint
is a lower bound for the actual normalized tau. The final density bound
is weaker than the computed upper1.404766e-5 M_J.

Hence this restricted actual source satisfies the explicit estimate
mu_patch(B(Y,delta)) <= 6.3e-5 M_J delta^(5/2).           (SC3)
No unknown fold constant remains in SC3. A radius1e-4 exploratory box
fails the W_ss sign test with these interval expressions; that larger
box is NOT certified. The smaller box is an actual analytic subregion,
not a replacement of the source support.

For source/observation heights in[.25,.5] and d<=delta<=.01, the exact
physical Green gradient obeys |grad_Y G|<=.05/d^2. Indeed the direct/image
formula gives (d^-2+2d^-1+8)/(8pi)<.05d^-2. Stieltjes integration of
SC3 yields the explicit restricted near-diagonal bound
integral_(d<delta) |grad_Y G| dmu_patch
                 <=1.575e-5 M_J sqrt(delta).            (SC4)
Only distances between actual target points occur here; no Jacobian
division at the fold or assumed cancellation of the Green gradient.

## SC3. A numerical restricted coefficient bound, not a global certificate

The reviewed parent mass enclosure gives M_J<.032. Its outer radial
Jacobi envelope is T_out<.003638. The exact witness formulas give
U_obs<=.4(1+a/sqrt(2a*.13))/2<.453, and cap_+(y0)<2.57e-7.
Use |J(r)|_Euclidean=U_obs kappa_V sinh(log(r/r0)) in FM3. Combining
SC4 with the remaining outer density and restoring the external cap gives

|B_N[inner label in certified patch, d<delta]|
 <= sqrt(2)*2.57e-7*sqrt(2pi)*.453*.003638
                  *1.575e-5*.032*sqrt(delta)
 < 8e-16 sqrt(delta),  0<delta<=.01.                    (SC5)

For example delta=.01 gives an upper bound8e-17 for this RESTRICTED
near-diagonal part. This is an actual computable bound using the original
map/profile, not an estimate from grid agreement. Its limited coverage is
essential: the certified source patch is F^-1 of a product box with
halfwidth3e-6, not the full ball preimage along the entire outer curve.
Other regular preimages and all other inner-label regions remain in the
unchanged integral and still need coverage/error bounds. Therefore SC5
does NOT certify the full positive3.85e-14 coefficient.

## SC4. Parent distant-tail proof/code receipt

Read ALL TB1--4 at SHA256
5edac9d8c65c5bcb7a398d2787fece2cba6f33d9400b9ede04c2fa781e1ecf91,
and its full interval script at
aa539f31d27ef5d130c986bfdc242d36d7cb1b5e7ebe8ea452c7bbd65844bcd6.
ACCEPT the continuum bra mass, Gaussian-product envelope, exact radial
normalization, radial/outer bounds, far-map estimates and Green derivative
bound. In particular Re sqrt(1-a^2/zeta^2)>=sqrt(1-a^2/L^2) yields the
stated h' bound; reverse triangle gives the positive observation h' lower
bound. The conservative horizontal separation uses opposite triangle
inequalities in the correct direction. The scalar Green depends only
on hyperbolic distance, so its invariant gradient pairs with the invariant
Jacobi norm and cancels kappa_V. Combining both radial sqrt(2pi) factors
with the integrated plane envelope gives exactly2sqrt(2)/ell^2.
No reflected-bank multiplier is missing or duplicated.

Read mass4096-v1.json at
a94b1ad2cfd06a0557de602f8080d2b1db8e3911807ff35bbc9f7281f3f10d02.
It gives absolute tail upper bounds4.661e-37 for|zeta'|>=3 and
4.744e-64 for|zeta'|>=4. Lower endpoints of envelope expressions are
NOT lower bounds on the physical tail. The proof uses exact continuum
Z; production quadrature/roundoff differences remain in a full certificate.
The2048 report hash is
d5e2dbbfa20194df7139de21b32db684935a5d7837e0c65d75c6c5b79c9119c4;
its mass computation was not rerun by this reviewer.

## SC5. Validation and exact remaining work

The owned script passes its five chosen-box interval inequalities. Its
point/first derivatives agree with the independently audited parent map
to5.6e-17/4.5e-16; a separate finite-difference Hessian check differs by
3.1e-7 at step1e-5. Those floating checks diagnose implementation errors;
the stated bounds use interval second derivatives, not finite differences.
The first script execution failed on interval-times-Jet coercion before
producing a result; reversing that multiplication to the defined Jet
operator fixed it. No source or expected bound was changed.

Remaining: cover/exclude every preimage of the unresolved target diagonal
along r0<=r<=R, certify the resolved compact integral, and include all
normalization/roundoff errors. The distant tail and one actual fold patch
now have explicit bounds; a full sign enclosure is still incomplete.
No physical state, full tensor pairing or entropy claim is made.

## SC6. Verified fixed-plane sign reduction for the next certificate

In hyperboloid signature(-,+,+,+), the observation geodesic X(t) lies
in span(X(s0),T(s0)). Its parallel unit normal N is a CONSTANT ambient
spacelike vector orthogonal to that plane. Thus for any source point Y',
C=cosh distance=-X(t).Y', and the actual label Jacobi variation gives
partial_V C=-kappa_V sinh(t-s0) N.Y'. Since dG/dC<0,
sign(partial_V G)=sign(N.Y') for t>s0. This is an exact sign identity;
it retains the physical Green prefactor and uses the frozen orientation
N=J'_V/kappa_V. At t=s0 the Jacobi vector vanishes.

Therefore positive and negative regions are preimages of ONE fixed
totally geodesic target plane, independent of the outer radial endpoint.
In standard hyperboloid coordinates of Y'=(U',X',Y'), the numerator of
N.Y' is
(N3-N0)-(N0+N3)(U'^2+X'^2+Y'^2)+2N1 X'+2N2 Y',
with positive denominator2U'. Its coefficients are determined by the
actual witness's normal. Bounding the original weighted negative halfspace
and a positive-region lower bound could avoid a full signed diagonal
quadrature. No such region-integral enclosure is claimed in this batch.

Owned interval script SHA256:
f23878ac5d82c03d35c5e1a799b4d04db8c81ac1fca383df7b13580fb0d1a90f.
Operational lapse: direct09:10:00--09:12:30 was149.979s, exceeding120s;
the live45s watcher does not cure that lapse. No agents or frozen edits.
Physics stopped09:23:18UTC, final direct quota55%. Watcher41273 inspected
through09:22:52 and stopped with confirmed exit130. Only this note and
its matching new interval script were written; no production run remains.
