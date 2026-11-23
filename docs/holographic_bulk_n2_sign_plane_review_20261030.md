# Exact sign-plane preimage for the original n=2 coefficient

Independent bounded review,2026-10-30. Only this new note and optional
matching script owned; no agents. Started09:33:22UTC at54%, watcher14777
live. Deadline09:49UTC. Original support, centers, weights and C0 retained.

## SP1. Algebraic witness normal, with the frozen orientation

Use hyperboloid signature(-,+,+,+) and
P(w)=(1+|w|^2,2Re w,2Im w,1-|w|^2).
Let a=sqrt(2)-1, y0=13/100, x0=sqrt(a^2-y0^2), zeta0=x0+i y0,
s0=sqrt(y0(a-y0))+i sqrt(y0(a+y0)), h0=(zeta0+s0)/2,
p0=h0/s0, d0=|p0|, r0=4y0/sqrt(3), kappa=sqrt(3)a.
The original null label direction is V_complex=a^2-zeta0^2=-s0^2.
Set ell0=Re(zeta0-s0) and delta h=-h0 s0. Define
delta P=(2Re(conj(h0)delta h),2Re delta h,2Im delta h,
                                      -2Re(conj(h0)delta h)).
Then the EXACT unit ambient normal with the frozen N=J'_V/kappa is

N=[ell0 P(h0)-delta P]/(kappa r0 d0).                    (SP1)

This follows by differentiating the incoming null coefficient
P(h)/(2|h'|) of the geodesic, using J(r0)=0. No finite difference or
Euclidean-only normal normalization is required. Its numerical values are
(1.18208197478941176561,.53863709755900289049,
 1.34275804342538897141,.55153305347156659845).
The ambient norm is1 and it is orthogonal to the observation geodesic.

## SP2. Exact geodesic decomposition for EVERY original cell0 label

For zeta'=x'+iy' on its original branch let
h=(zeta'+sqrt(zeta'^2-a^2))/2, p=h', d=|p|, b=h''/h'.
Set c_a=a^2/4 and k=h^3/c_a. This k is the OTHER ideal endpoint of the
normal geodesic: h-2p/b=h^3/c_a. (It is not the old focal parameter.)
Let lambda=r'^2|b|^2/4. The Roberts formula becomes exactly
U=r'd/(1+lambda), Z=(h+lambda k)/(1+lambda),
U^2+|Z|^2=(|h|^2+lambda|k|^2)/(1+lambda).
Therefore its hyperboloid point is
X(E(r',zeta'))=[P(h)+lambda P(k)]/(2r'd).

Define the real boundary-circle polynomial
S(w)=N3-N0-(N0+N3)|w|^2+2N1 Re w+2N2 Im w,
A(zeta')=S(h), B(zeta')=|b|^2 S(k)/4.
The desired ORIGINAL-LABEL criterion is then

N.X(E(r',zeta'))=[A(zeta')+r'^2 B(zeta')]/(2r'd).         (SP2)

All denominators are positive on the admitted finite gapped banks. The
same frozen N is used for every endpoint. The physical Green derivative
in FM3 has this sign for every outer r>r0; at r=r0 its Jacobi factor is0.
No averaging of signs over the outer radial interval is needed.

## SP3. A complete radial partition, with original support unchanged

For each horizontal label zeta' in the bra support y'>g, evaluate A,B.
The negative radial subset of0<r'<R is exactly:

* B>0,A<0: 0<r'<min(R,sqrt(-A/B)); B>0,A>=0: empty.
* B<0,A>0: sqrt(A/(-B))<r'<R, if the threshold is below R.
* B<0,A<=0: the whole interval, apart from possible zero endpoints.
* B=0: the whole interval if A<0, otherwise empty (A=0 is identically zero).

Equality at a threshold contributes zero to the derivative. Equivalently
when A>0 and A+R^2 B>=0 the entire supported radial row is nonnegative;
when A<0 and A+R^2 B<=0 it is nonpositive. Each label has AT MOST ONE
radial crossing. This is an exact preimage partition, not a quadrature
diagnostic or a source cutoff. Integrating the positive and negative
pieces separately must keep the original tau(r'), cap and same-center
kernel, and the original radial join at R/2.

Let Q=N0+N3>0. The unit-normal identity gives
S(w)=Q[Q^-2-|w-C|^2], C=(N1+iN2)/Q.
Thus the positive TARGET region is the hemisphere
U'^2+|Z'-C|^2<Q^-2, with C approximately(.31070168,.77454223)
and radius Q^-1 approximately.57682933. SP2 is its exact pullback through
the finite geodesic, which is required instead of testing zeta' directly.

## SP4. Polynomial version and verified actual sign boxes

The boundary change zeta'=h+c_a/h is one-to-one from the upper exterior
|h|>sqrt(c_a) to the original upper slit bank. Its bra support is exactly
Im(h)(1-c_a/|h|^2)>g. Put h=u+iv, D_h=|h^2-c_a|^4>0,
Q=N0+N3 and c0=N3-N0. Since b=-2c_a h/(h^2-c_a)^2, the sign numerator
can be multiplied by D_h to give the real POLYNOMIAL inequality

D_h[c0-Q|h|^2+2Re((N1-iN2)h)]
 +r'^2 |h|^2[c_a^2 c0-Q|h|^6+2c_a Re((N1-iN2)h^3)] <0. (SP3)

Together with the bra condition and0<r'<R this is a directly verifiable
semialgebraic negative-region partition, with fixed algebraic constants N.
If used as integration variables, retain d2zeta'=|1-c_a/h^2|^2 d2h,
the original cap at Im(zeta'), and both original Gaussian factors at
zeta'=h+c_a/h. Omitting these would change the source.

The matching interval script verifies actual open source boxes:
(x',y',r') in [.199,.201]x[.499,.501]x(0,.4): positive numerator>=.15058;
[-.001,.001]x[.129,.131]x[.02,.4]: negative numerator<=-.0085364;
[.5999,.6001]x[.2999,.3001]x[.02,.20]: positive numerator>=.077212;
the SAME horizontal box with r' in[.36,.4]: negative numerator<=-.032590.
All lie on the original nonzero bra cap with positive Gaussian and radial
weight in their interiors. Thus the exact integrand has a genuine negative
region; positivity of the full coefficient cannot follow pointwise.
The two larger boxes[.599,.601]x[.299,.301] failed interval sign enclosure;
they are retained as unresolved, not counted as sign-certified regions.

For each exact negative radial interval(l,u), its source-weight mass can
be bounded without radial quadrature. For l>0 and tau=-w'>=0,
(w(l)-w(u))/sqrt(u) <= integral_l^u tau(r')/sqrt(r')dr'
                         <=(w(l)-w(u))/sqrt(l).
For l=0 use the original integrable small-r envelope instead; no infinite
1/sqrt(l) estimate is substituted. These bounds can be combined with
SP3 and the original same-center kernel in a horizontal interval partition.
They bound source mass, not by themselves the singular Green contribution.

## SP5. Parent positive-box and factorization receipt

Read the entire positive-box proof at SHA256
e9e7b0d57b477335a05117836f521bcb465008dc7a81aa97fd39aeb32c7d64a4,
the original interval script at
238020d30dd3e05e12f5547c63fad11b2e99d9e73cd22922905ab349e35390d3,
and its factorized version at
276639802c118a23094ba1d31831e18a214c473cdd5df81deb29e1afb592544c.
ACCEPT their physical integrand and positive-box enclosure scope. Normal
transport from r=R has the same orientation as SP1. The hemisphere formula
uses the EXACT unit-normal identity. The implemented -dG/dC is correct;
the two radial sqrt(2pi) factors cancel the original center1/(2pi), while
kappa cancels its Jacobi factor, leaving sqrt(2). Both heat factors use
the same reflected bra center and external cap appears once.

The source/observation root charts and radial cutoff branches are valid
on the stated box. Exact-decimal interval cells enclose function ranges;
positive cell volumes and their sum give a rigorous box contribution,
not a Gauss convergence estimate. The n=2 interval containing zero is
inconclusive and was retained. The n=8 report encloses the actual box
contribution in[1.49185489626e-16,1.68239559349e-14] with outward rounding.
Its lower endpoint is a positive lower bound for that BOX only.

At fixed x',y', the center factor depends on(s,phi) and the geometry
factor on(r,r') independently. Thus sum_radial K times sum_center H is
the exact separated integration structure, with the SAME center-product
H_J. Multiplying their interval range sums and the product of all six
cell widths remains an enclosure; no same-center correlation is lost.
This justifies the factorized O(n^4) loop, including its one volume factor.
It does not make the interval bounds a full coefficient sign certificate.

Read original box report hashes:
box2:6434cc25591adbfbe656e0f61d6b8a86225e5771a530ec70d129fe1e63ee760b;
box4:08790bed03902812a78cac9efccd4c36121ea7cbeb5444a4f4363d2448b59550;
box8:c84030a2042fa6d7825e6e31668dce73a3d1af071f661d63c4c94f3aec88bc77.
No parent six-dimensional integration was rerun here. Comparing this
positive lower bound with an UNCERTIFIED negative diagnostic is not a
proof that the full coefficient is positive.

## SP6. Outcome and remaining obligation

Completed: exact algebraic normal, actual-label sign criterion, complete
one-threshold radial partition, polynomial version with its required
Jacobian, and interval-certified positive/negative source boxes. The
original source was not shrunk; equality sets carry zero derivative.
No upper bound on the ENTIRE negative weighted Green contribution has
been established. That is the remaining task to combine with the parent
positive-box lower bound. The source-mass bounds alone do not settle it.

Owned script initially found two proposed larger sign boxes unresolved;
the failed assertion led to smaller certified boxes while preserving the
larger unresolved outputs. A preliminary complex interval-sqrt call was
unsupported; the implementation instead uses the correct real upper-bank
root formulas. These are implementation/coverage limits, not changed
source data. No coefficient-sign, physical-state or entropy claim follows.

Final factorized report receipt: n=8 agrees with the direct enclosure at
the reported interval precision. The n=16 positive-box enclosure is
[4.93669197863e-16,5.23106967936e-15], rounded outward here. All source
cells are verified positive. Read hashes:
box8_factorized:dbd4776e0b9960febb84439b27100ca6223d44248834fbea2b81582d0b20aecc;
box16_factorized:8fda78ec889607e306d54a018337d29273254e6dad6c75b8b03eea22a85bd325.
These improve the positive contribution bound only; the negative integral
still has no certified global upper bound in this review.

Owned sign-plane script SHA256:
67be835ef1e590d44a8dde48ac4c3cf4d0ef45a02ad16698f28bcfa7c3b56ec1.
It verifies the exact normal norm, vanishing of A and B at the observation
label, equivalence to the full Roberts/hyperboloid evaluation and four
actual sign boxes with outward60-digit intervals. No source quadrature
or physical selected graph was rerun.
Reused frozen formula review:
06f21c74c5f63ff45f9fb420efcf29dd96da64630f9664d180fae9892e3a5829.
Reused frozen critical-image review:
1f0535591fce9809585a01022258a7b99903ec33edb1af9bf82e2b94f51df494.

Physics stopped09:47:22UTC, final direct quota53%. Direct guards complied
with120s cadence throughout this batch; largest interval104.318s.
Watcher14777 inspected through09:47:12 and stopped with confirmed exit130.
Only this new note and matching script were written; no agents or jobs remain.
