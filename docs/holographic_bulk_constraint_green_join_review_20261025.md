# Complete-H2 weighted Green kernel and the actual Euclidean join

2026-10-25. Independent bounded review; only this file is owned. No
frozen input is edited and no source data or numerical campaign is
generated. Core saved before closeout.

**Verdict.** CJ3's kernel, sign, factor and diagonal are correct on the
complete reflecting/Friedrichs domain. Its weighted sandwich is a
positive form, not a bounded operator on unrestricted L2(H2). CJ5--7's
ordered window and the same-source factor 1/2 are correct. The actual
alpha=1 original source gives an absolutely convergent CJ7 integral,
including both conformal endpoints and the complete complementary
slice. Passing from the genuinely transported alpha source to that
coefficient additionally needs weighted continuity; its exact sufficient
norm is specified below. A compact-regulator source variation alone is
not a proof of this last global statement.

Primary local input is the parent's
[constraint join argument CJ1--8, lines 18--172](holographic_bulk_constraint_join_argument_20261025.md).
This is a Euclidean bulk scalar constraint coefficient, not physical
T2 or the full E/L residual.

## 1. Kernel identity, including the measure and adjoint

On the complete upper half-plane use

```text
dSigma=dx dz/z^2, A=-z^2(partial_x^2+partial_z^2)+2,
G=A^-1, N=1/z, V=grad N=-partial_z,
div_gamma V=2N, V^dagger=-V-2N.                         (GJ1)
```

The adjoint is with respect to dSigma. Direct differentiation gives

```text
[A,V]=-2z(partial_x^2+partial_z^2)=2NA-4N,
[G,V]=-G[A,V]G=-2GN+4GNG.                              (GJ2)
```

Initially take compact smooth tests. Since the kernel of GV is
`(-V_p-2N(p))G(q,p)`, comparing the two sides of GJ2 cancels the
`-2N(p)G` term and yields

```text
H(q,p)=(GNG)(q,p)=-(V_q+V_p)G(q,p)/4
                          =(partial_z+partial_z')G(q,p)/4. (GJ3)
```

There is no additional volume-density derivative to add to GJ3:
it was already used in the adjoint in GJ1. Using the established
complete-H2 kernel from
[C6, lines 94--110](holographic_bulk_actual_constraint_trace_20261025.md),

```text
c=[(x-x')^2+z^2+z'^2]/(2zz'),
G(q,p)=Q1(c)/(2pi),
Q1(c)=(c/2) log[(c+1)/(c-1)]-1,
(partial_z+partial_z')c=-(N(q)+N(p))(c-1),
H(q,p)=-(N(q)+N(p))(c-1)Q1'(c)/(8pi).                  (GJ4)
```

Thus the proposed coefficient 1/4 is correct. As c decreases to one,
`(c-1)Q1'(c)->-1/2`, so

```text
H(q,q)=N(q)/(8pi).                                    (GJ5)
```

This is a finite kernel diagonal, not a finite global trace. The
first differentiated logarithmic singularities of G cancel between
the two endpoints. GJ3 is also a distribution identity across the
diagonal; no delta contact is introduced by this first simultaneous
derivative. H has the expected distance-squared-logarithm correction
to its continuous diagonal, rather than a logarithmic divergence.

## 2. Complete-space domain, positivity and tails

For compact f, `u=Gf` has the normalizable z^2 boundary behavior,
with the decaying complete-space branch at infinity. Then Vu and
Nu are L2 at the lower endpoint; the relevant Green integrations
by parts have zero lower and outer flux. The differentiated Green
equation proves GJ2 first in this domain. Equivalently GJ4 solves
`A_q H(q,p)=N(q)G(q,p)` with the inherited complete-space behavior.
This fixes the inverse without adding an RT Poisson datum. At a
finite artificial seam the same calculation would have its boundary
concomitant; one must glue or retain it, not reuse GJ3 for an
independently imposed Dirichlet wedge inverse.

The natural nonnegative closed form is

```text
h[f,g]=<sqrt(N)Gf,sqrt(N)Gg>,
D(h)={f in L2(dSigma):sqrt(N)Gf in L2(dSigma)}.          (GJ6)
```

Indeed `sqrt(N)G` is closed: convergence of f in L2 implies convergence
of Gf in L2, after which closedness of multiplication by sqrt(N)
applies. Compact smooth tests lie in its domain. On the operator
domain where NGf is L2, the associated operator is literally GNG.
For the form pairing no assertion of that stronger operator domain
is needed. Positivity is strict on nonzero f since G is injective.

N is unbounded. Hyperbolic dilations `(x,z)->(lambda x,lambda z)`
are unitary on L2(dSigma), leave G invariant and scale N by
lambda^-1. Hence this nonzero form cannot have a uniform L2 bound.
The phrase "positive kernel" must not be read as a bounded positive
metric covariance or an unrestricted trace-class operator.

Pointwise Q1>0 and Q1'<0 for c>1. For example its convergent expansion
`Q1(c)=sum_(n>=1) c^(-2n)/(2n+1)` proves the signs away from c=1.
Moreover

```text
G(q,p)~1/(6pi c^2),
H(q,p)~(N(q)+N(p))/(12pi c^2),                         c->infinity,
0<=H(q,p)<=C (N(q)+N(p))/(1+c)^2
                           <=C (N(q)+N(p)).           (GJ7)
```

The first derivative and the c=1 limit in GJ5 give the global bound.
There is also a useful exact comparison, with the proposed constant:

```text
Q1(c)=int_0^1 t^2/(c^2-t^2) dt,
-(c-1)Q1'(c)=2 int_0^1 c(c-1)t^2/(c^2-t^2)^2 dt
                         <=2 Q1(c),
0<H(q,p)<=((N(q)+N(p))/2) G(q,p).                      (GJ7a)
```

The inequality follows from `c(c-1)<=c^2-t^2`, since t^2<=1<=c.
It holds at all separations, including small z and large x; its
diagonal right side may be infinite although H itself is finite.
When z tends to zero with p fixed away from that endpoint,
G is O(z^2) whereas H is O(z). This loss of one power is real and
must be included in an endpoint estimate. It agrees with the source
NGf=O(z) in its inverse equation. Simultaneous dilations also show
H's degree minus one; treating it as an invariant bounded function
of hyperbolic distance alone would miss N.

## 3. Action sign and the actual same-center scalar sources

The parent uses `I_E` in `exp(-I_E)`. Its scalar Hessian is
`K_s,E=-(1/kappa)[4N,A;A,0]` and the exponent has the source
`+<N sigma,psi>+<rho,n>`. Therefore

```text
K_s,E^-1=-kappa [0,G;G,-4H],
C_s(A,B)=l_A K_s,E^-1 l_B,
l_A=(N sigma_A,rho_A),
C_s(A,B)=kappa[4<rho_A,H rho_B>
                 -<N sigma_A,G rho_B>-<rho_A,G N sigma_B>]. (GJ8)
```

This independently checks CJ1--4, including the relative rho-rho
sign. The eliminated Euclidean ACTION has the opposite mixed sign
to this connected log-Z coefficient. The half-vertices are already
included in l; no extra quarter or ket/bra factor belongs in GJ8.
Its indefinite scalar Hessian is not interpreted as a probability
covariance. The positivity of H alone does not give positivity of
the entire two-component source contraction.

Use the original `K_E=sqrt(2)S(L_c,L_c)-P_cc`, the minimal mass
`m^2=-3/4` and original full reflected dJ(c). The support gap makes
P vanish in the fixed alpha=1 strip `|y|<g`, `g=tanh(.25)/2`,
including the whole radial geodesic path. Consequently at y=0,

```text
rho_0=(1/sqrt(2)) int dJ(c)
 [z^2((partial_y L_c)^2-(partial_x L_c)^2-(partial_z L_c)^2)
                                                    +(3/4)L_c^2],
sigma_0=sqrt(2) int dJ(c)[-z^2(partial_y L_c)^2+(3/4)L_c^2]. (GJ9)
```

These are CJ8, with no complex conjugation inserted into the
original Euclidean same-c square. Both slots retain their own
same-center source before the two original insertions are paired.
For A(x)=int dJ l_c(x)^2 the boundary expansions give
`rho_0=-(3sqrt(2)/4)z^3 A+O(z^5)` and
`sigma_0=+(3sqrt(2)/4)z^3 A+O(z^5)`. This checks their distinct
signs without asserting a sign for the complete join integral.
The reflected sum makes j(0)=0; an individual center/ket need not.

## 4. Exact shrinking window and orientation

Put `v(q)=(a^2-x^2-z^2)/(2a)`, `v_+=max(v,0)` and a=tan(pi/8).
For y=-eta<0 the condition `2pi-delta<theta<2pi`, delta<pi/2,
requires `a^2-x^2-z^2-eta^2>0` and
`2a eta/(a^2-x^2-z^2-eta^2)<tan(delta)`. Solving it gives

```text
b_delta(v)=sqrt(a^2 cot(delta)^2+2a v)-a cot(delta)
          =2v tan(delta)/[1+sqrt(1+(2v/a)tan(delta)^2)],
0<eta<b_delta(v_+),
0<=b_delta(v)<=a tan(delta/2),
b_delta(v)/delta ->v uniformly on [0,a/2].              (GJ10)
```

The error in the last limit is O(delta^2), uniformly, including v=0.
For an ordered regular-q/excess-p assignment their overlap in y
is exactly `(-b_delta(v_p),-b_delta(v_q))` when v_p>v_q,
where both v labels mean v_+. Integration uses the positive dy
measure, so its length is positive with the order in CJ6. Thus

```text
lim delta^-1 int dy W_R(y,q)W_X(y,p)F_y(q,p)
                =[v_+(p)-v_+(q)]_+ F_0(q,p).           (GJ11)
```

There is no half-delta prescription. For symmetric F_0 and equal
sources, exchanging q,p gives exactly `(1/2)|v_p-v_q|`; hence the
parent's kappa/2 coefficient is correct. It is not the sum of two
separately counted RX and XR graphs. Delta is an angular width in
radians; if only this real Euclidean operation is reparametrized by
`delta=2pi(1-1/alpha)`, its alpha derivative carries `delta'(1)=2pi`.
That chain rule is not the primary's modular continuation.

The ordinary Poincare dy measure and the dSigma measures are used
here; the lapse factors of the action are already in GJ8/F. No extra
modular-lapse factor is inserted in GJ11. Points in the complement
have v_+=0 and can pair with the interior. Replacing the complete
inverse with a right-disk inverse would remove genuine terms.

## 5. Absolute domination for the ACTUAL alpha=1 source

The fixed-source image-kernel proof gives, uniformly in a sufficiently
small real Euclidean strip `|y|<=g/2`,

```text
|rho_y(q)|+|sigma_y(q)| <= C f(q),
f(q)=z^3(1+sqrt(x^2+z^2))^-6.                           (GJ12)
```

This is the same proof as the initial bounds, with the denominator
separation reduced from g to g/2. The heat centers and their measure
are bounded; all required Gaussian moments remain uniform. See
[B1--B7, lines 11--130](holographic_bulk_integrated_charge_bounds_20261025.md)
and [CR7 source class, lines 500--509](holographic_bulk_canonical_constraint_reduction_review_20261025.md).
No Gaussian decay is claimed for the propagated potential itself.
GJ12 is its derived power tail. It includes every original center;
the same bound holds with total-variation weights for labelled slots.

The following elementary norms are finite:

```text
f, Nf in L1(dSigma) intersect L2(dSigma).               (GJ13)
```

At z=0, the L1 integrands are respectively z and 1 times a bounded
integrable function of x. At large Euclidean radius the powers in
GJ12 give integrable radial tails, also in grazing-boundary sectors.
Using positivity of G,H, GJ7 and boundedness of G on L2,

```text
int int |rho(q)| H(q,p) |rho'(p)| dSigma_q dSigma_p
 <=C[||N rho||_1 ||rho'||_1+||rho||_1 ||N rho'||_1],
int int N(q)|sigma(q)| G(q,p)|rho'(p)| dSigma_q dSigma_p
 <=||N sigma||_2 ||G|rho'||_2
 <=(1/2)||N sigma||_2 ||rho'||_2.                      (GJ14)
```

The safe 1/2 uses A>=2; no sharp spectral constant is needed.
Using GJ7a improves the first estimate to a purely weighted L2 bound:

```text
int int |rho(q)|H(q,p)|rho'(p)| dSigma_q dSigma_p
 <=(1/4)[||N rho||_2 ||rho'||_2+||rho||_2 ||N rho'||_2]. (GJ14a)
```

Thus the L1 norms in GJ14 are available for this source but are not
needed to control the join or its source transport. GJ12 is equivalent
up to fixed constants to `C z^3/(1+x^2+z^2)^3`; replacing the finite
center/radial scale by 1 only changes C. In particular the simultaneous
small-z/large-|x| sector has `N f=O(z^2 |x|^-6)`, not a missing
inverse-z singularity. Observation-y jets have the same sufficient
envelope on a smaller strip by the gap and finite Gaussian moments.

This also supplies a constructive extension of the compact-test
kernel identity to the actual form domain. Take the already used
smooth lower/outer cutoffs `rho_eB=theta_e(z)eta_B(R)rho`, with no
new boundary condition. They converge in BOTH `||.||_2` and
`||N .||_2`. Applying GJ14a to their difference shows

```text
||sqrt(N)G(rho_eB-rho_e'B')||_2^2
 <=(1/2)||rho_eB-rho_e'B'||_2 ||N(rho_eB-rho_e'B')||_2 ->0.
                                                               (GJ14b)
```

Closedness in GJ6 identifies the limit with sqrt(N)G rho. The
absolute kernel estimate identifies the same limit with GJ4.
Thus no unproved integration-by-parts boundary term is discarded
when extending from compact tests to the actual source. A sharp
right window is also harmless in these scalar source norms; its
derivative is never taken in this argument. This does not remove
action face terms belonging to a DIFFERENT finite-region inverse.

These are bounds for ABSOLUTE pairings, not cancellation-dependent
quadratic estimates. GJ14 supplies a single integrable majorant
for CJ4 at all y in the small fixed-source strip. Since
`0<=[v_p-v_q]_+<=a/2` and `b_delta/delta` is uniformly bounded,
dominated convergence proves GJ11 after both complete-H2 integrals.
It also proves that the displayed CJ7 with actual rho_0,sigma_0 is
an absolutely convergent, well-defined source coefficient.

This bound is stronger than exploiting that one endpoint lies in
the disk. In particular it controls both conformal endpoints, the
entire unbounded complementary endpoint and the q=p logarithm of
G. H is already continuous there. No integration by parts through
the windows is used, so no unaccounted derivative of their step
functions occurs. At RT the width tends to zero continuously; no
1/v factor or RT operator trace is required for this bulk integral.
The RT action/edge terms remain separate and are not estimated by
this argument.

Consequently the explicit same-source coefficient is exactly

```text
J_s,RX=(kappa/2) int dSigma_q dSigma_p |v_+(p)-v_+(q)|
 {4 rho_0(q)H(q,p)rho_0(p)
 -N(q)sigma_0(q)G(q,p)rho_0(p)
 -rho_0(q)G(q,p)N(p)sigma_0(p)},                        (GJ15)
```

with rho_0,sigma_0 given by GJ9 and the original full measure. For
unequal labelled sources use the unsymmetrized GJ11/CJ7 instead.
GJ15 is a real Euclidean coefficient. Its value or nonvanishing
is not implied by convergence or by nonzero sample densities.

## 6. Moving source, vector block and final qualifications

The alpha-dependent source is the transported density in
[RS8, lines 219--259](holographic_bulk_replica_right_sewing_review_20261025.md),
not a new Poincare Gaussian with reset widths. For CJ6 to have GJ15
as its derivative, sufficient source convergence can be stated in
the finite norm

```text
||(rho,sigma)||_X
 =||rho||_2+||N rho||_2+||N sigma||_2.                  (GJ16)
```

It suffices that, for `bmax(delta)=a tan(delta/2)`,

```text
sup_(-bmax<=y<=0)
 ||(rho_(alpha,y),sigma_(alpha,y))-(rho_0,sigma_0)||_X ->0,
                                                 alpha->1+. (GJ17)
```

GJ14/GJ14a and the uniform scaled width prove continuity of the windowed
bilinear under GJ17. Only continuity is needed: an O(alpha-1)
source change contributes o(delta) to the unscaled coefficient.
There is no first-order extra source-derivative term when the
original zero-width coefficient is zero. No derivative of C0 is
introduced. This does not allow resetting the source to establish
GJ17; it is a norm to check on its genuine transport.

Strong convergence in this norm, uniformly over the shrinking y
strip, suffices without a common pointwise envelope for every
transported alpha. A merely uniform bound in X is NOT enough:
weighted mass could escape towards the boundary/infinity. One may
instead prove compact convergence plus uniform weighted tails.

The old source bounds prove GJ17 for the frozen alpha=1 source as
y->0 and prove local convergence for a smooth transported source
at common compact regulators. They do NOT alone prove GJ17 for
the full noncompact RS8 family. RS8 moves the boundary defining
function, both endpoint angles and all path points; a fixed
Poincare gap or the identical power envelope cannot be assumed
uniform under this operation without an estimate. Thus the
unregulated alpha-source identification remains conditional on
GJ17 (or the weaker integrated bilinear convergence it bounds).
The actual integral GJ15 itself is unconditional on that additional
transport question.

For the original full reflected source at alpha=1, j(0)=0 and the
gap gives j(y)=O(y) in the weighted L2 norm `||sqrt(N)j||_2`.
The accepted complete-vector estimate
[C12, lines 293--312](holographic_bulk_actual_constraint_trace_20261025.md),
with beta=1/2, implies

```text
||sqrt(N)L G1(W j(y))||_2 <= C ||sqrt(N) W j(y)||_2
                        <= C ||sqrt(N)j(y)||_2=O(|y|), (GJ18)
```

for either bounded window W. This uses a weighted L2 source, not
a false H1 bound on a sharp window. Therefore the vector bilinear
integrated over this strip and divided by delta is O(delta^2)
and vanishes. For an alpha-dependent family the same conclusion
requires uniform weighted convergence to j(0)=0. Individual ket
or separately tagged center sources do not satisfy this reflection
cancellation. No Hodge seam term is deleted by estimating the full
vector inverse rather than its separately differentiated potentials.

Status: the closed kernel and fixed-source global convergence are
accepted. The original transported-source limit has the precise
remaining requirement GJ17, not an unspecified "domination" step.
No claim is made about physical T2, analytic continuation of delta,
the full integral being nonzero, or cancellation of the other
canonical, preparation, joint or reference contributions.

## 7. Independent check and closeout receipt

One optional tiny, source-independent diagonal check was performed
in memory, with no new file or source calculation. Since Hess N=N gamma,
the angular average of N on a hyperbolic circle of radius r about q
is `N(q) cosh(r)`. Direct convolution therefore gives

```text
int dSigma_p G(q,p)^2 N(p)
 =N(q)/(2pi) int_1^infinity c Q1(c)^2 dc.
```

A one-dimensional quadrature at 40 decimal digits returned
`int_1^infinity c Q1(c)^2 dc=0.25`, with zero displayed difference
from 1/4 at that working precision. The integrand was evaluated on
`t=1/c in (0,1)` to avoid large-c subtraction. This is only an
independent normalization sanity check; the proof is GJ1--5.
No source-bank replay, point-density postprocess or production
integral was run by this review.

Read-input hashes at 17:20 UTC (the parent CJ note was still a working
candidate; this receipt identifies the CJ1--8 version challenged):

```text
holographic_bulk_constraint_join_argument_20261025.md
539a9b12d7e7e4fe5cc65bda1a7aac79865bd09342da625ecdebc272344b7be6
holographic_bulk_actual_constraint_trace_20261025.md
fff476cb9e687e7338e8bc716e2edfa18fb70abdab219ab9fee5deeeac4c5bed
holographic_bulk_canonical_constraint_reduction_review_20261025.md
93e4418d0b25c4a5a9511a4c79d74fd2661e01ee17a903a4f79168f63dfaceb4
holographic_bulk_integrated_charge_bounds_20261025.md
ce873970d095f3d722a8ed7f30bbcfc5b3cbeec6f2f5e59509ded05adc5e55da
holographic_bulk_replica_right_sewing_review_20261025.md
9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933
```

This review is complete within the bounded assignment. Only this
new file was written; prior files remain unchanged.

## 8. Final scoped check of the parent's CJ9--12 addition

At 17:25 UTC the updated parent was read through CJ12. Its current
SHA256 is
`f926ce10081a632c5f2351e7388f2f3c4ff1f4026a746aa919ceedc8dfd4499a`.
This receipt covers CJ1--8 with the adopted weighted-domain
qualifications, and the compact Ward calculation CJ9--12. It
supersedes the earlier parent receipt for that read scope only.

EJ14--15 gives, before imposing reflected-source parity,

```text
W_n[chi_X K]/delta -> v_+ rho_0 delta'(y)
              +[-v_+ partial_y rho_0+N Dv_+.j_0]delta(y).
```

For the original full reflected source both terms in the square
bracket vanish. Pairing with the normal displacement
`F=y eta(y) chi_sp v_+rho_0`, eta(0)=1, therefore gives
`-<W_n,F>/delta -> int dSigma chi_sp(v_+rho_0)^2>0`.
The sign uses `<delta',F>=-partial_y F(0)`. The pairing measure
is dy dSigma because `W_n=N(div K).n_E`; it is not an extra
N-weighted pairing with a coordinate-y displacement.

The spatial test can be supported strictly inside the disk with
z bounded away from zero, on the small-positive-z patch guaranteed
by CJ11. The witness consequently needs only compact gap
regularity, not a global weighted bound or an RT operator trace.
For the additional G-applied coefficient in CJ10, GJ12 supplies
the spatial L2 control: after testing in y, the scalar endpoint
difference converges in L2 to `-v_+rho_0 partial_y(test)(0)`;
the tilted-face j term tends to zero there. Boundedness of G then
justifies its stated distribution-valued limit. Injectivity makes
G(v_+rho_0) nonzero since v_+rho_0 is a nonzero L2 function.

**CJ9 scope accepted:** this is a nonzero source-specific Ward
contact of an ISOLATED fixed-source windowed block. It cancels
against the regular window in R+X. It is neither a nonzero full
physical residual nor a proof of the transported-alpha or
Lorentzian limit. No further calculation or file changes outside
this owned review are made.
