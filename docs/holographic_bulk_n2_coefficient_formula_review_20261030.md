# Actual n=2 fold coefficient: formula and symmetry audit

Independent bounded review,2026-10-30. Only this new file owned; no agents.
Started08:45:35UTC quota59%; watcher1026 live. Deadline09:02UTC.
No numerical sign is certified by this partial formula audit.

## NC1. Original same-center kernel and radial measures

ContinuumCollar constructs the original negative-y center grid, then its
positive-y reflection, duplicating the center weights once. Define
f_c(X)=cap_sign(y) exp(-|X-c|^2/(2ell^2))/(2pi ell^2), ell=.16.
At the positive-bank focal label X0, every ket f_c(X0) is ZERO. Hence
H_J(X0,X')=sum/integral_(BRA centers c) J(c)f_c(X0)f_c(X')
and its X' support is the BRA bank as well. There is no ket/bra cross
contraction, no independent second center and no extra factor2 for the
duplicated center array. At finite quadrature use each original weight
exactly once; it already includes the implemented center Jacobian.

Put beta(t)=sqrt(2pi)e^(t/2)tau(e^t). In radial r coordinates the FM3
coefficient, with N oriented by J'_V/kappa_V, is exactly
B_N=(sqrt(2)/kappa_V) integral_(r0)^R dr integral_0^R dr' integral d2X'
 [2pi tau(r)tau(r')/sqrt(r r')] H_J(X0,X')
 [J_U(r) partial_U G + Re(conj(J_Z(r)) grad_Z G)](E(r,X0),E(r',X')).
Here J(r)=D_X E(r,X0)V, V=(a^2-x0^2+y0^2,-2x0y0), held fixed.
Both source ends are represented by sqrt(2), as in frozen FM rather than
the parent's unnormalized-I coefficient. The derivative acts ONLY on
the first Green endpoint; r0, V, H_J and all labels remain fixed.
There is no derivative of a moving lower limit in this formula. C0 is fixed.

## NC2. Exact n=2 normalized map and Jacobi normalization

Let s(zeta)=sqrt(zeta^2-a^2) on the branch s~zeta at infinity, separately
continued on the two original gapped banks. The normalized boundary map is
h_2=(zeta+s)/2, h_2'=h_2/s,
b=h_2''/h_2'=1/s-zeta/s^2.
This follows from coth(q/2)=coth(q)+csch(q) with the same analytic branch
as FN1. Using a principal sqrt(zeta^2-a^2) indiscriminately on both banks
can change this branch. sqrt(zeta-a)*sqrt(zeta+a) with the consistent
principal factors supplies the s~zeta branch off the interval.

The Roberts map is U=r |h'|/H, Z=h-r^2 h' conjugate(b)/(2H),
H=1+r^2|b|^2/4. The exact signed label vector is V_complex=D=a^2-zeta0^2.
The pullback metric on this direction gives
|J(r)|_g^2=|D|^2 r^-2 (1-r^2/r0^2)^2,
|J'_V(log r0)|_g=2|D|/r0=2a sqrt(1-n^-2)=sqrt(3)a at n=2.
Thus kappa_V is positive and independent of this focal label; orientation
is carried by N=J'_V/kappa_V. Euclidean length alone misses the U^-1
hyperbolic normalization. At r=r0, J=0 exactly.

## NC3. The exact Dirichlet Green gradient to contract

For Y=(U,Z), Y'=(U',Z'), let d_-^2=|Z-Z'|^2+(U-U')^2 and
d_+^2=|Z-Z'|^2+(U+U')^2. Then
G=sqrt(U U')/(4pi) (1/d_- -1/d_+),
partial_U G=G/(2U)+sqrt(U U')/(4pi)
                  [-(U-U')/d_-^3+(U+U')/d_+^3],
grad_Z G=sqrt(U U')/(4pi)(Z-Z')[d_+^-3-d_-^-3].
The derivative of sqrt(U U') is essential. These are coordinate
derivatives, contracted with the coordinate Jacobi vector J; multiplying
by another U^2 metric factor would be incorrect. No inverse-map Jacobian
appears in the original-label integral. Both direct and image terms remain.

## NC4. Exact symmetry checks, not a sign proof

The continuum center measure is invariant under c_x->-c_x; the cap only
depends on y. The n=2 map commutes with target x reflection. But
V(-x,y)=-R_x V(x,y), hence the chosen N also changes by -R_x.
Therefore B_N(-x,y)=-B_N(x,y) for paired focal labels with this orientation.
This forces zero only at x=0, which is outside the actual focal slab
z<=R<a. It does NOT force the positive-x witness to vanish.

Under simultaneous ket/bra reflection y->-y, V and N transform without
that extra minus. Equal reflected weights give equal oriented scalar
coefficients at the reflected labels. Their target critical images and
normal directions must still be compared before adding tensor singularities;
this is not permission to double a same-center contraction at X0.
Neither reflection determines the sign at the actual x0>0,y0>g point.

There is also no pointwise-positive Green-gradient integrand to sum:
fix any r0<r<R. The map is locally regular there and J(r)!=0. Source
labels arbitrarily close to that endpoint can move its target point to
either side along J. Both have positive actual cap/Gaussian/radial weight;
the leading derivative of1/|Y-Y'| consequently has opposite signs on
two open local regions. This establishes sign-indefiniteness of the
integrand, not cancellation or nonzero value of its full integral.

## NC5. Parent script formula receipt

Read scripts/holographic_bulk_n2_coefficient.py before numerical results.
Its forward map and directional derivative are correct: b'=h'''/h'-b^2,
delta H=(r^2/2)Re(conj(b)b'V), and both conjugated real-direction terms
are retained in delta Z. Its stable Green expression
G=(U U')^(3/2)/[pi d_- d_+(d_-+d_+)]
equals NC3 exactly. Logarithmic differentiation gives its implemented
1.5 delta U/U-delta d_-/d_--delta d_+/d_+
                       -(delta d_-+delta d_+)/(d_-+d_+).
The direct/image displacement signs and physical prefactor are correct.

The calculation reflects only original ket centers to form the bra array,
uses their original weights once, and scales out cap_+(y0) before restoring
it once. H_J is otherwise implemented exactly at the chosen center
quadrature. Both radial factors are sqrt(2pi)tau(r)/sqrt(r), with dr
quadrature weights. The outer range begins at fixed r0; the finite radial
join at R/2 is explicitly a source-grid panel boundary. No derivative of
the source density or lower limit was introduced. Its returned normal
coefficient sqrt(2)*raw/kappa_V matches frozen FM3's normalization.

The reported kappa_V is a centered finite difference of the zero Jacobi
vector in log r, divided by U0. It can and should be checked against
NC2's exact sqrt(3)a; no numerical orientation ambiguity remains with
N=J'_V/kappa_V. No script mutation or production quadrature was run here.

Rational tails are exact changes of integration variable on unbounded
label intervals, not a finite Gaussian-box cutoff. A finite Gauss rule
on those transformed intervals is still an approximation with no error
certificate. Near-coincident regular and folded preimages require their
own quadrature convergence/error control; rejecting EXACT coincident
nodes does not bound arbitrarily near-diagonal errors. Thus agreement
of formulas is not acceptance of any numerical sign as a theorem.

## NC6. Useful exact reduction for tail and singular-region certification

For m=(X0+X')/2, the product of the two original heat kernels is exactly
(2pi ell^2)^-2 exp(-|X0-X'|^2/(4ell^2)) exp(-|c-m|^2/ell^2).
Thus H_J is cap_+(y0)cap_+(y') times the first Gaussian and the positive
center integral of the second. Its upper bound uses the FINITE original
bra center mass M_J, without changing any source: replace that center
integral by M_J. In the actual source_grid parameters that mass is
(1/(2pi)) integral_0^2 ds integral_0^(2pi)dphi omega^3 j(s).
This gives an exact global Gaussian envelope in X', useful for an error
bound, but it neither proves the directional Green integral positive nor
substitutes an independently averaged source for its same-center kernel.

On a compact target region, the fold source mass bound Cr^(5/2) gives
integral_(distance<delta) |grad G| d|mu| <= C sqrt(delta).
For NC1 the omitted singular-region error is bounded by this quantity
times |J(r)| and the original outer weight, integrated in r. At r0,
J(r0)=0, and the exact Jacobi bound controls its nearby growth. This is
a concrete route to bounding unresolved near-diagonal contributions.
To certify the observed sign one still needs numerical or analytic values
for these constants, the resolved-domain quadrature error and the tail
remainder, with total absolute error below the observed coefficient.
No such quantitative certificate is supplied by the current quadratures.

## NC7. Diagnostic results inspected, not promoted to a sign theorem

At the actual frozen witness, parent reports give B_N:
coarse(8,8,10,16):3.611368146333437e-14;
medium(12,12,14,24):3.8576696768403306e-14;
fine(16,16,18,32):3.8501595680182937e-14;
center_refine(20,12,14,24):3.8498513506341406e-14.
Tuples are(center,plane,radial,outer) orders. These are positive numerical
diagnostics near3.85e-14, with no rigorous common error envelope yet.
Their kappa finite differences agree with exact sqrt(3)a approximately
0.7174389352. Their null-vector residual is approximately1.85e-17.
Only the reported files were inspected; this reviewer did not rerun them.

Additional complete reports inspected:
finer(24,24,24,48):3.849930138270975e-14;
same orders with tail_scale=.8:3.8499301382705184e-14;
radial_outer_refine(24,20,36,64):3.84992763292844e-14.
The last three agree with relative spread about6.5e-7. This observed
spread is not an upper bound on their shared unresolved error. All seven
report input receipts match the audited frozen formula script below.
Read controls-v2.json: seven parent checks pass, including the adverse
test dropping the physical scalar factor. Its scope correctly excludes
quadrature error and coefficient-sign certification. The controls were
not independently rerun; their v1 serialization issue is not a physics test.

## NC8. Final disposition and exact provenance

ACCEPT the actual FM3 numerical formula, branch convention, both radial
measures, physical Green derivative, same-center/bank weighting and the
normalization conversion. The formula script was read at SHA256
692bc0e91021adc510963eacaf3df46c13176e5ffadecb05752fb3b2b98f342d.
The reviewed reflections do not force zero at the witness. The actual
integrand has both signs, and no new analytic cancellation or rigorous
nonzero bound is proved here. The reported positive coefficient remains
a numerical diagnostic, not the actual-source H1 counterexample itself.
Coincident critical images from other source branches/cells were not
summed in this script or certified by this review. No full harmonic
pairing, physical state or entropy conclusion follows.

Read-only report hashes under data/derived/holographic-n2-coefficient-20261030:
coarse-v1:f0c1b7f881dd4b11a64bf214cf2abfffee9c923c95f5295b86026e9ac575549c;
medium-v1:35c49714dd476567faff3ae81adf4ffb72e63d9eeeb7cadbcb5676737fe9f591;
fine-v1:87ad92735db0ba3ff08795fa2d7ca143f49fe430af54596c75d092927176cb80;
center_refine-v1:2757fa4a176569d35072830e786616f9c97c1c390da38a3cdf62fd3d0a67108d;
finer-v1:7d9fa7944757f2c8e90d5a0c8c97583186bc8087a0a4f0552a7e8bb3d511fe0d;
tail_reparameterized-v1:5f025adfc419b0ba81e4260a611b9e85d89cd480c86fc6870732402de4286e27;
radial_outer_refine-v1:7bc2cfaf0f72b144ee3d0465b610b631927f5724e394abe8c22c0e7828caf2d4;
controls-v2:d6f542b1c61d91be625d5cc526127cd5f3ceb3ff792c207148b9dbd4ff8f4dbc.

Original implementation receipts, targeted reads only:
ContinuumCollar:28f870692e5511e02cdd1b6f724338d2cd4f058d088d0c94c2985f5aa96b8c72;
source_grid:49b405c232941d0334082f2c866b1a84cb96d3da34b95004c955856b999c1dd9;
cap_filter:8c4369400f98e8f251448141e8167a01be0b9bfcf68c5b229fcdd90e9a2edfd7;
CollarWeight:c36c449073fba64ba25f56c5be6d2ffe174d1fb71749c7aac0f7e8b5f7bc8478.
Frozen FM1--5:989f4c1da7dab01f9f9081cf656414e325cb5194f2312de575e787a59eb652b7.

Physics stopped08:55:52UTC, final direct quota57%. Direct guards complied
with120s cadence throughout this batch (largest interval105.176s).
Watcher1026 inspected through08:55:34 and stopped with confirmed exit130.
No agents, parent-file edits, source changes or production computations.
